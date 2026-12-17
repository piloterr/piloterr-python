from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any
from urllib.parse import parse_qsl, urlsplit

import httpx
import pytest

from piloterr import (
    ENDPOINTS,
    AsyncPiloterrClient,
    BinaryResponse,
    JsonResponse,
    PiloterrAPIError,
    PiloterrClient,
    PiloterrConfigurationError,
    PiloterrResponseDecodingError,
    PiloterrSerializationError,
    PiloterrTransportError,
    RequestOptions,
)

Responder = Callable[[httpx.Request], httpx.Response]


def _json(body: Any, status: int = 200) -> httpx.Response:
    return httpx.Response(status, json=body)


def _client(
    responder: Responder = lambda _r: _json({"ok": True}), **kwargs: Any
) -> tuple[PiloterrClient, list[httpx.Request]]:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return responder(request)

    http_client = httpx.Client(transport=httpx.MockTransport(handler))
    kwargs.setdefault("api_key", "test-key")
    return PiloterrClient(http_client=http_client, **kwargs), requests


def test_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PILOTERR_API_KEY", raising=False)
    with pytest.raises(PiloterrConfigurationError, match="PILOTERR_API_KEY"):
        PiloterrClient()
    with pytest.raises(PiloterrConfigurationError):
        PiloterrClient("   ")


def test_reads_api_key_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PILOTERR_API_KEY", "env-key")
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return _json({})

    with PiloterrClient(http_client=httpx.Client(transport=httpx.MockTransport(handler))) as client:
        client.request("GET", "/v1/usage")
    assert requests[0].headers["x-api-key"] == "env-key"


def test_rejects_invalid_configuration() -> None:
    with pytest.raises(PiloterrConfigurationError):
        PiloterrClient("k", base_url="ftp://example.test")
    with pytest.raises(PiloterrConfigurationError):
        PiloterrClient("k", timeout=0)


def test_featured_operation_sends_get_with_api_key() -> None:
    client, requests = _client(lambda _r: _json({"hello": "world"}))
    response = client.amazon_product(query="B09DFCB66S")
    assert isinstance(response, JsonResponse)
    assert response.data == {"hello": "world"}
    request = requests[0]
    assert request.method == "GET"
    assert str(request.url).split("?")[0] == "https://api.piloterr.com/v2/amazon/product"
    assert request.headers["x-api-key"] == "test-key"
    assert request.headers["user-agent"].startswith("piloterr-python/")


def test_query_serialization() -> None:
    client, requests = _client(base_url="https://example.test/")
    client.request(
        "GET",
        "/v1/anything",
        {
            "text": "a b&c",
            "flag": False,
            "count": 0,
            "ratio": 1.5,
            "whole": 2.0,
            "list": ["x", "y"],
            "nothing": None,
        },
    )
    url = urlsplit(str(requests[0].url))
    assert url.netloc == "example.test"
    assert parse_qsl(url.query) == [
        ("text", "a b&c"),
        ("flag", "false"),
        ("count", "0"),
        ("ratio", "1.5"),
        ("whole", "2"),
        ("list", "x"),
        ("list", "y"),
    ]


def test_post_sends_json_body() -> None:
    client, requests = _client()
    client.request("POST", "/v1/anything", {"query": "x", "page": 2, "gone": None})
    request = requests[0]
    assert request.method == "POST"
    assert request.headers["content-type"] == "application/json"
    assert json.loads(request.content) == {"query": "x", "page": 2}
    assert request.url.query == b""


def test_post_keeps_global_parameters_in_query() -> None:
    client, requests = _client()
    client.request("POST", "/v1/anything", {"query": "x", "is_async": True, "fields": "a"})
    request = requests[0]
    assert json.loads(request.content) == {"query": "x"}
    assert request.url.query == b"fields=a&is_async=true"


def test_path_parameters() -> None:
    client, requests = _client()
    client.request("GET", "/v1/items/{id}", {"id": "a/b c", "other": 1})
    assert requests[0].url.raw_path == b"/v1/items/a%2Fb%20c?other=1"
    with pytest.raises(PiloterrSerializationError):
        client.request("GET", "/v1/items/{id}", {})


def test_unsupported_method_is_rejected() -> None:
    client, requests = _client()
    with pytest.raises(PiloterrConfigurationError):
        client.finder_chewy_products(request_options=RequestOptions(method="POST"))
    assert requests == []


def test_dual_operation_can_use_post() -> None:
    client, requests = _client(lambda _r: _json({}))
    client.abcnetau_article(
        query="https://www.abc.net.au/news/2026-12-06/nsw-we-are-one-hanukkah-event-honour-bondi-terror-attack-victims/107467442",
        request_options=RequestOptions(method="POST"),
    )
    assert requests[0].method == "POST"
    assert json.loads(requests[0].content) == {
        "query": "https://www.abc.net.au/news/2026-12-06/nsw-we-are-one-hanukkah-event-honour-bondi-terror-attack-victims/107467442"
    }


@pytest.mark.parametrize("name", sorted(ENDPOINTS))
def test_every_endpoint_method(name: str) -> None:
    client, requests = _client(lambda _r: _json({}))
    method = getattr(client, name + "_" if not hasattr(client, name) else name)
    kwargs: dict[str, Any] = REQUIRED.get(name, {})
    method(**kwargs)
    endpoint = ENDPOINTS[name]
    expected = endpoint.path.replace("{id}", "test")
    assert requests[0].url.path == expected
    assert requests[0].method == endpoint.methods[0]


def test_binary_response() -> None:
    client, _ = _client(
        lambda _r: httpx.Response(200, content=b"\x89PNG", headers={"content-type": "image/png"})
    )
    response = client.request("GET", "/v1/anything")
    assert isinstance(response, BinaryResponse)
    assert response.bytes == b"\x89PNG"
    assert response.content_type == "image/png"


def test_non_json_success_for_json_operation() -> None:
    client, _ = _client(
        lambda _r: httpx.Response(200, content=b"<html>", headers={"content-type": "text/html"})
    )
    with pytest.raises(PiloterrResponseDecodingError):
        client.amazon_product(query="B09DFCB66S")


def test_api_error() -> None:
    client, _ = _client(lambda _r: _json({"error": "Invalid API Key"}, 401))
    with pytest.raises(PiloterrAPIError) as info:
        client.request("GET", "/v1/usage")
    assert info.value.status == 401
    assert str(info.value) == "Invalid API Key"
    assert info.value.response_body == {"error": "Invalid API Key"}


def test_non_json_error_body() -> None:
    client, _ = _client(lambda _r: httpx.Response(502, content=b"Bad gateway"), max_retries=0)
    with pytest.raises(PiloterrAPIError) as info:
        client.request("GET", "/v1/usage")
    assert info.value.status == 502
    assert info.value.raw_response.body == b"Bad gateway"


def test_transport_error() -> None:
    def fail(_request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("down")

    client, _ = _client(fail, max_retries=0)
    with pytest.raises(PiloterrTransportError):
        client.request("GET", "/v1/usage")


def test_closed_client() -> None:
    client, _ = _client()
    client.close()
    with pytest.raises(PiloterrConfigurationError):
        client.request("GET", "/v1/usage")


@pytest.mark.asyncio
async def test_async_client() -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return _json({"async": True})

    async with AsyncPiloterrClient(
        "k", http_client=httpx.AsyncClient(transport=httpx.MockTransport(handler))
    ) as client:
        response = await client.amazon_product(query="B09DFCB66S")
    assert isinstance(response, JsonResponse)
    assert response.data == {"async": True}
    assert requests[0].headers["x-api-key"] == "k"


def test_retries_then_succeeds() -> None:
    statuses = [503, 429, 200]
    client, requests = _client(lambda _r: _json({"ok": True}, statuses.pop(0)), retry_delay=0.001)
    response = client.request("GET", "/v1/usage")
    assert isinstance(response, JsonResponse)
    assert len(requests) == 3


def test_gives_up_after_max_retries() -> None:
    client, requests = _client(
        lambda _r: _json({"error": "busy"}, 503), retry_delay=0.001, max_retries=2
    )
    with pytest.raises(PiloterrAPIError):
        client.request("GET", "/v1/usage")
    assert len(requests) == 3


def test_never_retries_client_errors() -> None:
    client, requests = _client(
        lambda _r: _json({"error": "Payment required"}, 402), retry_delay=0.001
    )
    with pytest.raises(PiloterrAPIError):
        client.request("GET", "/v1/usage")
    assert len(requests) == 1


def test_retries_network_errors_and_retry_after() -> None:
    calls = {"n": 0}

    def flaky(_request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        if calls["n"] == 1:
            raise httpx.ConnectError("reset")
        if calls["n"] == 2:
            return httpx.Response(429, json={}, headers={"retry-after": "0"})
        return _json({"ok": True})

    client, _ = _client(flaky, retry_delay=0.001)
    client.request("GET", "/v1/usage")
    assert calls["n"] == 3


@pytest.mark.parametrize(
    ("message", "expected_calls"),
    [
        ("Rate limit exceeded: You've exceeded the rate limit on your subscription", 2),
        ("Rate limit exceeded for the API key: quota daily", 1),
        ("Invalid API Key", 1),
    ],
)
def test_401_rate_limits_are_retried_but_not_quotas(message: str, expected_calls: int) -> None:
    calls = {"n": 0}

    def respond(_request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        return _json({"error": message}, 401) if calls["n"] == 1 else _json({"ok": True})

    client, requests = _client(respond, retry_delay=0.001)
    try:
        client.request("GET", "/v1/usage")
    except PiloterrAPIError:
        pass
    assert len(requests) == expected_calls


def test_global_parameters() -> None:
    client, requests = _client(lambda _r: _json({"job_id": "j1"}))
    client.amazon_product(query="B09DFCB66S", fields="a,b.c", is_async=True, soft_fail=False)
    query = dict(parse_qsl(urlsplit(str(requests[0].url)).query))
    assert query["fields"] == "a,b.c"
    assert query["is_async"] == "true"
    assert query["soft_fail"] == "false"


def test_request_level_retry_override() -> None:
    client, requests = _client(lambda _r: _json({}, 500), retry_delay=0.001)
    with pytest.raises(PiloterrAPIError):
        client.request("GET", "/v1/usage", max_retries=0)
    assert len(requests) == 1


def test_batch_keeps_order_and_isolates_failures() -> None:
    client, requests = _client(lambda r: _json({"q": r.url.params["q"]}))

    def task(q: str) -> Any:
        if q == "bad":
            raise ValueError("boom")
        return client.request("GET", "/v1/usage", {"q": q})

    results = client.batch(["a", "bad", "c"], task, concurrency=2)
    assert [r.index for r in results] == [0, 1, 2]
    assert [r.ok for r in results] == [True, False, True]
    assert isinstance(results[1].error, ValueError)
    assert len(requests) == 2
    with pytest.raises(PiloterrConfigurationError):
        client.batch([1], lambda x: x, concurrency=0)


@pytest.mark.asyncio
async def test_async_batch_caps_concurrency() -> None:
    import asyncio

    async with AsyncPiloterrClient(
        "k", http_client=httpx.AsyncClient(transport=httpx.MockTransport(lambda r: _json({})))
    ) as client:
        running = peak = 0

        async def task(n: int) -> int:
            nonlocal running, peak
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.005)
            running -= 1
            return n * 10

        results = await client.batch(range(6), task, concurrency=2)
    assert peak == 2
    assert [r.value for r in results] == [0, 10, 20, 30, 40, 50]


def test_wait_for_job() -> None:
    statuses = ["Queued", "Running", "CompletedJob"]
    client, requests = _client(lambda _r: _json({"status": statuses.pop(0), "progress": 50}))
    seen: list[Any] = []
    job = client.wait_for_job("abc", interval=0.001, on_progress=seen.append)
    assert job.data["status"] == "CompletedJob"
    assert len(requests) == 3
    assert requests[0].url.path == "/v1/jobs/abc"
    assert len(seen) == 3


def test_wait_for_job_times_out() -> None:
    from piloterr import PiloterrJobTimeoutError

    client, _ = _client(lambda _r: _json({"status": "Running"}))
    with pytest.raises(PiloterrJobTimeoutError):
        client.wait_for_job("abc", interval=0.01, timeout=0.001)


REQUIRED: dict[str, dict[str, Any]] = {
    "abcnetau_article": {
        "query": "https://www.abc.net.au/news/2026-12-06/nsw-we-are-one-hanukkah-event-honour-bondi-terror-attack-victims/107467442"
    },
    "aboutyou_product": {"query": "test"},
    "aboutyou_search": {"query": "suede bloom"},
    "action_product": {"query": "3216159"},
    "action_search": {"query": "meuble"},
    "actuenvironnement_article": {
        "query": "https://www.actu-environnement.com/dossier-actu/dossier-actu-scenario-energie-RTE-ademe-Negawatt-137"
    },
    "adidas_product": {"query": "test"},
    "adidas_search": {"query": "test"},
    "aeromotors_product": {"query": "https://aeromotors.fi/tuote/2990402/80303-fae"},
    "aeromotors_search": {"query": "bosch"},
    "aldi_product": {"query": "fiches-produits/filets-danchois-marines-6806.html"},
    "aldi_search": {"query": "produits/viande-poisson/poisson-crustace.html"},
    "alibaba_product": {
        "query": "https://www.alibaba.com/product-detail/Custom-Neon-Light-Acrylic-Neon-Sign_1601175379813.html"
    },
    "alibaba_search": {"query": "neon"},
    "aliexpress_product": {"query": "https://www.aliexpress.com/item/1005009517624640.html"},
    "aliexpress_product_reviews": {"query": "1005001388303149"},
    "aliexpress_search": {"query": "meta"},
    "aliexpress_store_product": {"query": "https://www.aliexpress.com/store/1101705614"},
    "aljazeera_article": {
        "query": "https://www.aljazeera.com/news/2026/12/6/israel-kills-fifth-hamas-chief-highlighting-gazas-ceasefire-trap-zone"
    },
    "allegro_product": {"query": "https://allegro.pl/produkt/slug-uuid?offerId=123"},
    "allegro_search": {"query": "mufowa"},
    "almonitor_article": {
        "query": "https://www.al-monitor.com/originals/2026/12/lebanons-aoun-warns-against-escalation-after-pro-hezbollah-protests"
    },
    "amazon_product": {"query": "B09DFCB66S"},
    "amazon_product_offer": {"query": "B093C9B1HK"},
    "amazon_search": {"query": "playstation 5"},
    "apartments_property": {
        "query": "https://www.apartments.com/141-e-33rd-st-new-york-ny-unit-si-fl16-id43/p6b4mes/"
    },
    "apartments_search": {"query": "https://www.apartments.com/new-york-ny/3"},
    "apotea_product": {"query": "https://www.apotea.se/alvedon-filmdragerad-tablett-500-mg-20-st"},
    "apotea_search": {"query": "alvedon"},
    "argenprop_property": {
        "query": "https://www.argenprop.com/departamento-en-venta-en-palermo-chico-5-ambientes--20724993"
    },
    "argenprop_search": {"query": "palermo"},
    "argos_product": {"query": "test"},
    "argos_search": {"query": "laptop"},
    "arstechnica_article": {
        "query": "https://arstechnica.com/gaming/2026/12/steams-canceled-next-fest-leaves-indie-developers-scrambling-to-survive/"
    },
    "arxiv_paper": {"query": "2201.00978 or https://arxiv.org/abs/cond-mat/0011267v1."},
    "arxiv_search": {
        "query": "electron. A paper URL such as https://arxiv.org/abs/2201.00978 returns 400."
    },
    "asahi_article": {"query": "https://www.asahi.com/articles/ASVD64FKXVD6UTFL00PM.html"},
    "asos_product": {"query": "test"},
    "asos_search": {"query": "test"},
    "auchan_product": {
        "query": "https://www.auchan.fr/charles-alice-specialite-pommes-mangues-sans-sucres-ajoutes/pr-C1177497"
    },
    "auchan_search": {"query": "pomme"},
    "autoblog_article": {
        "query": "https://www.autoblog.com/news/nissans-private-car-collection-is-a-time-capsule-of-its-american-history"
    },
    "autodoc_product": {"query": "https://www.auto-doc.fr/ridex/7999541"},
    "autodoc_product_related": {
        "query": "https://www.auto-doc.fr/ridex/7999541",
        "maker_id": 93,
        "vehicle_type": "test",
        "maker_name": "RENAULT",
        "product_id": 7999541,
    },
    "autodoc_search": {"query": "https://www.auto-doc.fr/search?keyword=frein"},
    "autoeurope_result": {
        "offer_id": "3CD30DE2D9BE4CE8FC28E20D2702FCC7",
        "pickup": "CDG",
        "pickup_date": "2026-11-06",
        "dropoff_date": "2026-11-09",
    },
    "autoeurope_search": {
        "pickup": "CDG",
        "pickup_date": "2026-11-06",
        "dropoff_date": "2026-11-09",
    },
    "autoscout24_ad": {
        "query": "https://www.autoscout24.fr/offres/porsche-macan-s-diesel-pano-1-hand-diesel-or-cat_ma57mo20311-547632b2-e4fc-47f3-8143-1a2d7b276366"
    },
    "autoscout24_search": {"query": "https://www.autoscout24.fr/lst/volkswagen/golf?atype=C"},
    "autotrader_ad": {"query": "https://www.autotrader.co.uk/car-details/202606053030491"},
    "autotrader_search": {
        "query": "https://www.autotrader.co.uk/car-search?channel=cars&postcode=W1F%208EB&price_search_type=total&sort=relevance&page=1"
    },
    "bbc_article": {"query": "https://www.bbc.com/news/articles/cmkgk17zkgqeo"},
    "bellingcat_article": {
        "query": "https://www.bellingcat.com/news/2026/12/05/beyond-nitazenes-a-new-generation-of-deadly-synthetic-opioids-emerges/"
    },
    "benzinga_article": {"query": "https://www.benzinga.com"},
    "bestbuy_product": {
        "query": "https://www.bestbuy.com/product/gigabyte-aero-x16-copilot-pc-165hz-wqxga-rtx-5070-ryzen-ai-7-350-1tb-ssd-16gb-ddr5-windows-11-lunar-white/J3GWPQC2RQ"
    },
    "bestbuy_product_reviews": {"query": "test"},
    "bestbuy_search": {"query": "machine"},
    "betalist_search": {"query": "ai"},
    "betalist_startup": {"query": "batchdata"},
    "bfmtv_article": {
        "query": "https://www.bfmtv.com/economie/economie-social/david-lisnard-voudrait-il-privatiser-la-secu-il-faut-fouiller-dans-son-site-de-campagne-pour-decouvrir-ce-qu-il-veut-faire-s-inspirer-du-modele-neerlandais_AV-202612040106.html"
    },
    "bhphotovideo_product": {"query": "1948568-REG"},
    "bhphotovideo_search": {"query": "sandisk extreme pro"},
    "bigmat_product": {"query": "test"},
    "bigmat_search": {"query": "ciment"},
    "bild_article": {
        "query": "https://www.bild.de/ratgeber/gesundheit/kinder/bild-kindergesundheitsgipfel-83891608.bild.html"
    },
    "billboard_article": {
        "query": "https://www.billboard.com/music/chart-beat/grand-theft-auto-iv-album-second-week-atop-billboard-200-1236396437/"
    },
    "bing_search": {"query": "artificial intelligence news 2024"},
    "biopharmadive_article": {
        "query": "https://www.biopharmadive.com/news/biotech-charts-fda-leadership-changes-pd1-vegf-stocks/876410/"
    },
    "bitiba_product": {"query": "75036. A search link returns 400."},
    "bitiba_search": {"query": "test"},
    "bland_ad": {
        "query": "https://www.bland.is/til-solu/raftaeki/simar-og-fylgihlutir/iphone-17/5307471/"
    },
    "bland_search": {"query": "iphone"},
    "bleacherreport_article": {
        "query": "https://bleacherreport.com/articles/25541172-2026-nfl-week-13-biggest-takeaways-every-team"
    },
    "bleepingcomputer_article": {
        "query": "https://www.bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks/"
    },
    "blocket_ad": {"query": "https://www.blocket.se/recommerce/forsale/item/28139555"},
    "blocket_search": {"query": "cykel"},
    "bol_product": {"query": "9300000240171676"},
    "bol_search": {"query": "lego"},
    "booking_attraction_info": {
        "query": "https://www.booking.com/attractions/fr/pre4ksvwxdrd-seine-river-sightseeing-cruise.fr.html"
    },
    "booking_attraction_search": {
        "query": "https://www.booking.com/attractions/searchresults/fr/paris.fr.html"
    },
    "booking_car_search": {"query": "Paris"},
    "booking_destination_info": {"query": "https://www.booking.com/city/fr/paris.fr.html"},
    "booking_flight_search": {"query": "PAR-LON"},
    "booking_hotel_info": {"query": "https://www.booking.com/hotel/fr/elysee-montmartre.fr.html"},
    "booking_hotel_reviews": {
        "query": "https://www.booking.com/hotel/fr/elysee-montmartre.fr.html"
    },
    "booking_hotel_search": {"query": "Paris"},
    "booking_location_search": {"query": "Paris"},
    "boulanger_product": {"query": "https://www.boulanger.com/ref/1193303"},
    "boulanger_search": {"query": "aspirateur"},
    "boursier_article": {
        "query": "https://www.boursier.com/actions/actualites/news/nvidia-reporte-son-depot-10-q-des-comptes-trimestriels-est-ce-gravissime-999673.html"
    },
    "boursorama_article": {
        "query": "https://www.boursorama.com/actualite-economique/actualites/budget-le-senat-s-oppose-frontalement-au-gouvernement-sur-le-photovoltaique-84751d19109d7aec7830ef34820cff8f"
    },
    "brave_search": {"query": "best programming languages 2024"},
    "breakingdefense_article": {
        "query": "https://breakingdefense.com/2026/12/lockheed-eyes-european-partners-for-low-cost-ground-launched-jassm-cruise-missile-exec/"
    },
    "bricklink_product": {"query": "test"},
    "bricklink_search": {"query": "test"},
    "brickwatch_search": {"query": "test"},
    "brickwatch_set": {"query": "test"},
    "bricodepot_product": {
        "query": "https://www.bricodepot.fr/p/3373270014082/compresseur-coaxial-50l-vertical-10-bars-accessoires-1"
    },
    "bricodepot_search": {
        "query": "https://www.bricodepot.fr/produits/outillage/outillage-electroportatif-a-main-et-accessoire/perceuse-visseuse-et-outillage-de-percage/perceuse-visseuse-et-perceuse-a-percussion-sans-fil"
    },
    "bricorama_product": {
        "query": "https://www.bricorama.fr/p/perceuse-visseuse-sans-fil-18v/3999991691267"
    },
    "bricorama_search": {"query": "perceuse"},
    "businessinsider_article": {
        "query": "https://www.businessinsider.com/career-coaches-millennials-job-market-anxiety-quitting-2026-12"
    },
    "canarymedia_article": {
        "query": "https://www.canarymedia.com/articles/solar/2026-year-of-lost-solar-north-carolina"
    },
    "capital_article": {
        "query": "https://www.capital.fr/votre-retraite/pension-revalorisee-en-2027-les-pensions-des-retraites-seront-indexees-assure-jean-philippe-tanguy-1532452"
    },
    "capterra_reviews": {"query": "test"},
    "capterra_search": {"query": "project-management-software"},
    "carrefour_product": {
        "query": "https://www.carrefour.fr/p/oeufs-de-caille-le-gaulois-3266980075934"
    },
    "carrefour_search": {"query": "pomme"},
    "carrefour_suggest": {"query": "coca"},
    "castorama_product": {
        "query": "https://www.castorama.fr/mastic-bain-et-cuisine-rubson-blanc-280ml/5410091628840_CAFR.prd"
    },
    "castorama_search": {"query": "joint-silicone"},
    "cbsnews_article": {
        "query": "https://www.cbsnews.com/news/chuck-schumer-retiring-2028-senate-democrats/"
    },
    "cbssports_article": {"query": "https://www.cbssports.com/betting/news/college-football/"},
    "cdiscount_product": {"query": "https://www.cdiscount.com/dp.aspx?sku=geb3283981070560"},
    "cdiscount_product_offer": {
        "query": "https://www.cdiscount.com/mp-352880-auc3283981039048.html"
    },
    "cdiscount_search": {"query": "https://www.cdiscount.com/search/10/laptop.html"},
    "celebritycruises_search": {"query": "https://www.celebritycruises.com/cruises"},
    "centris_property": {
        "query": "https://www.centris.ca/en/condos~for-sale~montreal-le-sud-ouest/17796540"
    },
    "centris_search": {"query": "montreal"},
    "cfnewsimmo_article": {
        "query": "https://www.cfnewsimmo.net/L-actualite/Transactions/Panattoni-deploie-ses-capitaux-en-Alsace-509791"
    },
    "cfodive_article": {
        "query": "https://www.cfodive.com/news/us-employers-unexpectedly-shed-6000-jobs-last-month-hiring-slowed/876496/"
    },
    "challenges_article": {
        "query": "https://www.challenges.fr/economie/exclusif-les-grands-patrons-parlent-moins-mais-on-parle-toujours-deux-decouvrez-le-classement-challenges-des-patrons-les-plus-influents-de-france_647160"
    },
    "chewy_product": {"query": "test"},
    "chewy_search": {"query": "test"},
    "chrono24_product": {"query": "test"},
    "clarin_article": {
        "query": "https://www.clarin.com/deportes/f1-gp-abu-dhabi-colapinto-vivo-hora-carrera-grilla-largada-ver-formula-1_0_If5ryCEiN4.html"
    },
    "clearedjobs_job": {"query": "analyst-washington-district-of-columbia-1902823."},
    "clearedjobs_search": {"query": "analyst. A job URL returns 400."},
    "climatehome_article": {
        "query": "https://www.climatechangenews.com/2026/12/04/ipcc-agrees-2027-budget-but-leaves-key-meetings-hostage-to-report-timeline-row/"
    },
    "cna_article": {
        "query": "https://www.channelnewsasia.com/singapore/jetstar-airways-budget-airlines-singapore-travellers-6607741"
    },
    "cnbc_article": {
        "query": "https://www.cnbc.com/2026/12/03/stock-market-today-live-updates.html"
    },
    "cnn_article": {
        "query": "https://www.cnn.com/2026/12/06/politics/live-news/chuck-schumer-senate-democrats"
    },
    "cointelegraph_article": {
        "query": "https://cointelegraph.com/news/nsa-mulls-restrictions-on-ai-powered-cryptography-research-reuters"
    },
    "company": {"query": "gucci.com"},
    "coolblue_product": {
        "query": "https://www.coolblue.be/nl/product/905648/sony-wh-1000xm5-zwart.html"
    },
    "coolblue_search": {"query": "sony wh-1000xm5"},
    "coolshop_product": {
        "query": "https://www.coolshop.is/vara/lego-lego-iconic-festive-gingerbread-house-40809/23T87K/"
    },
    "coolshop_search": {"query": "lego"},
    "copart_lot": {"query": "55295666"},
    "copart_search": {"query": "chevrolet"},
    "corriere_article": {
        "query": "https://www.corriere.it/elezioni/2027/politiche/sondaggi/26_novembre_28/sondaggio-pagnoncelli-fdi-scende-eb69044b-e303-4b71-a414-05cd0f36exlk.shtml"
    },
    "costco_product": {"query": "4000266385"},
    "costco_search": {"query": "home"},
    "courthousenews_article": {
        "query": "https://www.courthousenews.com/supreme-court-wont-block-firing-squad-execution-of-fort-hood-shooter/"
    },
    "craigslist_ad": {
        "query": "https://www.craigslist.org/view/d/brooklyn-columbia-mens-rapid-rivers/4PqnjGuq6faA85haaiLjDt"
    },
    "craigslist_search": {"query": "bicycle"},
    "crunchbase_event": {"query": "london-tech-week-2025"},
    "crunchbase_funding_round": {"query": "openai-secondary-market--3bab6e98"},
    "crunchbase_people_info": {"query": "alex-martin"},
    "crunchbase_search": {"query": "openai"},
    "cultura_product": {
        "query": "https://www.cultura.com/p-harry-potter-et-le-prisonnier-d-azkaban-illustre-par-minalima-9782075193993.html"
    },
    "cultura_search": {"query": "harry potter"},
    "cyberscoop_article": {
        "query": "https://cyberscoop.com/anthropic-openai-cryptography-weaknesses-post-quantum-migration/"
    },
    "cybersecuritydive_article": {
        "query": "https://www.cybersecuritydive.com/news/doordash-november-cyberattack-automated-ai-tools/876429/"
    },
    "daft_property": {"query": "test"},
    "daft_search": {"query": "dublin"},
    "dailydev_post": {
        "query": "https://daily.dev/posts/it-s-not-just-you-next-js-is-getting-harder-to-use-g9eaukjmn"
    },
    "dailydev_search": {"query": "react"},
    "dailymaverick_article": {
        "query": "https://www.dailymaverick.co.za/article/2026-12-05-geordin-hill-lewis-holds-the-key-to-south-africas-data-centre-future/"
    },
    "darkreading_article": {
        "query": "https://www.darkreading.com/cyber-risk/security-skeptic-guide-frontier-model-speculation"
    },
    "darty_product": {
        "query": "https://www.darty.com/nav/achat/petit_electromenager/aspirateur-balai_main/aspirateur_balai/dyson_piston_animal.html"
    },
    "darty_search": {"query": "aspirateur"},
    "dba_ad": {"query": "https://www.dba.dk/recommerce/forsale/item/26892479"},
    "dba_search": {"query": "cykel"},
    "deadline_article": {
        "query": "https://deadline.com/2026/12/box-office-violent-night-2-hunger-games-1237240635/"
    },
    "dealseek_deal": {"query": "https://dealseek.com/dp/B0GWFGPMQ4"},
    "dealseek_search": {"query": "laptop"},
    "decathlon_product": {
        "query": "https://www.decathlon.fr/p/gourde-alu-1l-avec-bouchon-instantane-composee-a-100percent-dalu-recycle-bleu/330041/c98m8612536"
    },
    "decathlon_search": {"query": "gourde"},
    "decrypt_article": {"query": "https://decrypt.co/news/artificial-intelligence"},
    "defensenews_article": {
        "query": "https://www.defensenews.com/news/pentagon-congress/2026/11/30/majority-of-listings-in-tricare-provider-directories-are-inaccurate-watchdog-finds/"
    },
    "democracynow_article": {"query": "https://www.democracynow.org/2026/12/4/nvidia_huang"},
    "depop_product": {"query": "test"},
    "depop_search": {"query": "test"},
    "despegar_ad": {"query": "test"},
    "despegar_flight_search": {"query": "BUE-MAD"},
    "despegar_hotel_rooms": {
        "query": "https://www.despegar.com.ar/accommodations/detail/1612020/2026-12-15/2026-12-16/2"
    },
    "despegar_location_search": {"query": "Buenos Aires"},
    "despegar_search": {"query": "Buenos Aires"},
    "devhunt_product": {"query": "spring-prompt"},
    "devhunt_search": {"query": "https://devhunt.org/tools/ai"},
    "digikey_product": {
        "query": "https://www.digikey.fr/fr/products/detail/phoenix-contact/2981965/3604293"
    },
    "digikey_search": {"query": "phoenix contact"},
    "dior_product": {"query": "test"},
    "doaj_article": {"query": "000004687a3a411cb466625281f2ceb0."},
    "doaj_journal": {"query": "2747-173X."},
    "doaj_search": {"query": "climate. An article or journal URL returns 400."},
    "domain_dnsbl": {"query": "185.122.10.10"},
    "domain_malicious": {"query": "197.33.189.70"},
    "domain_whois": {"query": "piloterr.com"},
    "domaincomau_property": {
        "query": "https://www.domain.com.au/7d-27-31-ocean-street-n-bondi-nsw-2026-2021178032"
    },
    "domaincomau_search": {"query": "Bondi NSW 2026"},
    "donedeal_ad": {"query": "https://www.donedeal.ie/phones-for-sale/iphone-15-pink/43495555"},
    "donedeal_search": {"query": "iphone"},
    "duckduckgo_search": {"query": "test"},
    "e360_article": {
        "query": "https://e360.yale.edu/features/2026-midterm-elections-states-environment"
    },
    "ebay_product": {"query": "257758922911"},
    "ebay_search": {"query": "laptop"},
    "elcorteingles_product": {"query": "A200910175"},
    "elcorteingles_search": {"query": "marino"},
    "eleclerc_product": {"query": "3564700201442"},
    "eleclerc_search": {"query": "pomme"},
    "eleclerc_suggest": {"query": "pomme"},
    "electrek_article": {
        "query": "https://electrek.co/2026/12/04/tesla-china-partial-approval-assisted-driving-vs-fsd/"
    },
    "elkjop_product": {
        "query": "https://www.elgiganten.dk/product/mobil-tablet-smartwatch/mobiltelefon/samsung-galaxy-a57-5g-smartphone-8128gb-marinebla/1059805"
    },
    "elkjop_search": {"query": "hovedtelefoner"},
    "elko_product": {"query": "https://elko.is/vorur/apple-airpods-pro-3-406385/MFHP4ZMA"},
    "elko_search": {"query": "iphone"},
    "elmundo_article": {
        "query": "https://www.elmundo.es/espana/2026/12/06/6b1562b5fc6c8323778b4577.html"
    },
    "elpais_article": {
        "query": "https://elpais.com/espana/2026-12-06/feijoo-una-coalicion-bien-acordada-da-estabilidad-a-la-nacion.html"
    },
    "email_analyzes": {"query": "airbus.com"},
    "email_finder": {"query": "Jane Doe"},
    "email_verify": {"query": "jane.doe@example.com"},
    "endclothing_product": {"query": "test"},
    "endclothing_search": {"query": "test"},
    "endpoints_article": {
        "query": "https://endpoints.news/topic-hub/ai-drug-discovery-news-analysis-and-interviews/"
    },
    "epicgames_product": {"query": "test"},
    "epicgames_search": {"query": "test"},
    "etsy_listing": {
        "query": "https://www.etsy.com/listing/4325622429/handmade-ceramic-mug-natural-white"
    },
    "etsy_search": {"query": "ceramic mug"},
    "eurogamer_article": {"query": "https://www.eurogamer.net/upcoming-video-games-2026-releases"},
    "euronews_article": {
        "query": "https://www.euronews.com/2026/12/06/poland-intercepts-russian-il-20-reconnaissance-plane-over-baltic-sea"
    },
    "europages_company": {"query": "https://www.europages.fr/fr/company/synyco-sas-22106635"},
    "europages_search": {"query": "emballage"},
    "eventbrite_event": {"query": "2002625586037"},
    "expedia_ad": {
        "query": "https://www.expedia.com/New-York-Hotels-Hilton-New-York-Fashion-District.h3117215.Hotel-Information"
    },
    "expedia_flight": {"query": "JFK-LAX"},
    "expedia_search": {
        "query": "https://euro.expedia.net/Hotel-Search?currency=EUR&siteid=4400&destination=Toulouse"
    },
    "fashionphile_product": {
        "query": "celine-supple-shiny-lambskin-little-new-luggage-black-1978804"
    },
    "fashionphile_search": {"query": "celine"},
    "fastcompany_article": {"query": "https://www.fastcompany.com"},
    "faz_article": {
        "query": "https://www.faz.net/aktuell/wirtschaft/mehr-wirtschaft/merz-klingbeil-und-die-reform-jetzt-kommt-die-rente-mit-70-accg-201735130.html"
    },
    "fazier_product": {"query": "spumio-clean"},
    "fazier_search": {"query": "daily"},
    "feedback": {"message": "test"},
    "fiercepharma_article": {"query": "https://www.fiercepharma.com"},
    "finder_eleclerc_stores": {"query": "paris"},
    "finder_google_countries": {"query": "fr"},
    "finder_google_languages": {"query": "french"},
    "finder_google_locations": {"query": "Paris"},
    "finder_leroymerlin_stores": {"query": "balma"},
    "finder_linkedin_industries": {"query": "software development"},
    "finder_mrbricolage_stores": {"query": "matignon"},
    "finn_ad": {"query": "https://www.finn.no/recommerce/forsale/item/417198901"},
    "finn_search": {"query": "sykkel"},
    "fiverr_profile_info": {"query": "https://www.fiverr.com/username"},
    "fiverr_search": {"query": "https://www.fiverr.com/search/gigs?query=website+development"},
    "flipkart_product": {
        "query": "https://www.flipkart.com/apple-iphone-15-black-128-gb/p/itm6ac6485515ae4"
    },
    "flipkart_search": {"query": "laptop"},
    "fnac_product": {"query": "23428278"},
    "fnac_search": {"query": "iphone"},
    "folha_article": {
        "query": "https://www1.folha.uol.com.br/blogs/o-mundo-e-uma-bola/2026/12/gremio-e-mirassol-manipulam-resultado-e-ficara-por-isso-mesmo.shtml"
    },
    "forbes_article": {"query": "https://www.forbes.com"},
    "foreignpolicy_article": {
        "query": "https://foreignpolicy.com/2026/11/30/spain-election-right-wing-vox-abascal-feijoo/"
    },
    "forever21_product": {"query": "test"},
    "fortune_article": {
        "query": "https://fortune.com/2026/12/06/stock-market-today-23-5-trading-nvidia-jensen-huang-intelligence-hearing-fed-rate-hike-fomc-meeting/"
    },
    "fotocasa_ad": {
        "query": "https://www.fotocasa.es/es/comprar/vivienda/madrid-capital/aire-acondicionado-calefaccion-terraza-ascensor-amueblado/190589697/d"
    },
    "fotocasa_search": {"query": "madrid"},
    "foxnews_article": {
        "query": "https://www.foxnews.com/us/survivors-witnesses-recount-nidal-hasans-firing-squad-execution-17-years-after-fort-hood-attack"
    },
    "france24_article": {
        "query": "https://www.france24.com/en/live/20261206-middle-east-live-israel-says-it-killed-hamas-military-chief-in-gaza-strike"
    },
    "franceinfo_article": {
        "query": "https://www.franceinfo.fr/monde/iran/crise-dans-le-detroit-d-ormuz/"
    },
    "franchisedirect_franchise": {
        "query": "https://www.franchisedirect.com/coffee-franchises/coffeenow"
    },
    "franchisedirect_search": {"query": "coffee"},
    "freightwaves_article": {
        "query": "https://www.freightwaves.com/news/borderlands-mexico-breaking-the-borders-digital-wall-could-transform-trucking-gateways"
    },
    "fressnapf_product": {
        "query": "https://www.fressnapf.de/p/royal-canin-maxi-adult-15-kg-1003112004/"
    },
    "fressnapf_search": {"query": "halsband"},
    "fromjapan_auction": {
        "query": "https://www.fromjapan.co.jp/japan/fr/auction/yahoo/input/x1255375564/"
    },
    "fromjapan_search": {
        "query": "https://www.fromjapan.co.jp/japan/fr/item/search/dz/Al_11_Yh_RaRmMr_N_N_0A00ja0000_N/"
    },
    "funda_property": {
        "query": "https://www.funda.nl/detail/koop/amsterdam/appartement-hillegomstraat-57-1/44654106/"
    },
    "funda_search": {"query": "amsterdam"},
    "g2_product_info": {"query": "postman"},
    "gamekult_article": {
        "query": "https://www.gamekult.com/jeux/the-legend-of-zelda-ocarina-of-time-3050889477.html"
    },
    "github_user_info": {"query": "https://github.com/example-user"},
    "glassdoor_company_info": {"query": "1692882"},
    "glassdoor_company_search": {"query": "airbus"},
    "glassdoor_job_info": {"query": "1010283388161"},
    "glassdoor_job_search": {"query": "security"},
    "globeandmail_article": {
        "query": "https://www.theglobeandmail.com/world/article-eight-killed-in-attack-on-canadian-operated-mining-project-in-pakistan/"
    },
    "globest_article": {"query": "https://www.globest.com"},
    "goat_prices": {"query": "test"},
    "goat_product": {"query": "test"},
    "goat_search": {"query": "jordan"},
    "goodreads_book": {"query": "44767458"},
    "goodreads_search": {"query": "dune"},
    "google_images": {"query": "mountain landscape"},
    "google_jobs": {"query": "software engineer"},
    "google_maps": {"query": "coffee shop paris"},
    "google_news": {"query": "artificial intelligence news"},
    "google_search": {"query": "best electric cars 2024"},
    "google_search_ai": {"query": "what is mozilla firefox"},
    "google_search_autocomplete": {"query": "coffee"},
    "google_shopping": {"query": "playstation 5"},
    "google_videos": {"query": "paris travel guide"},
    "googleadstransparency_ad": {
        "query": "https://adstransparency.google.com/advertiser/AR10904289436120383489/creative/CR10927354991047868417?region=FR"
    },
    "googleadstransparency_search": {"query": "webapi.group"},
    "grainger_product": {"query": "3FRU1"},
    "grainger_search": {"query": "carolina"},
    "greenhouse_job": {
        "query": "discord/8806482002 or https://job-boards.greenhouse.io/discord/jobs/8806482002."
    },
    "greenhouse_search": {"query": "discord. A job URL returns 400."},
    "grist_article": {
        "query": "https://grist.org/culture/carspreading-suvs-fuel-economy-regulations/"
    },
    "grocerydive_article": {
        "query": "https://www.grocerydive.com/news/the-friday-checkout-thanksgiving-foot-traffic-grocery-supermarkets/876347/"
    },
    "gsaelibrary_contract": {
        "query": "https://www.gsaelibrary.gsa.gov/ElibMain/contractorInfo.do?contractNumber=GS-07F-0239T&contractorName=US+RADAR+INC&executeQuery=YES"
    },
    "gsaelibrary_search": {"query": "radar"},
    "guloggratis_ad": {
        "query": "https://www.guloggratis.dk/annonce/725ecc01-5d7b-4020-b9fb-c3c0de7126f7/dame-cykel"
    },
    "guloggratis_search": {"query": "cykel"},
    "gumtree_ad": {
        "query": "https://www.gumtree.com/p/other-bikes/2025-giant-ar1-medium-gravel-bike/1805940481"
    },
    "gumtree_search": {"query": "bicycle"},
    "haaretz_article": {
        "query": "https://www.haaretz.com/israel-news/israel-politics/2026-12-06/ty-article/.premium/eisenkot-set-to-announce-government-sunday-eyes-monday-swearing-in/000001a2-4a64-df29-afbb-7fed9a7d0000"
    },
    "hackernews_item": {"query": "1"},
    "hackernews_search": {"query": "python"},
    "hackernews_user": {"query": "pg"},
    "healthcaredive_article": {
        "query": "https://www.healthcaredive.com/news/most-seniors-dont-know-about-medicares-glp-1-pilot/876469/"
    },
    "hermes_product": {"query": "test"},
    "hindustantimes_article": {
        "query": "https://tech.hindustantimes.com/ht-verified/home-appliances/xiaomi-mijia-smart-air-purifier-6-review-i-tested-its-performance-during-peak-pollution-days-ht-verified-71796034518886.html"
    },
    "hm_product": {"query": "test"},
    "hm_search": {"query": "test"},
    "hollywoodreporter_article": {
        "query": "https://www.hollywoodreporter.com/movies/movie-news/2026-la-film-critics-association-awards-winners-1236769190/"
    },
    "homestra_ad": {
        "query": "https://homestra.com/property/charming-4-bedroom-stone-house-with-historic-towers-in-idyllic-french-village/"
    },
    "homestra_search": {
        "query": "https://homestra.com/list/houses-for-sale/?maximum-price=900000&minimum-price=75000&page=1"
    },
    "housingwire_article": {
        "query": "https://www.housingwire.com/articles/2026-mega-brokerages-ma/"
    },
    "hrdive_article": {
        "query": "https://www.hrdive.com/news/employees-are-staying-at-their-jobs-longer-as-hiring-and-quitting-slow/876444/"
    },
    "huffpost_article": {
        "query": "https://www.huffpost.com/entry/2026-tv-shows-movies-trailers_l_695d5381e4b0b1914ed1ce5b/liveblog_6ace7c52e4b0649434791616"
    },
    "huggingface_model": {"query": "google-bert/bert-base-uncased"},
    "huggingface_search": {"query": "bert"},
    "huuto_ad": {"query": "https://www.huuto.net/kohteet/kiss-kirja/655226938"},
    "huuto_search": {"query": "kirja"},
    "idealista_property": {"query": "https://www.idealista.com/fr/inmueble/111463799/"},
    "idealista_search": {
        "query": "https://www.idealista.com/venta-viviendas/barcelona/ciutat-vella/la-barceloneta/"
    },
    "idealo_product": {
        "query": "https://www.idealo.es/precios/205227870/asics-novablast-5-1011b974.html"
    },
    "idealo_search": {"query": "maison"},
    "ign_article": {
        "query": "https://fr.ign.com/fortnite/94511/fortnite-infinite-lance-un-nouvelle-ere-avec-des-changements-majeurs-au-gameplay-presentes-dans-le-t"
    },
    "ikea_product": {
        "query": "https://www.ikea.com/fr/fr/p/gladhoejden-bureau-assis-debout-blanc-30493939/"
    },
    "ikea_search": {"query": "https://www.ikea.com/fr/fr/search/?q=meuble"},
    "immobilienscout24_property": {"query": "168052908"},
    "immobilienscout24_search": {"query": "berlin/berlin"},
    "immoscout24ch_search": {"query": "zurich"},
    "immowelt_property": {
        "query": "https://www.immowelt.de/expose/65de0309-bf41-48ce-86fd-6a3441fd0487"
    },
    "immowelt_search": {
        "query": "https://www.immowelt.de/suche/mieten/wohnung/deutschland/ad02de1"
    },
    "imoveisweb_property": {"query": "https://www.imoveisweb.com.br/imoveis/casas/3151/"},
    "imoveisweb_search": {"query": "casas"},
    "indeed_company_info": {"query": "Proman-1"},
    "indeed_company_search": {"query": "airbus"},
    "indeed_job_info": {"query": "585181841cb618e0"},
    "indeed_job_salary": {"query": "ingénieur-etudes-et-développement"},
    "indeed_job_search": {"query": "developpeur python"},
    "independent_article": {
        "query": "https://www.independent.co.uk/sport/football/man-city-guilty-verdict-appeal-premier-league-full-decision-b3097547.html"
    },
    "indiehackers_product": {"query": "bannerbear"},
    "indiehackers_search": {"query": "bannerbear"},
    "inet_product": {"query": "4306287. A search link returns 400."},
    "inet_search": {"query": "test"},
    "inkstick_article": {
        "query": "https://inkstickmedia.com/behind-the-persistent-myth-of-the-us-armys-patriot-missiles/"
    },
    "inman_article": {"query": "https://www.inman.com"},
    "inmuebles24_ad": {
        "query": "https://www.inmuebles24.com/propiedades/clasificado/veclapin-pent-house-venta-col.-polanco-iv-seccion-148665811.html"
    },
    "inmuebles24_search": {"query": "departamentos en venta en ciudad de mexico"},
    "insideclimatenews_article": {
        "query": "https://insideclimatenews.org/news/06122026/plastic-waste-burning-pollution/"
    },
    "instagram_post_info": {"query": "https://www.instagram.com/p/CshTQQlMGMl"},
    "instagram_user_info": {"query": "https://www.instagram.com/example-user/"},
    "intermarche_product": {
        "query": "https://www.intermarche.com/produit/flan-patissier-cuit-&-dore-au-four/3250391522828",
        "shop_id": "11301",
    },
    "intermarche_search": {"query": "lait", "shop_id": "11301"},
    "intersport_product": {
        "query": "https://www.intersport.fr/blancetvert-chaussures_de_running_homme_pegasus_plus2-nike-p-IM2541~VZE/"
    },
    "intersport_search": {"query": "nike"},
    "jamesedition_property": {"query": "test"},
    "jamesedition_search": {"query": "villa"},
    "jeuneafrique_article": {
        "query": "https://www.jeuneafrique.com/1868187/politique/sahel-pourquoi-neuf-pays-europeens-veulent-renouer-avec-laes-contre-lavis-de-paris/"
    },
    "jeuxvideo_article": {
        "query": "https://www.jeuxvideo.com/news/2115685/carte-gta-6-quelle-interactive-map-de-vice-city-et-de-leonida-utiliser.htm"
    },
    "jobs": {"id": "test"},
    "jofogas_ad": {
        "query": "https://www.jofogas.hu/budapest/Iphone_Duo___A_Legnagyobb_Tarhely_2TB_Az_1_TB_Aron______Garancia_Feher_162867450.htm"
    },
    "jofogas_search": {"query": "iphone"},
    "joybuy_product": {"query": "test"},
    "joybuy_search": {"query": "test"},
    "kffhealthnews_article": {
        "query": "https://kffhealthnews.org/news/mifepristone-medication-abortion-pill-trump-fda/"
    },
    "kick_user_info": {"query": "https://kick.com/example-user"},
    "kijiji_ad": {
        "query": "https://www.kijiji.ca/v-cell-phone-accessories/city-of-toronto/nateroso-iphone-16-case-cute-bear-honey-design/1745477275"
    },
    "kijiji_search": {"query": "https://www.kijiji.ca/b-bikes/city-of-toronto/c644l1700273"},
    "kleinanzeigen_ad": {
        "query": "https://www.kleinanzeigen.de/s-anzeige/luftpumpe-minipumpe-fahrrad/3597539896-217-15395"
    },
    "kleinanzeigen_search": {"query": "fahrrad"},
    "komplett_product": {
        "query": "https://www.komplett.no/product/1343855/mobil-tablets-klokker/mobiltelefoner/iphone-18-pro-256gb-burgundy"
    },
    "komplett_search": {"query": "iphone"},
    "koreaherald_article": {"query": "https://www.koreaherald.com/article/10960367"},
    "kotaku_article": {
        "query": "https://kotaku.com/queens-domain-has-the-worst-mimic-monster-ive-ever-seen-in-a-video-game-2001004200"
    },
    "krebs_article": {
        "query": "https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/"
    },
    "kroger_product": {"query": "0001111040101"},
    "kroger_search": {"query": "milk"},
    "lacroix_article": {
        "query": "https://www.la-croix.com/Monde/Ameriques/Le-Bresil-pays-secoue-affaires-corruption"
    },
    "lamudi_ad": {
        "query": "https://www.lamudi.com.ph/property/41032-73-626c638217d1-1d2a-1985488-907f-7802"
    },
    "latimes_article": {
        "query": "https://www.latimes.com/world-nation/story/2026-12-06/senate-democratic-leader-chuck-schumer-wont-run-in-2028-ending-career-thats-shaped-his-party"
    },
    "launchingnext_search": {"query": "ai"},
    "launchingnext_startup": {"query": "https://www.launchingnext.com/s/geoutil-com/199876/"},
    "leboncoin_ad": {"query": "3012186547"},
    "leboncoin_search": {
        "query": "https://www.leboncoin.fr/c/offres_d_emploi?locations=Paris_75015__48.84105_2.29926_2747"
    },
    "lefigaro_article": {
        "query": "https://immobilier.lefigaro.fr/article/notre-apport-etait-beaucoup-trop-juste-comment-ils-sont-devenus-proprietaires-sans-passer-par-les-banques-20261205"
    },
    "lego_product": {"query": "test"},
    "lego_search": {"query": "test"},
    "lemonde_article": {
        "query": "https://www.lemonde.fr/planete/article/2026/12/06/jo-d-hiver-2030-des-associations-de-defense-de-l-environnement-demandent-l-annulation-de-la-carte-des-sites-retenus-pour-les-epreuves_6818832_3244.html"
    },
    "lenovo_product": {
        "query": "https://www.lenovo.com/fr/fr/p/workstations/thinkstationp/thinkstation-p5-gen-2-intel-tower-workstation/len102s0024"
    },
    "lenovo_search": {"query": "thinkpad"},
    "leparisien_article": {
        "query": "https://www.leparisien.fr/elections/presidentielle/capitalisme-algorithmique-attaques-contre-melenchon-proportionnelle-ce-quil-faut-retenir-du-premier-grand-meeting-de-raphael-glucksmann-06-12-2026-HCNICXIUERESTI2SLLJWJ7FA4U.php"
    },
    "lequipe_article": {"query": "https://www.lequipe.fr/stories/retro/2026"},
    "leroymerlin_product": {
        "query": "https://www.leroymerlin.fr/produits/bobine-soudure-63378273.html"
    },
    "leroymerlin_search": {"query": "perceuse"},
    "lesechos_article": {
        "query": "https://www.lesechos.fr/politique-societe/politique/presidentielle-2027-philippe-attal-et-retailleau-daccord-pour-debattre-devant-les-parlementaires-la-pression-monte-sur-lisnard-2266411"
    },
    "lexpress_article": {
        "query": "https://www.lexpress.fr/monde/europe/roman-dobrokhotov-journaliste-dinvestigation-russe-je-doute-que-le-fsb-reste-entierement-loyal-a-TT4MTIPYVFGKHJ4IPTIVKJXGHA/"
    },
    "lidl_product": {"query": "100397447"},
    "lidl_search": {"query": "perceuse"},
    "linkedin_job_info": {"query": "https://www.linkedin.com/jobs/view/4390885746"},
    "linkedin_job_suggest": {"query": "Air"},
    "linkedin_post_info": {
        "query": "https://www.linkedin.com/posts/tanyalindsay_we-have-been-building-a-web3-gaming-platform-activity-7027826235833520128-m0GW"
    },
    "linkedin_product_info": {"query": "https://www.linkedin.com/products/15five"},
    "linkedin_profile_info": {"query": "https://www.linkedin.com/in/example-user"},
    "linkedinadlibrary_ad": {"query": "https://www.linkedin.com/ad-library/detail/1585536544"},
    "lobs_article": {
        "query": "https://www.nouvelobs.com/societe/20261206.OBS158297/telethon-crash-d-un-f-16-en-iran-bras-de-fer-entre-melenchon-et-bfmtv-les-cinq-infos-a-retenir-du-week-end.html"
    },
    "loopnet_property": {"query": "test"},
    "loopnet_search": {"query": "New York, NY"},
    "macys_product": {"query": "test"},
    "macys_search": {"query": "test"},
    "maersk_tracking": {"query": "MMAU1155207"},
    "mango_product": {"query": "test"},
    "mango_search": {"query": "test"},
    "manomano_product": {
        "query": "https://www.manomano.fr/p/perceuse-visseuse-lxt-makita-18-v-3-ah-84523637?product_id=158588345"
    },
    "manomano_product_offer": {"query": "158588345"},
    "manomano_search": {"query": "https://www.manomano.fr/perceuse-1146"},
    "marianne_article": {
        "query": "https://www.marianne.net/culture/laurent-baffie-je-deteste-les-asterix-publies-apres-albert-uderzo"
    },
    "marketingdive_article": {
        "query": "https://www.marketingdive.com/news/abercrombie-fitch-casts-real-life-off-campus-couple-for-holiday-campaig/876264/"
    },
    "marktplaats_ad": {
        "query": "https://www.marktplaats.nl/v/fietsen-en-brommers/elektrische-fietsen/a1532852892-koga-e-nova-evo-pt-pro-maat-l"
    },
    "marktplaats_search": {"query": "fiets"},
    "mascus_ad": {
        "query": "https://www.mascus.fr/travaux-publics/broyeur-dechets/doppstadt-ak-435-profi/hocmgmfi.html"
    },
    "mascus_search": {"query": "https://www.mascus.be/bouw/graafmachines/be,country.html"},
    "mediamarkt_product": {
        "query": "https://www.mediamarkt.ch/fr/product/_apple-iphone-15-2203371.html"
    },
    "mediamarkt_search": {"query": "iphone"},
    "mekonomen_product": {"query": "https://www.mekonomen.se/oljefilter-mahle-12669993"},
    "mekonomen_search": {"query": "oljefilter"},
    "mercari_item": {"query": "https://jp.mercari.com/item/m34774590155"},
    "mercari_search": {"query": "https://japan.us.mercari.com/en/search?keyword=dz"},
    "microlaunch_product": {"query": "https://microlaunch.net/p/koru"},
    "microlaunch_search": {"query": "notes"},
    "micromania_product": {"query": "162114"},
    "micromania_search": {"query": "zelda"},
    "milanuncios_search": {"query": "bicicleta"},
    "mobile_ad": {"query": "455111824"},
    "mobile_search": {"query": "20100"},
    "mongabay_article": {
        "query": "https://news.mongabay.com/short-article/2026/12/world-soil-day-sustainability-for-the-soil-that-sustains-us/"
    },
    "morele_product": {
        "query": "https://www.morele.net/laptop-lenovo-thinkbook-15-iil-20sm000fpb-6721152/"
    },
    "morele_search": {"query": "laptop"},
    "motherjones_article": {
        "query": "https://www.motherjones.com/environment/2026/12/war-gaming-role-playing-simulation-scenario-climate-experts-amoc-current-collapse-effects/"
    },
    "motor1_article": {
        "query": "https://www.motor1.com/news/817916/2027-nissan-skyline-camouflaged-prototype/"
    },
    "mrbricolage_suggest": {"query": "marteau"},
    "myntra_product": {
        "query": "https://www.myntra.com/casual-shoes/hrx+by+hrithik+roshan/hrx-by-hrithik-roshan-unisex-back-to-school-shoes/29553912/buy"
    },
    "myntra_search": {"query": "shoes"},
    "nationalmortgagenews_article": {
        "query": "https://www.nationalmortgagenews.com/opinion/2023-24-dscr-vintages-are-souring-rethink-who-services-them"
    },
    "nbcnews_article": {
        "query": "https://www.nbcnews.com/politics/2028-election/2028-dress-rehearsal-democratic-governors-unite-point-one-president-rcna612363"
    },
    "newegg_product": {"query": "N82E16823126188"},
    "newegg_search": {"query": "logitech keyboard"},
    "news24_article": {
        "query": "https://www.news24.com/politics/ramokgopas-call-for-early-anc-conference-is-a-red-herring-her-colleagues-say-20261206-0944"
    },
    "newsweek_article": {
        "query": "https://www.newsweek.com/political-indoctrination-public-schools-civics-education-12795472"
    },
    "nike_product": {"query": "test"},
    "northdata_company": {"query": "Maison Boinaud"},
    "northdata_search": {"query": "BMW"},
    "nos_article": {
        "query": "https://nos.nl/artikel/2642570-verstappen-wint-seizoensfinale-in-abu-dhabi-dankzij-inhaalactie-in-voorlaatste-ronde"
    },
    "novethic_article": {
        "query": "https://www.novethic.fr/environnement/transition-energetique/2050-la-france-a-les-moyens-datteindre-la-neutralite-carbone-avec-ou-sans-nouveau-nucleaire"
    },
    "npi_provider": {"query": "test"},
    "npr_article": {
        "query": "https://www.npr.org/2026/12/06/nx-s1-6064107/israel-new-prime-minister-eisenkot"
    },
    "nypost_article": {
        "query": "https://nypost.com/2026/12/06/us-news/new-york-sen-chuck-schumer-to-retire-in-2028-its-time-to-pass-the-torch/"
    },
    "oceanio_search": {"query": "google.com"},
    "offerup_search": {"query": "bike"},
    "olx_ad": {
        "query": "https://sp.olx.com.br/grande-campinas/games/consoles-de-video-game/playstation-2-fat-destrav-lindo-leitor-novo-1553134354"
    },
    "olx_search": {"query": "playstation 2"},
    "openhunts_product": {"query": "ai-agents-marketplace"},
    "openhunts_search": {"query": "https://openhunts.com/"},
    "opisto_product": {
        "query": "https://www.opisto.com/es/auto/ficha-del-producto/132838597/alternador-mercedes-benz-clase-c"
    },
    "opisto_search": {"query": "A6421540402"},
    "oscaro_product": {"query": "https://www.oscaro.com/huile-moteur-motul-102208-15213891-1862-p"},
    "oscaro_search": {"query": "moteur ai"},
    "ouestfrance_article": {
        "query": "https://www.ouest-france.fr/leditiondusoir/2026-12-04/comment-fabrique-t-on-le-sucre-on-a-visite-l-une-des-19-usines-francaises-voici-les-secrets-d-une-recette-inchangee-depuis-200-ans-2089cbff-84ff-4c2f-b57a-4768c710c90d"
    },
    "ovoko_ad": {
        "query": "https://rrr.lt/en/used-part/gak17092-17427526824-bmw-5-e60-e61-electric-radiator-cooling-fan"
    },
    "ovoko_search": {"query": "https://rrr.lt/en/search?q=17427526824"},
    "owler_company_info": {"query": "https://owler.com/company/tesla"},
    "owler_search": {"query": "tesla"},
    "pagesjaunes_page_info": {"query": "https://www.pagesjaunes.fr/pros/56824689"},
    "pagesjaunes_search": {
        "query": "https://www.pagesjaunes.fr/annuaire/chercherlespros?quoiqui=Dentiste&ou=Toulouse+(31000)&univers=pagesjaunes&idOu="
    },
    "patreon_profile_info": {"query": "https://www.patreon.com/example-user"},
    "patreon_search": {"query": "creator"},
    "pcgamer_article": {"query": "https://www.pcgamer.com/black-friday-gaming-pc-deals/"},
    "peerlist_launch": {"query": "https://peerlist.io/pvkarty/project/ext-watch"},
    "peerlist_search": {"query": "https://peerlist.io/launchpad/2026/week/42"},
    "petsmart_product": {
        "query": "https://www.petsmart.com/dog/food/dry-food/purina-pro-plan-sensitive-skin-and-stomach-dry-dog-food-adult-salmon-and-rice-formula-digestive-health-36648.html"
    },
    "petsmart_search": {"query": "dog food"},
    "picard_product": {"query": "050314"},
    "picard_search": {"query": "patate douce"},
    "pinterest_user_info": {"query": "https://www.pinterest.com/username"},
    "pitchbook_company_info": {"query": "11062-99"},
    "pitchbook_search": {"query": "airbus"},
    "pointp_product": {
        "query": "https://www.pointp.fr/p/platre-isolation-ite/laine-de-verre-a-souffler-thermo-loft-knauf-insulation-sac-16-A3334230"
    },
    "pointp_search": {"query": "colle"},
    "polygon_article": {
        "query": "https://www.polygon.com/dnd-forgotten-realms-guide-to-the-dalelands-ed-greenwood-review-interview/"
    },
    "poshmark_product": {
        "query": "https://poshmark.com/listing/Nike-Football-Tshirt-6b1e751ace5b0aa5cc208c71"
    },
    "poshmark_search": {"query": "nike"},
    "prnewswire_article": {"query": "test"},
    "prnewswire_search": {"query": "apple"},
    "producthunt_product_info": {"query": "https://www.producthunt.com/products/miro"},
    "propublica_article": {
        "query": "https://www.propublica.org/article/private-school-enrollment-contracts-expulsions"
    },
    "proshop_product": {"query": "3071602"},
    "proshop_search": {"query": "ssd"},
    "puma_product": {"query": "test"},
    "puma_search": {"query": "test"},
    "quoka_ad": {
        "query": "https://www.quoka.de/anzeigen/sport-wellness/sport-fitness/fahrraeder/mountain-bikes-bmx-raeder-rennraeder/anzeige/gravelbike-scott/49fh7h091d547i8317d7g11i3e702dd2.html"
    },
    "quoka_search": {"query": "fahrrad"},
    "rappi_product": {"query": "test"},
    "rappi_search": {"query": "leche"},
    "ratemyprofessors_professor": {"query": "1064107"},
    "ratemyprofessors_search": {"query": "smith"},
    "realestatecomau_search": {"query": "Sydney, NSW"},
    "realtor_property": {
        "query": "https://www.realtor.com/realestateandhomes-detail/1492-E-57th-St_Brooklyn_NY_11234_M46117-61190"
    },
    "realtor_search": {"query": "https://www.realtor.com/realestateandhomes-search/New-York_NY"},
    "redfin_property": {
        "query": "https://www.redfin.com/WA/Seattle/1120-8th-Ave-98101/unit-1603/home/14602?region_id=16163&region_type=6"
    },
    "redfin_search": {"query": "https://www.redfin.com/city/16163/WA/Seattle"},
    "reichelt_product": {"query": "test"},
    "reichelt_search": {"query": "test"},
    "reporterre_article": {
        "query": "https://reporterre.net/Mais-que-veux-tu-planter-ici-apres-les-incendies-forestiers-et-habitants-debattent-de-l"
    },
    "repubblica_article": {
        "query": "https://www.repubblica.it/sport/formulauno/2026/12/06/news/verstappen_vince_gp_abu_dhabi_f1-425776641/"
    },
    "responsiblestatecraft_article": {
        "query": "https://responsiblestatecraft.org/2026-brics-summit/"
    },
    "restaurantdive_article": {
        "query": "https://www.restaurantdive.com/news/value-wars-end-in-defeat-quality-competition/876304/"
    },
    "retaildive_article": {
        "query": "https://www.retaildive.com/news/rhone-tom-ford-fashion-exec-first-president-apparel-retailers-tariff-woes/876375/"
    },
    "reuters_article": {
        "query": "https://www.reuters.com/technology/metas-instagram-facebook-whatsapp-down-thousands-us-users-downdetector-shows-2026-12-14/"
    },
    "reuters_search": {"query": "instagram"},
    "reverb_product": {"query": "96933467"},
    "reverb_search": {"query": "guitar"},
    "rexel_product": {"query": "https://www.rexel.fr/frx/HAGWXF122/p/71742449"},
    "rexel_search": {"query": "prise"},
    "rfi_article": {
        "query": "https://www.rfi.fr/en/africa/20261206-mauritius-looks-to-migrants-to-fill-jobs-as-concerns-grow-over-workers-rights"
    },
    "rightmove_property": {"query": "https://www.rightmove.co.uk/properties/172438235"},
    "rightmove_search": {"query": "Bristol"},
    "rockpapershotgun_article": {
        "query": "https://www.rockpapershotgun.com/hollow-knight-silksong-walkthrough"
    },
    "rsonline_product": {"query": "https://uk.rs-online.com/web/p/splice-connectors/0303327"},
    "rsonline_search": {"query": "connector"},
    "rtbf_article": {
        "query": "https://www.rtbf.be/article/une-detenue-lourdement-condamnee-s-est-evadee-de-la-prison-de-haren-11826073"
    },
    "rts_article": {
        "query": "https://www.rts.ch/info/suisse/2026/article/michael-graber-une-video-de-dispute-familiale-refait-surface-29438815.html"
    },
    "rusi_article": {
        "query": "https://www.rusi.org/explore-our-research/publications/insights-papers/climate-security-risks-kenya-somalia-borderlands"
    },
    "saashub_alternatives": {"query": "https://saashub.com/notion-alternatives"},
    "saashub_product": {"query": "https://saashub.com/notion"},
    "saashub_search": {"query": "notion"},
    "scmp_article": {
        "query": "https://www.scmp.com/news/china/military/article/3377027/chinas-upgraded-df-17-missiles-could-reduce-us-bases-japan-ashes-report-says"
    },
    "scotusblog_article": {
        "query": "https://www.scotusblog.com/2026/12/live-blog-on-major-second-amendment-case-for-wednesday-december-2/"
    },
    "securityweek_article": {
        "query": "https://www.securityweek.com/microsoft-warns-of-exploited-exchange-zero-day/"
    },
    "seek_job": {"query": "test"},
    "seek_search": {"query": "nurse"},
    "seekingalpha_article": {
        "query": "https://seekingalpha.com/news/4679793-howard-marks-buffett-s-lasting-lesson-for-investors-is-the-discipline-to-wait"
    },
    "seloger_agency": {"query": "M4CABaoTPq6s1B6LAoxZ5n"},
    "seloger_agency_rent": {"query": "7RznN5meLVFjnybjBiLYAD"},
    "seloger_agency_sale": {"query": "7RznN5meLVFjnybjBiLYAD"},
    "seloger_property": {
        "query": "https://www.seloger.com/annonce/achat/nouvelle-aquitaine/gironde-33/bordeaux-33000/26681SW32D46"
    },
    "seloger_search": {
        "query": "https://www.seloger.com/classified-search?distributionTypes=Buy&estateTypes=House,Apartment&locations=AD08FR13100"
    },
    "sephora_product": {
        "query": "https://www.sephora.fr/p/midnight-espresso---eau-de-parfum-au-cafe-831955.html"
    },
    "sephora_search": {"query": "mascara"},
    "shein_product": {
        "query": "https://us.shein.com/Aloruh-Women-s-Elegant-Halter-Neck-Tie-Mini-Dress-p-564689578.html"
    },
    "shein_search": {"query": "dress"},
    "shophouzz_product": {
        "query": "https://shophouzz.com/products/burke-counter-stool-cognac-vegan-leather-white-oak-veneer-metal-dowel-prvw-vr-186041078"
    },
    "shopify_apps": {"query": "https://apps.shopify.com/judgeme"},
    "shopify_catalog": {"query": "https://www.decathlon.com"},
    "shopify_collections": {"query": "https://www.decathlon.com"},
    "shopify_product": {
        "query": "https://www.decathlon.com/products/simond-backpacking-sleeping-bag-mt500-41-f-synthetic-346446"
    },
    "si_article": {
        "query": "https://www.si.com/college-football/2026-cfp-expert-predictions-every-matchup-in-bracket"
    },
    "similarweb_domain": {"query": "google.com"},
    "similarweb_search": {"query": "google.com"},
    "skruvat_product": {
        "query": "https://www.skruvat.se/reservdelar/filter-service/oljefilter/oljefilter-p1183559"
    },
    "skruvat_search": {"query": "oljefilter"},
    "slate_article": {
        "query": "https://slate.com/life/2026/12/sex-gay-male-husband-grindr-bdsm-dom-sub.html"
    },
    "smh_article": {
        "query": "https://www.smh.com.au/politics/federal/rabbi-says-bondi-hanukkah-event-has-global-significance-as-crowds-gather-20261206-p61k65.html"
    },
    "snapeda_product": {"query": "CYPD3175-24LQXQ/Cypress Semiconductor"},
    "snapeda_search": {"query": "USB Type C"},
    "spiegel_article": {
        "query": "https://www.spiegel.de/ausland/polen-drei-jahrzehnte-dauerboom-frueher-osten-heute-westen-a-704b1cd4-fa78-40e1-bab5-e1d8acd855c7"
    },
    "stadiumgoods_product": {"query": "test"},
    "starbucks_product": {"query": "418/hot"},
    "statnews_article": {
        "query": "https://www.statnews.com/2026/12/04/school-vaccine-exemptions-supreme-court-rejects-vaccine-mandate-challenge/"
    },
    "steam_product": {"query": "test"},
    "steam_search": {"query": "test"},
    "stockx_product": {"query": "nike-air-max-1-travis-scott-wheat"},
    "stockx_search": {"query": "Air Jordan Retro"},
    "stockx_trends": {"query": "sneakers"},
    "straitstimes_article": {
        "query": "https://www.straitstimes.com/singapore/singapore-and-oman-upgrade-mutual-diplomatic-representation"
    },
    "stubhub_event": {"query": "test"},
    "stubhub_search": {"query": "nba"},
    "subito_ad": {"query": "https://www.subito.it/telefonia/iphone-6s-trento-671714560.htm"},
    "subito_search": {"query": "iphone"},
    "supplychaindive_article": {
        "query": "https://www.supplychaindive.com/news/shippers-aim-to-scale-transport-provider-networks-in-2027/876180/"
    },
    "taaft_search": {"query": "writing"},
    "taaft_tool": {"query": "https://theresanaiforthat.com/ai/chatgpt/"},
    "target_product": {"query": "17457624"},
    "target_search": {"query": "shampoo"},
    "tdlr_license": {"query": "test"},
    "techcrunch_article": {
        "query": "https://techcrunch.com/2026/12/05/openai-and-anthropic-say-newfound-cryptography-vulnerabilities-arent-an-immediate-threat/"
    },
    "ted_notice": {"query": "30-2026"},
    "thalia_product": {"query": "A1074644377"},
    "thalia_search": {"query": "Harry Potter"},
    "thansen_product": {
        "query": "https://www.thansen.dk/bil/reservedele/oliefilter/oliefilter/n-241938308/pn-241184421"
    },
    "thansen_search": {"query": "oliefilter"},
    "theconversation_article": {
        "query": "https://theconversation.com/augmenter-le-nombre-de-satellites-en-orbite-suffit-il-a-ameliorer-nos-connexions-295991"
    },
    "thediplomat_article": {
        "query": "https://thediplomat.com/2026/12/what-australians-think-about-china-and-the-us/"
    },
    "thefork_restaurant": {
        "query": "https://www.thefork.fr/restaurant/salamboo-amilkar-r10892#date=2026-12-15&rankedBy=SEARCH_ENGINE"
    },
    "thefork_search": {
        "query": "https://www.thefork.fr/search?cityId=529135&date=2026-12-15&hour=660&partySize=8&timezone=Europe%2FParis"
    },
    "theguardian_article": {
        "query": "https://www.theguardian.com/world/2026/dec/05/russian-drones-target-people-gathering-round-christmas-tree-in-zaporizhzhia"
    },
    "thehackernews_article": {
        "query": "https://thehackernews.com/2026/12/patchwork-hackers-target-123.html"
    },
    "thehill_article": {
        "query": "https://thehill.com/homenews/administration/6260680-rubio-quietly-aligns-with-china-hawks-as-nvidia-scandal-splits-trump-world/"
    },
    "thehindu_article": {
        "query": "https://www.thehindu.com/infographics/2026-12-03/disability-questions-in-indian-census-history-rpwd-act/index.html"
    },
    "theintercept_article": {
        "query": "https://theintercept.com/2026/12/06/secret-grand-jury-fergie-chambers-gaza/"
    },
    "therealdeal_article": {
        "query": "https://therealdeal.com/national/2026/12/05/housing-notes-your-mortgage-rate-has-a-hyperscaler-problem/"
    },
    "therecord_article": {"query": "https://therecord.media/news/influence-operations"},
    "theverge_article": {
        "query": "https://www.theverge.com/tech/1050996/framework-laptop-12-fedora-linux-intel-wildcat-lake-8gb-review"
    },
    "thomasnet_company": {
        "query": "https://www.thomasnet.com/company/zepole-supply-co-20088400/profile"
    },
    "thomasnet_search": {
        "query": "https://www.thomasnet.com/suppliers/search?searchterm=Table+Forks"
    },
    "ticketmaster_event": {"query": "test"},
    "ticketmaster_search": {"query": "jazz"},
    "tiktok_post_info": {
        "query": "https://www.tiktok.com/@oddanimalspecimens/video/7198206283571285294"
    },
    "tiktok_user_info": {"query": "oddanimalspecimens"},
    "tiktoktopads_ad": {
        "query": "https://ads.tiktok.com/business/creativecenter/topads/7686267188656750612/pc/en?period=30"
    },
    "time_article": {
        "query": "https://time.com/article/2026/12/06/chuck-schumer-to-retire-in-2028-after-nearly-five-decades-in-congress/"
    },
    "timesofindia_article": {"query": "https://timesofindia.indiatimes.com"},
    "tinylaunch_product": {"query": "35667-demoly"},
    "tinylaunch_search": {"query": "https://tinylaunch.com/"},
    "tori_ad": {"query": "https://www.tori.fi/recommerce/forsale/item/48144933"},
    "tori_search": {"query": "pyora"},
    "tradeaplane_listing": {
        "query": "https://www.trade-a-plane.com/search?category_level1=Piston+Engine&make=ROLLS+ROYCE&model=PACKARD+V-1650&listing_id=2419556&s-type=engine"
    },
    "tradeaplane_search": {"query": "rol"},
    "tradera_ad": {
        "query": "https://www.tradera.com/item/340775/763632389/fonsterlampa-taklampa-med-dekorativ-led-lampa-och-massingsfargad-sockel"
    },
    "tradera_search": {"query": "lampa"},
    "trustpilot_company_info": {"query": "https://www.trustpilot.com/review/nordvpn.com"},
    "tutti_ad": {"query": "https://www.tutti.ch/de/vi/84727304"},
    "tutti_search": {
        "query": "https://www.tutti.ch/de/q/e-bike-velos/Ak6ZFLUJpa2WoYmljeWNsZXOUwMDAwA"
    },
    "tweedehands_ad": {
        "query": "https://www.2dehands.be/v/fietsen-en-brommers/fietsen-heren-herenfietsen/a168270333-mechanische-fiets-stevens-esprit-56"
    },
    "tweedehands_search": {"query": "fiets"},
    "uneed_alternatives": {"query": "https://www.uneed.best/alternatives/product-hunt"},
    "uneed_product": {"query": "https://www.uneed.best/tool/clipory"},
    "uneed_search": {"query": "https://www.uneed.best/"},
    "uniqlo_product": {"query": "test"},
    "untappd_beer": {"query": "4509"},
    "untappd_search": {"query": "ipa"},
    "upwork_freelancer": {"query": "~0123456789abcdef01"},
    "upwork_jobs": {"query": "api-development"},
    "upwork_services": {"query": "mobile-apps"},
    "upwork_services_info": {
        "query": "https://www.upwork.com/services/product/development-it-mobile-app-developer-android-ios-flutter-application-hybrid-apps-1403673770703212544"
    },
    "usaspending_award": {"query": "CONT_AWD_GSFC0198106DNAS526555_8000_-NONE-_-NONE-."},
    "usaspending_search": {"query": "software. An award URL returns 400."},
    "usatoday_article": {
        "query": "https://www.usatoday.com/story/news/nation/2026/12/06/nolan-wells-death-investigation-update/92940218007/"
    },
    "utilitydive_article": {
        "query": "https://www.utilitydive.com/news/2026-q3-roundup-utilities-seek-to-reassure-investors-amid-election-fallout/875726/"
    },
    "v_20minutes_article": {
        "query": "https://programme-tv.20minutes.fr/programmes/2026-12-06-france-5-1786065380/"
    },
    "variety_article": {
        "query": "https://variety.com/2026/tv/news/snl-amanda-seyfried-mean-girls-elizabeth-holmes-mamma-mia-1236966990/"
    },
    "verkkokauppa_product": {
        "query": "https://www.verkkokauppa.com/fi/product/986497/Sony-WH-1000XM6-vastamelukuulokkeet-musta"
    },
    "verkkokauppa_search": {"query": "sony"},
    "vestiairecollective_product": {
        "query": "https://www.vestiairecollective.com/vetements-femme/vestes/chanel/vesteblouson-chanel-la-petite-veste-noire-en-tweed-rose-73024488.shtml"
    },
    "vestiairecollective_search": {"query": "chanel"},
    "vg247_article": {
        "query": "https://www.vg247.com/ea-sports-fc-26-wonderkids-best-young-players"
    },
    "vikingcruises_search": {"query": "Europe"},
    "vinted_item": {"query": "https://www.vinted.com/items/9437210920-purple-prom-dress"},
    "vinted_search": {"query": "nike"},
    "vinted_user_info": {"query": "https://www.vinted.fr/member/123456789-username"},
    "virginvoyages_sailing": {"query": "4NKW"},
    "vivanuncios_ad": {
        "query": "https://www.vivanuncios.com.mx/a-venta-casa-en-condominio/condominio-fuentes-del-lago/casa-en-condominio-en-condominio-fuentes-del-lago/151361871"
    },
    "vivanuncios_search": {
        "query": "https://www.vivanuncios.com.mx/s-venta-inmuebles/aguascalientes/v1c1097l1000p1"
    },
    "vivareal_property": {
        "query": "https://www.vivareal.com.br/imovel/apartamento-3-quartos-brooklin-zona-sul-sao-paulo-com-garagem-186m2-venda-RS3710000-id-2776423622/"
    },
    "vivareal_search": {"query": "São Paulo"},
    "vox_article": {
        "query": "https://www.vox.com/future-perfect/512970/ai-recursive-self-improvement-extinction"
    },
    "wallapop_ad": {
        "query": "https://es.wallapop.com/item/apple-iphone-16-pro-256gb-titanio-natural-6-3-ios-1329582820"
    },
    "wallapop_search": {"query": "iphone"},
    "walmart_product": {"query": "138762768"},
    "walmart_reviews": {"query": "138762768"},
    "walmart_search": {"query": "bread"},
    "walmart_seller": {"query": "11271"},
    "walmart_suggest": {"query": "apples"},
    "warontherocks_article": {
        "query": "https://warontherocks.com/the-missing-evidence-behind-hegseths-war-college-reforms/"
    },
    "washingtonpost_article": {
        "query": "https://www.washingtonpost.com/politics/2026/12/06/schumer-says-he-will-not-seek-re-election-2028/"
    },
    "website_antibot": {"query": "https://www.example.com"},
    "website_crawler": {"query": "https://example.com"},
    "website_email_phone_extractor": {"query": "https://www.hexa.cc"},
    "website_rendering": {"query": "https://example.com"},
    "website_screenshot": {"url": "https://www.amazon.com/s?k=pokemon"},
    "website_technology": {"query": "https://example.com"},
    "website_webunlocker": {
        "query": "https://www.norauto.fr/t/pneu/w-185-h-55-r-14/ete-s/80-l-h-q.html"
    },
    "weibo_post_info": {"query": "test"},
    "weibo_search": {"query": "test"},
    "welcometothejungle_company": {"query": "alan"},
    "welcometothejungle_search": {"query": "python"},
    "wellfound_company_info": {"query": "https://wellfound.com/company/dataiku"},
    "whatnot_product": {
        "query": "https://www.whatnot.com/listing/TGlzdGluZ05vZGU6MjcxNjExNzgxMQ=="
    },
    "whatnot_search": {"query": "pokemon"},
    "willhaben_ad": {
        "query": "https://www.willhaben.at/iad/kaufen-und-verkaufen/d/fahrrad-28zoll-fahrrad-city-bike-950021218/"
    },
    "willhaben_search": {"query": "fahrrad"},
    "worten_product": {
        "query": "https://www.worten.pt/produtos/protetor-solar-rosto-antimanchas-com-cor-solare-mrkean-5600954015041"
    },
    "worten_search": {"query": "protetor solar rosto"},
    "x_post_info": {"query": "https://x.com/example-user/status/0000000000000000001"},
    "x_profile_info": {"query": "elonmusk"},
    "yahoo_search": {"query": "test"},
    "yahoofinance_article": {
        "query": "https://finance.yahoo.com/technology/article/cyberattacks-and-outages-here-are-all-of-the-major-national-disruptions-in-november-181143019.html"
    },
    "yahoosports_article": {
        "query": "https://sports.yahoo.com/mlb/article/dusty-baker-bruce-bochy-elected-to-baseball-hall-of-fame-by-contemporary-era-committee-012742945.html"
    },
    "yellowpages_business": {
        "query": "https://www.yellowpages.com/los-angeles-ca/mip/anawalt-lumber-13945594?lid=1002108313121"
    },
    "yellowpages_search": {"query": "https://www.yellowpages.com/los-angeles-ca/plumbers"},
    "yelp_business": {"query": "https://www.yelp.com/biz/novela-san-francisco-2"},
    "yelp_reviews": {"query": "cX5dOMkwZ5rqWbeIJpw_Ig"},
    "yelp_search": {
        "query": "https://www.yelp.com/search?find_desc=Cocktail+Bars&find_loc=San+Francisco%2C+CA"
    },
    "zalando_product": {"query": "test"},
    "zalando_search": {"query": "test"},
    "zapimoveis_ad": {
        "query": "https://www.zapimoveis.com.br/imovel/venda-apartamento-3-quartos-mobiliado-jardim-paulista-zona-sul-sao-paulo-sp-170m2-id-2912096343/"
    },
    "zapimoveis_search": {"query": "São Paulo"},
    "zazzle_product": {
        "query": "https://www.zazzle.com/branded_logo_two_tone_coffee_mug-256528848440338952."
    },
    "zazzle_search": {"query": "coffee mug. A product URL returns 400."},
    "zillow_property": {
        "query": "https://www.zillow.com/homedetails/20-Kyle-Ct-Staten-Island-NY-10312/32361983_zpid/"
    },
    "zillow_search": {"query": "https://www.zillow.com/staten-island-ny/"},
    "zonaprop_property": {
        "query": "https://www.zonaprop.com.ar/propiedades/clasificado/veclapin-venta-departamento-2-ambientes-villa-crespo-59096735.html"
    },
    "zonaprop_search": {"query": "capital federal"},
    "zoopla_property": {"query": "https://www.zoopla.co.uk/to-rent/details/73119609/"},
    "zoopla_search": {"query": "https://www.zoopla.co.uk/for-sale/property/manchester/"},
    "zooplus_product": {"query": "705321"},
    "zooplus_search": {"query": "croquettes"},
    "zoro_product": {
        "query": "https://www.zoro.com/3m-safety-glasses-securefit-200-series-scotchgard-anti-fog-frameless-blue-temples-clear-lens-sf201sgaf-blu/i/G1937045/"
    },
    "zoro_search": {"query": "safety glasses"},
}
