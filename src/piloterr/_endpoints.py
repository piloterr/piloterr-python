"""Generated from the Piloterr OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from .models import EndpointDefinition

ENDPOINTS: dict[str, EndpointDefinition] = {
    "abcnetau_article": EndpointDefinition(
        path="/v2/abcnetau/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "abcnetau_search": EndpointDefinition(
        path="/v2/abcnetau/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "aboutyou_product": EndpointDefinition(
        path="/v2/aboutyou/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aboutyou_search": EndpointDefinition(
        path="/v2/aboutyou/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "action_product": EndpointDefinition(
        path="/v2/action/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "action_search": EndpointDefinition(
        path="/v2/action/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "actuenvironnement_article": EndpointDefinition(
        path="/v2/actuenvironnement/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "actuenvironnement_search": EndpointDefinition(
        path="/v2/actuenvironnement/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "adidas_product": EndpointDefinition(
        path="/v2/adidas/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "adidas_search": EndpointDefinition(
        path="/v2/adidas/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aeromotors_product": EndpointDefinition(
        path="/v2/aeromotors/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aeromotors_search": EndpointDefinition(
        path="/v2/aeromotors/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aida_search": EndpointDefinition(
        path="/v2/aida/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "aldi_product": EndpointDefinition(
        path="/v2/aldi/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aldi_search": EndpointDefinition(
        path="/v2/aldi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "alibaba_product": EndpointDefinition(
        path="/v2/alibaba/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "alibaba_search": EndpointDefinition(
        path="/v2/alibaba/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aliexpress_product": EndpointDefinition(
        path="/v2/aliexpress/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aliexpress_product_reviews": EndpointDefinition(
        path="/v2/aliexpress/product/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aliexpress_search": EndpointDefinition(
        path="/v2/aliexpress/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aliexpress_store_product": EndpointDefinition(
        path="/v2/aliexpress/store/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aljazeera_article": EndpointDefinition(
        path="/v2/aljazeera/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "aljazeera_search": EndpointDefinition(
        path="/v2/aljazeera/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "allegro_product": EndpointDefinition(
        path="/v2/allegro/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "allegro_search": EndpointDefinition(
        path="/v2/allegro/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "almonitor_article": EndpointDefinition(
        path="/v2/almonitor/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "almonitor_search": EndpointDefinition(
        path="/v2/almonitor/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "amazon_product": EndpointDefinition(
        path="/v2/amazon/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "amazon_product_offer": EndpointDefinition(
        path="/v2/amazon/product/offer",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "amazon_search": EndpointDefinition(
        path="/v2/amazon/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "apartments_property": EndpointDefinition(
        path="/v2/apartments/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "apartments_search": EndpointDefinition(
        path="/v2/apartments/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "apotea_product": EndpointDefinition(
        path="/v2/apotea/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "apotea_search": EndpointDefinition(
        path="/v2/apotea/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "argenprop_property": EndpointDefinition(
        path="/v2/argenprop/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "argenprop_search": EndpointDefinition(
        path="/v2/argenprop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "argos_product": EndpointDefinition(
        path="/v2/argos/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "argos_search": EndpointDefinition(
        path="/v2/argos/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "arstechnica_article": EndpointDefinition(
        path="/v2/arstechnica/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "arstechnica_search": EndpointDefinition(
        path="/v2/arstechnica/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "arxiv_paper": EndpointDefinition(
        path="/v2/arxiv/paper",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "arxiv_search": EndpointDefinition(
        path="/v2/arxiv/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "asahi_article": EndpointDefinition(
        path="/v2/asahi/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "asahi_search": EndpointDefinition(
        path="/v2/asahi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "asos_product": EndpointDefinition(
        path="/v2/asos/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "asos_search": EndpointDefinition(
        path="/v2/asos/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "auchan_product": EndpointDefinition(
        path="/v2/auchan/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "auchan_search": EndpointDefinition(
        path="/v2/auchan/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autoblog_article": EndpointDefinition(
        path="/v2/autoblog/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autoblog_search": EndpointDefinition(
        path="/v2/autoblog/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "autodoc_product": EndpointDefinition(
        path="/v2/autodoc/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autodoc_product_related": EndpointDefinition(
        path="/v2/autodoc/product/related",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(
            "query",
            "maker_id",
            "vehicle_type",
            "maker_name",
            "product_id",
        ),
    ),
    "autodoc_search": EndpointDefinition(
        path="/v2/autodoc/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autoeurope_result": EndpointDefinition(
        path="/v2/autoeurope/result",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(
            "offer_id",
            "pickup",
            "pickup_date",
            "dropoff_date",
        ),
    ),
    "autoeurope_search": EndpointDefinition(
        path="/v2/autoeurope/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(
            "pickup",
            "pickup_date",
            "dropoff_date",
        ),
    ),
    "autoscout24_ad": EndpointDefinition(
        path="/v2/autoscout24/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autoscout24_search": EndpointDefinition(
        path="/v2/autoscout24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autotrader_ad": EndpointDefinition(
        path="/v2/autotrader/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "autotrader_search": EndpointDefinition(
        path="/v2/autotrader/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bbc_article": EndpointDefinition(
        path="/v2/bbc/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bbc_search": EndpointDefinition(
        path="/v2/bbc/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bellingcat_article": EndpointDefinition(
        path="/v2/bellingcat/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bellingcat_search": EndpointDefinition(
        path="/v2/bellingcat/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "benzinga_article": EndpointDefinition(
        path="/v2/benzinga/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "benzinga_search": EndpointDefinition(
        path="/v2/benzinga/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bestbuy_product": EndpointDefinition(
        path="/v2/bestbuy/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bestbuy_product_reviews": EndpointDefinition(
        path="/v2/bestbuy/product/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bestbuy_search": EndpointDefinition(
        path="/v2/bestbuy/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "betalist_search": EndpointDefinition(
        path="/v2/betalist/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "betalist_startup": EndpointDefinition(
        path="/v2/betalist/startup",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bfmtv_article": EndpointDefinition(
        path="/v2/bfmtv/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bfmtv_search": EndpointDefinition(
        path="/v2/bfmtv/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bhphotovideo_product": EndpointDefinition(
        path="/v2/bhphotovideo/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bhphotovideo_search": EndpointDefinition(
        path="/v2/bhphotovideo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bigmat_product": EndpointDefinition(
        path="/v2/bigmat/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bigmat_search": EndpointDefinition(
        path="/v2/bigmat/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bild_article": EndpointDefinition(
        path="/v2/bild/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bild_search": EndpointDefinition(
        path="/v2/bild/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "billboard_article": EndpointDefinition(
        path="/v2/billboard/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "billboard_search": EndpointDefinition(
        path="/v2/billboard/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bing_search": EndpointDefinition(
        path="/v2/bing/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "biopharmadive_article": EndpointDefinition(
        path="/v2/biopharmadive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "biopharmadive_search": EndpointDefinition(
        path="/v2/biopharmadive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bitiba_product": EndpointDefinition(
        path="/v2/bitiba/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bitiba_search": EndpointDefinition(
        path="/v2/bitiba/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bland_ad": EndpointDefinition(
        path="/v2/bland/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bland_search": EndpointDefinition(
        path="/v2/bland/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bleacherreport_article": EndpointDefinition(
        path="/v2/bleacherreport/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bleacherreport_search": EndpointDefinition(
        path="/v2/bleacherreport/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bleepingcomputer_article": EndpointDefinition(
        path="/v2/bleepingcomputer/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bleepingcomputer_search": EndpointDefinition(
        path="/v2/bleepingcomputer/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "blocket_ad": EndpointDefinition(
        path="/v2/blocket/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "blocket_search": EndpointDefinition(
        path="/v2/blocket/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bol_product": EndpointDefinition(
        path="/v2/bol/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bol_search": EndpointDefinition(
        path="/v2/bol/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_attraction_info": EndpointDefinition(
        path="/v2/booking/attraction/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_attraction_search": EndpointDefinition(
        path="/v2/booking/attraction/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_car_search": EndpointDefinition(
        path="/v2/booking/car/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_destination_countries": EndpointDefinition(
        path="/v2/booking/destination/countries",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "booking_destination_info": EndpointDefinition(
        path="/v2/booking/destination/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_flight_search": EndpointDefinition(
        path="/v2/booking/flight/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_hotel_info": EndpointDefinition(
        path="/v2/booking/hotel/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_hotel_reviews": EndpointDefinition(
        path="/v2/booking/hotel/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_hotel_search": EndpointDefinition(
        path="/v2/booking/hotel/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "booking_location_search": EndpointDefinition(
        path="/v2/booking/location/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "boulanger_product": EndpointDefinition(
        path="/v2/boulanger/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "boulanger_search": EndpointDefinition(
        path="/v2/boulanger/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "boursier_article": EndpointDefinition(
        path="/v2/boursier/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "boursier_search": EndpointDefinition(
        path="/v2/boursier/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "boursorama_article": EndpointDefinition(
        path="/v2/boursorama/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "boursorama_search": EndpointDefinition(
        path="/v2/boursorama/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "brave_search": EndpointDefinition(
        path="/v2/brave/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "breakingdefense_article": EndpointDefinition(
        path="/v2/breakingdefense/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "breakingdefense_search": EndpointDefinition(
        path="/v2/breakingdefense/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "bricklink_product": EndpointDefinition(
        path="/v2/bricklink/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bricklink_search": EndpointDefinition(
        path="/v2/bricklink/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "brickwatch_search": EndpointDefinition(
        path="/v2/brickwatch/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "brickwatch_set": EndpointDefinition(
        path="/v2/brickwatch/set",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bricodepot_product": EndpointDefinition(
        path="/v2/bricodepot/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bricodepot_search": EndpointDefinition(
        path="/v2/bricodepot/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bricorama_product": EndpointDefinition(
        path="/v2/bricorama/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "bricorama_search": EndpointDefinition(
        path="/v2/bricorama/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "businessinsider_article": EndpointDefinition(
        path="/v2/businessinsider/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "businessinsider_search": EndpointDefinition(
        path="/v2/businessinsider/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "canarymedia_article": EndpointDefinition(
        path="/v2/canarymedia/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "canarymedia_search": EndpointDefinition(
        path="/v2/canarymedia/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "capital_article": EndpointDefinition(
        path="/v2/capital/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "capital_search": EndpointDefinition(
        path="/v2/capital/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "capterra_reviews": EndpointDefinition(
        path="/v2/capterra/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "capterra_search": EndpointDefinition(
        path="/v2/capterra/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "carnival_search": EndpointDefinition(
        path="/v2/carnival/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "carrefour_product": EndpointDefinition(
        path="/v2/carrefour/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "carrefour_search": EndpointDefinition(
        path="/v2/carrefour/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "carrefour_suggest": EndpointDefinition(
        path="/v2/carrefour/suggest",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "castorama_product": EndpointDefinition(
        path="/v2/castorama/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "castorama_search": EndpointDefinition(
        path="/v2/castorama/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cbsnews_article": EndpointDefinition(
        path="/v2/cbsnews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cbsnews_search": EndpointDefinition(
        path="/v2/cbsnews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cbssports_article": EndpointDefinition(
        path="/v2/cbssports/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cbssports_search": EndpointDefinition(
        path="/v2/cbssports/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cdiscount_product": EndpointDefinition(
        path="/v2/cdiscount/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cdiscount_product_offer": EndpointDefinition(
        path="/v2/cdiscount/product/offer",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cdiscount_search": EndpointDefinition(
        path="/v2/cdiscount/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "celebritycruises_search": EndpointDefinition(
        path="/v2/celebritycruises/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "centris_property": EndpointDefinition(
        path="/v2/centris/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "centris_search": EndpointDefinition(
        path="/v2/centris/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cfnewsimmo_article": EndpointDefinition(
        path="/v2/cfnewsimmo/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cfnewsimmo_search": EndpointDefinition(
        path="/v2/cfnewsimmo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cfodive_article": EndpointDefinition(
        path="/v2/cfodive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cfodive_search": EndpointDefinition(
        path="/v2/cfodive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "challenges_article": EndpointDefinition(
        path="/v2/challenges/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "challenges_search": EndpointDefinition(
        path="/v2/challenges/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "chewy_product": EndpointDefinition(
        path="/v2/chewy/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "chewy_search": EndpointDefinition(
        path="/v2/chewy/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "chrono24_product": EndpointDefinition(
        path="/v2/chrono24/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "chrono24_search": EndpointDefinition(
        path="/v2/chrono24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "clarin_article": EndpointDefinition(
        path="/v2/clarin/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "clarin_search": EndpointDefinition(
        path="/v2/clarin/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "clearedjobs_job": EndpointDefinition(
        path="/v2/clearedjobs/job",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "clearedjobs_search": EndpointDefinition(
        path="/v2/clearedjobs/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "climatehome_article": EndpointDefinition(
        path="/v2/climatehome/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "climatehome_search": EndpointDefinition(
        path="/v2/climatehome/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cna_article": EndpointDefinition(
        path="/v2/cna/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cna_search": EndpointDefinition(
        path="/v2/cna/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cnbc_article": EndpointDefinition(
        path="/v2/cnbc/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cnbc_search": EndpointDefinition(
        path="/v2/cnbc/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cnn_article": EndpointDefinition(
        path="/v2/cnn/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cnn_search": EndpointDefinition(
        path="/v2/cnn/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cointelegraph_article": EndpointDefinition(
        path="/v2/cointelegraph/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cointelegraph_search": EndpointDefinition(
        path="/v2/cointelegraph/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "company": EndpointDefinition(
        path="/v2/company",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "coolblue_product": EndpointDefinition(
        path="/v2/coolblue/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "coolblue_search": EndpointDefinition(
        path="/v2/coolblue/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "coolshop_product": EndpointDefinition(
        path="/v2/coolshop/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "coolshop_search": EndpointDefinition(
        path="/v2/coolshop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "copart_lot": EndpointDefinition(
        path="/v2/copart/lot",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "copart_search": EndpointDefinition(
        path="/v2/copart/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "corriere_article": EndpointDefinition(
        path="/v2/corriere/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "corriere_search": EndpointDefinition(
        path="/v2/corriere/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "costacrociere_search": EndpointDefinition(
        path="/v2/costacrociere/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "costco_product": EndpointDefinition(
        path="/v2/costco/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "costco_search": EndpointDefinition(
        path="/v2/costco/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "courthousenews_article": EndpointDefinition(
        path="/v2/courthousenews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "courthousenews_search": EndpointDefinition(
        path="/v2/courthousenews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "craigslist_ad": EndpointDefinition(
        path="/v2/craigslist/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "craigslist_search": EndpointDefinition(
        path="/v2/craigslist/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "crunchbase_company_info": EndpointDefinition(
        path="/v2/crunchbase/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "crunchbase_event": EndpointDefinition(
        path="/v2/crunchbase/event",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "crunchbase_funding_round": EndpointDefinition(
        path="/v2/crunchbase/funding_round",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "crunchbase_funding_rounds": EndpointDefinition(
        path="/v2/crunchbase/funding_rounds",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "crunchbase_people_info": EndpointDefinition(
        path="/v2/crunchbase/people/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "crunchbase_search": EndpointDefinition(
        path="/v2/crunchbase/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cultura_product": EndpointDefinition(
        path="/v2/cultura/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cultura_search": EndpointDefinition(
        path="/v2/cultura/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cyberscoop_article": EndpointDefinition(
        path="/v2/cyberscoop/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cyberscoop_search": EndpointDefinition(
        path="/v2/cyberscoop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "cybersecuritydive_article": EndpointDefinition(
        path="/v2/cybersecuritydive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "cybersecuritydive_search": EndpointDefinition(
        path="/v2/cybersecuritydive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "daft_property": EndpointDefinition(
        path="/v2/daft/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "daft_search": EndpointDefinition(
        path="/v2/daft/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dailydev_post": EndpointDefinition(
        path="/v2/dailydev/post",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dailydev_search": EndpointDefinition(
        path="/v2/dailydev/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dailymaverick_article": EndpointDefinition(
        path="/v2/dailymaverick/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dailymaverick_search": EndpointDefinition(
        path="/v2/dailymaverick/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "darkreading_article": EndpointDefinition(
        path="/v2/darkreading/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "darkreading_search": EndpointDefinition(
        path="/v2/darkreading/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "darty_product": EndpointDefinition(
        path="/v2/darty/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "darty_search": EndpointDefinition(
        path="/v2/darty/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "datasets_linkedin_company": EndpointDefinition(
        path="/v2/datasets/linkedin/company",
        methods=("POST",),
        response="json",
        required=(),
    ),
    "dba_ad": EndpointDefinition(
        path="/v2/dba/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dba_search": EndpointDefinition(
        path="/v2/dba/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "deadline_article": EndpointDefinition(
        path="/v2/deadline/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "deadline_search": EndpointDefinition(
        path="/v2/deadline/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "dealseek_deal": EndpointDefinition(
        path="/v2/dealseek/deal",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dealseek_search": EndpointDefinition(
        path="/v2/dealseek/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "decathlon_product": EndpointDefinition(
        path="/v2/decathlon/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "decathlon_search": EndpointDefinition(
        path="/v2/decathlon/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "decrypt_article": EndpointDefinition(
        path="/v2/decrypt/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "decrypt_search": EndpointDefinition(
        path="/v2/decrypt/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "defensenews_article": EndpointDefinition(
        path="/v2/defensenews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "defensenews_search": EndpointDefinition(
        path="/v2/defensenews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "democracynow_article": EndpointDefinition(
        path="/v2/democracynow/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "democracynow_search": EndpointDefinition(
        path="/v2/democracynow/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "depop_product": EndpointDefinition(
        path="/v2/depop/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "depop_search": EndpointDefinition(
        path="/v2/depop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "despegar_ad": EndpointDefinition(
        path="/v2/despegar/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "despegar_flight_search": EndpointDefinition(
        path="/v2/despegar/flight/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "despegar_hotel_rooms": EndpointDefinition(
        path="/v2/despegar/hotel/rooms",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "despegar_location_search": EndpointDefinition(
        path="/v2/despegar/location/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "despegar_search": EndpointDefinition(
        path="/v2/despegar/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "devhunt_product": EndpointDefinition(
        path="/v2/devhunt/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "devhunt_search": EndpointDefinition(
        path="/v2/devhunt/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "digikey_product": EndpointDefinition(
        path="/v2/digikey/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "digikey_search": EndpointDefinition(
        path="/v2/digikey/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "dior_product": EndpointDefinition(
        path="/v2/dior/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "doaj_article": EndpointDefinition(
        path="/v2/doaj/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "doaj_journal": EndpointDefinition(
        path="/v2/doaj/journal",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "doaj_search": EndpointDefinition(
        path="/v2/doaj/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "domain_dnsbl": EndpointDefinition(
        path="/v2/domain/dnsbl",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "domain_malicious": EndpointDefinition(
        path="/v2/domain/malicious",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "domain_whois": EndpointDefinition(
        path="/v2/domain/whois",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "domaincomau_property": EndpointDefinition(
        path="/v2/domaincomau/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "domaincomau_search": EndpointDefinition(
        path="/v2/domaincomau/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "donedeal_ad": EndpointDefinition(
        path="/v2/donedeal/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "donedeal_search": EndpointDefinition(
        path="/v2/donedeal/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "duckduckgo_search": EndpointDefinition(
        path="/v2/duckduckgo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "e360_article": EndpointDefinition(
        path="/v2/e360/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "e360_search": EndpointDefinition(
        path="/v2/e360/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "ebay_product": EndpointDefinition(
        path="/v2/ebay/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ebay_search": EndpointDefinition(
        path="/v2/ebay/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elcorteingles_product": EndpointDefinition(
        path="/v2/elcorteingles/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elcorteingles_search": EndpointDefinition(
        path="/v2/elcorteingles/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eleclerc_product": EndpointDefinition(
        path="/v2/eleclerc/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eleclerc_search": EndpointDefinition(
        path="/v2/eleclerc/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eleclerc_suggest": EndpointDefinition(
        path="/v2/eleclerc/suggest",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "electrek_article": EndpointDefinition(
        path="/v2/electrek/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "electrek_search": EndpointDefinition(
        path="/v2/electrek/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "elkjop_product": EndpointDefinition(
        path="/v2/elkjop/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elkjop_search": EndpointDefinition(
        path="/v2/elkjop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elko_product": EndpointDefinition(
        path="/v2/elko/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elko_search": EndpointDefinition(
        path="/v2/elko/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elmundo_article": EndpointDefinition(
        path="/v2/elmundo/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elmundo_search": EndpointDefinition(
        path="/v2/elmundo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "elpais_article": EndpointDefinition(
        path="/v2/elpais/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "elpais_search": EndpointDefinition(
        path="/v2/elpais/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "email_analyzes": EndpointDefinition(
        path="/v2/email/analyzes",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "email_finder": EndpointDefinition(
        path="/v2/email/finder",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "email_verify": EndpointDefinition(
        path="/v2/email/verify",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "endclothing_product": EndpointDefinition(
        path="/v2/endclothing/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "endclothing_search": EndpointDefinition(
        path="/v2/endclothing/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "endpoints_article": EndpointDefinition(
        path="/v2/endpoints/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "endpoints_search": EndpointDefinition(
        path="/v2/endpoints/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "epicgames_product": EndpointDefinition(
        path="/v2/epicgames/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "epicgames_search": EndpointDefinition(
        path="/v2/epicgames/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "etsy_listing": EndpointDefinition(
        path="/v2/etsy/listing",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "etsy_search": EndpointDefinition(
        path="/v2/etsy/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eurogamer_article": EndpointDefinition(
        path="/v2/eurogamer/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eurogamer_search": EndpointDefinition(
        path="/v2/eurogamer/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "euronews_article": EndpointDefinition(
        path="/v2/euronews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "euronews_search": EndpointDefinition(
        path="/v2/euronews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "europages_company": EndpointDefinition(
        path="/v2/europages/company",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "europages_search": EndpointDefinition(
        path="/v2/europages/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eventbrite_event": EndpointDefinition(
        path="/v2/eventbrite/event",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "eventbrite_search": EndpointDefinition(
        path="/v2/eventbrite/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "expedia_ad": EndpointDefinition(
        path="/v2/expedia/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "expedia_flight": EndpointDefinition(
        path="/v2/expedia/flight",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "expedia_search": EndpointDefinition(
        path="/v2/expedia/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fashionphile_product": EndpointDefinition(
        path="/v2/fashionphile/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fashionphile_search": EndpointDefinition(
        path="/v2/fashionphile/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fastcompany_article": EndpointDefinition(
        path="/v2/fastcompany/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fastcompany_search": EndpointDefinition(
        path="/v2/fastcompany/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "faz_article": EndpointDefinition(
        path="/v2/faz/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "faz_search": EndpointDefinition(
        path="/v2/faz/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "fazier_product": EndpointDefinition(
        path="/v2/fazier/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fazier_search": EndpointDefinition(
        path="/v2/fazier/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "feedback": EndpointDefinition(
        path="/v2/feedback",
        methods=("POST",),
        response="json",
        required=("message",),
    ),
    "fiercepharma_article": EndpointDefinition(
        path="/v2/fiercepharma/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fiercepharma_search": EndpointDefinition(
        path="/v2/fiercepharma/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "finder_chewy_products": EndpointDefinition(
        path="/v2/finder/chewy-products",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "finder_eleclerc_stores": EndpointDefinition(
        path="/v2/finder/eleclerc-stores",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_google_countries": EndpointDefinition(
        path="/v2/finder/google-countries",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_google_languages": EndpointDefinition(
        path="/v2/finder/google-languages",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_google_locations": EndpointDefinition(
        path="/v2/finder/google-locations",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_leroymerlin_products": EndpointDefinition(
        path="/v2/finder/leroymerlin-products",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "finder_leroymerlin_stores": EndpointDefinition(
        path="/v2/finder/leroymerlin-stores",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_linkedin_industries": EndpointDefinition(
        path="/v2/finder/linkedin-industries",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finder_mrbricolage_stores": EndpointDefinition(
        path="/v2/finder/mrbricolage-stores",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "finn_ad": EndpointDefinition(
        path="/v2/finn/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "finn_search": EndpointDefinition(
        path="/v2/finn/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fiverr_profile_info": EndpointDefinition(
        path="/v2/fiverr/profile/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fiverr_search": EndpointDefinition(
        path="/v2/fiverr/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "flipkart_product": EndpointDefinition(
        path="/v2/flipkart/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "flipkart_search": EndpointDefinition(
        path="/v2/flipkart/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fnac_product": EndpointDefinition(
        path="/v2/fnac/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fnac_search": EndpointDefinition(
        path="/v2/fnac/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "folha_article": EndpointDefinition(
        path="/v2/folha/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "folha_search": EndpointDefinition(
        path="/v2/folha/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "forbes_article": EndpointDefinition(
        path="/v2/forbes/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "forbes_search": EndpointDefinition(
        path="/v2/forbes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "foreignpolicy_article": EndpointDefinition(
        path="/v2/foreignpolicy/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "foreignpolicy_search": EndpointDefinition(
        path="/v2/foreignpolicy/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "forever21_product": EndpointDefinition(
        path="/v2/forever21/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fortune_article": EndpointDefinition(
        path="/v2/fortune/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fortune_search": EndpointDefinition(
        path="/v2/fortune/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "fotocasa_ad": EndpointDefinition(
        path="/v2/fotocasa/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fotocasa_search": EndpointDefinition(
        path="/v2/fotocasa/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "foxnews_article": EndpointDefinition(
        path="/v2/foxnews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "foxnews_search": EndpointDefinition(
        path="/v2/foxnews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "france24_article": EndpointDefinition(
        path="/v2/france24/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "france24_search": EndpointDefinition(
        path="/v2/france24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "franceinfo_article": EndpointDefinition(
        path="/v2/franceinfo/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "franceinfo_search": EndpointDefinition(
        path="/v2/franceinfo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "franchisedirect_franchise": EndpointDefinition(
        path="/v2/franchisedirect/franchise",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "franchisedirect_search": EndpointDefinition(
        path="/v2/franchisedirect/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "freightwaves_article": EndpointDefinition(
        path="/v2/freightwaves/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "freightwaves_search": EndpointDefinition(
        path="/v2/freightwaves/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "fressnapf_product": EndpointDefinition(
        path="/v2/fressnapf/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fressnapf_search": EndpointDefinition(
        path="/v2/fressnapf/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fromjapan_auction": EndpointDefinition(
        path="/v2/fromjapan/auction",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "fromjapan_search": EndpointDefinition(
        path="/v2/fromjapan/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "funda_property": EndpointDefinition(
        path="/v2/funda/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "funda_search": EndpointDefinition(
        path="/v2/funda/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "g2_product_info": EndpointDefinition(
        path="/v2/g2/product/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "gamekult_article": EndpointDefinition(
        path="/v2/gamekult/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "gamekult_search": EndpointDefinition(
        path="/v2/gamekult/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "github_user_info": EndpointDefinition(
        path="/v2/github/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "glassdoor_company_info": EndpointDefinition(
        path="/v2/glassdoor/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "glassdoor_company_search": EndpointDefinition(
        path="/v2/glassdoor/company/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "glassdoor_job_info": EndpointDefinition(
        path="/v2/glassdoor/job/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "glassdoor_job_search": EndpointDefinition(
        path="/v2/glassdoor/job/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "globeandmail_article": EndpointDefinition(
        path="/v2/globeandmail/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "globeandmail_search": EndpointDefinition(
        path="/v2/globeandmail/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "globest_article": EndpointDefinition(
        path="/v2/globest/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "globest_search": EndpointDefinition(
        path="/v2/globest/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "goat_prices": EndpointDefinition(
        path="/v2/goat/prices",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "goat_product": EndpointDefinition(
        path="/v2/goat/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "goat_search": EndpointDefinition(
        path="/v2/goat/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "goat_trends": EndpointDefinition(
        path="/v2/goat/trends",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "goodreads_book": EndpointDefinition(
        path="/v2/goodreads/book",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "goodreads_search": EndpointDefinition(
        path="/v2/goodreads/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_images": EndpointDefinition(
        path="/v2/google/images",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_jobs": EndpointDefinition(
        path="/v2/google/jobs",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_maps": EndpointDefinition(
        path="/v2/google/maps",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_news": EndpointDefinition(
        path="/v2/google/news",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_search": EndpointDefinition(
        path="/v2/google/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_search_ai": EndpointDefinition(
        path="/v2/google/search/ai",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_search_autocomplete": EndpointDefinition(
        path="/v2/google/search/autocomplete",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_shopping": EndpointDefinition(
        path="/v2/google/shopping",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "google_videos": EndpointDefinition(
        path="/v2/google/videos",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "googleadstransparency_ad": EndpointDefinition(
        path="/v2/googleadstransparency/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "googleadstransparency_search": EndpointDefinition(
        path="/v2/googleadstransparency/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "grainger_product": EndpointDefinition(
        path="/v2/grainger/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "grainger_search": EndpointDefinition(
        path="/v2/grainger/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "greenhouse_job": EndpointDefinition(
        path="/v2/greenhouse/job",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "greenhouse_search": EndpointDefinition(
        path="/v2/greenhouse/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "grist_article": EndpointDefinition(
        path="/v2/grist/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "grist_search": EndpointDefinition(
        path="/v2/grist/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "grocerydive_article": EndpointDefinition(
        path="/v2/grocerydive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "grocerydive_search": EndpointDefinition(
        path="/v2/grocerydive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "gsaelibrary_contract": EndpointDefinition(
        path="/v2/gsaelibrary/contract",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "gsaelibrary_search": EndpointDefinition(
        path="/v2/gsaelibrary/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "guloggratis_ad": EndpointDefinition(
        path="/v2/guloggratis/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "guloggratis_search": EndpointDefinition(
        path="/v2/guloggratis/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "gumtree_ad": EndpointDefinition(
        path="/v2/gumtree/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "gumtree_search": EndpointDefinition(
        path="/v2/gumtree/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "haaretz_article": EndpointDefinition(
        path="/v2/haaretz/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "haaretz_search": EndpointDefinition(
        path="/v2/haaretz/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "hackernews_item": EndpointDefinition(
        path="/v2/hackernews/item",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hackernews_search": EndpointDefinition(
        path="/v2/hackernews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hackernews_user": EndpointDefinition(
        path="/v2/hackernews/user",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "healthcaredive_article": EndpointDefinition(
        path="/v2/healthcaredive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "healthcaredive_search": EndpointDefinition(
        path="/v2/healthcaredive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "hermes_product": EndpointDefinition(
        path="/v2/hermes/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hindustantimes_article": EndpointDefinition(
        path="/v2/hindustantimes/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hindustantimes_search": EndpointDefinition(
        path="/v2/hindustantimes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "hm_product": EndpointDefinition(
        path="/v2/hm/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hm_search": EndpointDefinition(
        path="/v2/hm/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hollywoodreporter_article": EndpointDefinition(
        path="/v2/hollywoodreporter/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hollywoodreporter_search": EndpointDefinition(
        path="/v2/hollywoodreporter/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "homestra_ad": EndpointDefinition(
        path="/v2/homestra/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "homestra_search": EndpointDefinition(
        path="/v2/homestra/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "housingwire_article": EndpointDefinition(
        path="/v2/housingwire/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "housingwire_search": EndpointDefinition(
        path="/v2/housingwire/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "hrdive_article": EndpointDefinition(
        path="/v2/hrdive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "hrdive_search": EndpointDefinition(
        path="/v2/hrdive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "huffpost_article": EndpointDefinition(
        path="/v2/huffpost/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "huffpost_search": EndpointDefinition(
        path="/v2/huffpost/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "huggingface_model": EndpointDefinition(
        path="/v2/huggingface/model",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "huggingface_search": EndpointDefinition(
        path="/v2/huggingface/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "huuto_ad": EndpointDefinition(
        path="/v2/huuto/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "huuto_search": EndpointDefinition(
        path="/v2/huuto/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "idealista_property": EndpointDefinition(
        path="/v2/idealista/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "idealista_provinces": EndpointDefinition(
        path="/v2/idealista/provinces",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "idealista_search": EndpointDefinition(
        path="/v2/idealista/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "idealo_product": EndpointDefinition(
        path="/v2/idealo/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "idealo_search": EndpointDefinition(
        path="/v2/idealo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ign_article": EndpointDefinition(
        path="/v2/ign/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ign_search": EndpointDefinition(
        path="/v2/ign/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "ikea_product": EndpointDefinition(
        path="/v2/ikea/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ikea_search": EndpointDefinition(
        path="/v2/ikea/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "immobilienscout24_property": EndpointDefinition(
        path="/v2/immobilienscout24/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "immobilienscout24_search": EndpointDefinition(
        path="/v2/immobilienscout24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "immoscout24ch_search": EndpointDefinition(
        path="/v2/immoscout24ch/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "immowelt_property": EndpointDefinition(
        path="/v2/immowelt/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "immowelt_search": EndpointDefinition(
        path="/v2/immowelt/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "imoveisweb_property": EndpointDefinition(
        path="/v2/imoveisweb/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "imoveisweb_search": EndpointDefinition(
        path="/v2/imoveisweb/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indeed_company_info": EndpointDefinition(
        path="/v2/indeed/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indeed_company_search": EndpointDefinition(
        path="/v2/indeed/company/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indeed_job_info": EndpointDefinition(
        path="/v2/indeed/job/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indeed_job_salary": EndpointDefinition(
        path="/v2/indeed/job/salary",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indeed_job_search": EndpointDefinition(
        path="/v2/indeed/job/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "independent_article": EndpointDefinition(
        path="/v2/independent/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "independent_search": EndpointDefinition(
        path="/v2/independent/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "indiehackers_product": EndpointDefinition(
        path="/v2/indiehackers/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "indiehackers_search": EndpointDefinition(
        path="/v2/indiehackers/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inet_product": EndpointDefinition(
        path="/v2/inet/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inet_search": EndpointDefinition(
        path="/v2/inet/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inkstick_article": EndpointDefinition(
        path="/v2/inkstick/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inkstick_search": EndpointDefinition(
        path="/v2/inkstick/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "inman_article": EndpointDefinition(
        path="/v2/inman/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inman_search": EndpointDefinition(
        path="/v2/inman/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "inmuebles24_ad": EndpointDefinition(
        path="/v2/inmuebles24/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "inmuebles24_search": EndpointDefinition(
        path="/v2/inmuebles24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "insideclimatenews_article": EndpointDefinition(
        path="/v2/insideclimatenews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "insideclimatenews_search": EndpointDefinition(
        path="/v2/insideclimatenews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "instagram_post_info": EndpointDefinition(
        path="/v2/instagram/post/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "instagram_user_info": EndpointDefinition(
        path="/v2/instagram/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "intermarche_product": EndpointDefinition(
        path="/v2/intermarche/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(
            "query",
            "shop_id",
        ),
    ),
    "intermarche_search": EndpointDefinition(
        path="/v2/intermarche/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(
            "query",
            "shop_id",
        ),
    ),
    "intersport_product": EndpointDefinition(
        path="/v2/intersport/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "intersport_search": EndpointDefinition(
        path="/v2/intersport/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jamesedition_property": EndpointDefinition(
        path="/v2/jamesedition/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jamesedition_search": EndpointDefinition(
        path="/v2/jamesedition/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jeuneafrique_article": EndpointDefinition(
        path="/v2/jeuneafrique/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jeuneafrique_search": EndpointDefinition(
        path="/v2/jeuneafrique/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "jeuxvideo_article": EndpointDefinition(
        path="/v2/jeuxvideo/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jeuxvideo_search": EndpointDefinition(
        path="/v2/jeuxvideo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "jobs": EndpointDefinition(
        path="/v1/jobs/{id}",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "jofogas_ad": EndpointDefinition(
        path="/v2/jofogas/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "jofogas_search": EndpointDefinition(
        path="/v2/jofogas/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "joybuy_product": EndpointDefinition(
        path="/v2/joybuy/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "joybuy_search": EndpointDefinition(
        path="/v2/joybuy/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kffhealthnews_article": EndpointDefinition(
        path="/v2/kffhealthnews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kffhealthnews_search": EndpointDefinition(
        path="/v2/kffhealthnews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "kick_user_info": EndpointDefinition(
        path="/v2/kick/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kijiji_ad": EndpointDefinition(
        path="/v2/kijiji/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kijiji_search": EndpointDefinition(
        path="/v2/kijiji/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kleinanzeigen_ad": EndpointDefinition(
        path="/v2/kleinanzeigen/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kleinanzeigen_search": EndpointDefinition(
        path="/v2/kleinanzeigen/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "komplett_product": EndpointDefinition(
        path="/v2/komplett/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "komplett_search": EndpointDefinition(
        path="/v2/komplett/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "koreaherald_article": EndpointDefinition(
        path="/v2/koreaherald/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "koreaherald_search": EndpointDefinition(
        path="/v2/koreaherald/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "kotaku_article": EndpointDefinition(
        path="/v2/kotaku/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kotaku_search": EndpointDefinition(
        path="/v2/kotaku/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "krebs_article": EndpointDefinition(
        path="/v2/krebs/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "krebs_search": EndpointDefinition(
        path="/v2/krebs/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "kroger_product": EndpointDefinition(
        path="/v2/kroger/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "kroger_search": EndpointDefinition(
        path="/v2/kroger/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lacroix_article": EndpointDefinition(
        path="/v2/lacroix/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lacroix_search": EndpointDefinition(
        path="/v2/lacroix/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lamudi_ad": EndpointDefinition(
        path="/v2/lamudi/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lamudi_search": EndpointDefinition(
        path="/v2/lamudi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "latimes_article": EndpointDefinition(
        path="/v2/latimes/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "latimes_search": EndpointDefinition(
        path="/v2/latimes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "launchingnext_search": EndpointDefinition(
        path="/v2/launchingnext/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "launchingnext_startup": EndpointDefinition(
        path="/v2/launchingnext/startup",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leboncoin_ad": EndpointDefinition(
        path="/v2/leboncoin/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leboncoin_search": EndpointDefinition(
        path="/v2/leboncoin/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leboncoin_search_api": EndpointDefinition(
        path="/v2/leboncoin/search_api",
        methods=("POST",),
        response="json",
        required=(),
    ),
    "lefigaro_article": EndpointDefinition(
        path="/v2/lefigaro/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lefigaro_search": EndpointDefinition(
        path="/v2/lefigaro/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lego_product": EndpointDefinition(
        path="/v2/lego/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lego_search": EndpointDefinition(
        path="/v2/lego/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lemonde_article": EndpointDefinition(
        path="/v2/lemonde/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lemonde_search": EndpointDefinition(
        path="/v2/lemonde/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lenovo_product": EndpointDefinition(
        path="/v2/lenovo/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lenovo_search": EndpointDefinition(
        path="/v2/lenovo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leparisien_article": EndpointDefinition(
        path="/v2/leparisien/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leparisien_search": EndpointDefinition(
        path="/v2/leparisien/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lequipe_article": EndpointDefinition(
        path="/v2/lequipe/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lequipe_search": EndpointDefinition(
        path="/v2/lequipe/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "leroymerlin_product": EndpointDefinition(
        path="/v2/leroymerlin/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "leroymerlin_search": EndpointDefinition(
        path="/v2/leroymerlin/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lesechos_article": EndpointDefinition(
        path="/v2/lesechos/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lesechos_search": EndpointDefinition(
        path="/v2/lesechos/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lexpress_article": EndpointDefinition(
        path="/v2/lexpress/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lexpress_search": EndpointDefinition(
        path="/v2/lexpress/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lidl_product": EndpointDefinition(
        path="/v2/lidl/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lidl_search": EndpointDefinition(
        path="/v2/lidl/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedin_company_info": EndpointDefinition(
        path="/v2/linkedin/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "linkedin_job_count": EndpointDefinition(
        path="/v2/linkedin/job/count",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "linkedin_job_info": EndpointDefinition(
        path="/v2/linkedin/job/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedin_job_search": EndpointDefinition(
        path="/v2/linkedin/job/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "linkedin_job_suggest": EndpointDefinition(
        path="/v2/linkedin/job/suggest",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedin_post_info": EndpointDefinition(
        path="/v2/linkedin/post/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedin_product_info": EndpointDefinition(
        path="/v2/linkedin/product/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedin_profile_info": EndpointDefinition(
        path="/v2/linkedin/profile/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedinadlibrary_ad": EndpointDefinition(
        path="/v2/linkedinadlibrary/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "linkedinadlibrary_search": EndpointDefinition(
        path="/v2/linkedinadlibrary/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "lobs_article": EndpointDefinition(
        path="/v2/lobs/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "lobs_search": EndpointDefinition(
        path="/v2/lobs/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "loopnet_property": EndpointDefinition(
        path="/v2/loopnet/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "loopnet_search": EndpointDefinition(
        path="/v2/loopnet/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "macys_product": EndpointDefinition(
        path="/v2/macys/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "macys_search": EndpointDefinition(
        path="/v2/macys/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "maersk_tracking": EndpointDefinition(
        path="/v2/maersk/tracking",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mango_product": EndpointDefinition(
        path="/v2/mango/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mango_search": EndpointDefinition(
        path="/v2/mango/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "manomano_product": EndpointDefinition(
        path="/v2/manomano/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "manomano_product_offer": EndpointDefinition(
        path="/v2/manomano/product/offer",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "manomano_search": EndpointDefinition(
        path="/v2/manomano/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "marianne_article": EndpointDefinition(
        path="/v2/marianne/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "marianne_search": EndpointDefinition(
        path="/v2/marianne/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "marketingdive_article": EndpointDefinition(
        path="/v2/marketingdive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "marketingdive_search": EndpointDefinition(
        path="/v2/marketingdive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "marktplaats_ad": EndpointDefinition(
        path="/v2/marktplaats/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "marktplaats_search": EndpointDefinition(
        path="/v2/marktplaats/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mascus_ad": EndpointDefinition(
        path="/v2/mascus/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mascus_search": EndpointDefinition(
        path="/v2/mascus/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mediamarkt_product": EndpointDefinition(
        path="/v2/mediamarkt/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mediamarkt_search": EndpointDefinition(
        path="/v2/mediamarkt/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mekonomen_product": EndpointDefinition(
        path="/v2/mekonomen/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mekonomen_search": EndpointDefinition(
        path="/v2/mekonomen/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mercari_item": EndpointDefinition(
        path="/v2/mercari/item",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mercari_search": EndpointDefinition(
        path="/v2/mercari/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "microlaunch_product": EndpointDefinition(
        path="/v2/microlaunch/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "microlaunch_search": EndpointDefinition(
        path="/v2/microlaunch/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "micromania_product": EndpointDefinition(
        path="/v2/micromania/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "micromania_search": EndpointDefinition(
        path="/v2/micromania/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "milanuncios_search": EndpointDefinition(
        path="/v2/milanuncios/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mobile_ad": EndpointDefinition(
        path="/v2/mobile/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mobile_search": EndpointDefinition(
        path="/v2/mobile/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mongabay_article": EndpointDefinition(
        path="/v2/mongabay/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "mongabay_search": EndpointDefinition(
        path="/v2/mongabay/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "morele_product": EndpointDefinition(
        path="/v2/morele/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "morele_search": EndpointDefinition(
        path="/v2/morele/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "motherjones_article": EndpointDefinition(
        path="/v2/motherjones/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "motherjones_search": EndpointDefinition(
        path="/v2/motherjones/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "motor1_article": EndpointDefinition(
        path="/v2/motor1/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "motor1_search": EndpointDefinition(
        path="/v2/motor1/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "mrbricolage_suggest": EndpointDefinition(
        path="/v2/mrbricolage/suggest",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "msc_search": EndpointDefinition(
        path="/v2/msc/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "myntra_product": EndpointDefinition(
        path="/v2/myntra/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "myntra_search": EndpointDefinition(
        path="/v2/myntra/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nationalmortgagenews_article": EndpointDefinition(
        path="/v2/nationalmortgagenews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nationalmortgagenews_search": EndpointDefinition(
        path="/v2/nationalmortgagenews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "nbcnews_article": EndpointDefinition(
        path="/v2/nbcnews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nbcnews_search": EndpointDefinition(
        path="/v2/nbcnews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "newegg_product": EndpointDefinition(
        path="/v2/newegg/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "newegg_search": EndpointDefinition(
        path="/v2/newegg/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "news24_article": EndpointDefinition(
        path="/v2/news24/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "news24_search": EndpointDefinition(
        path="/v2/news24/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "newsweek_article": EndpointDefinition(
        path="/v2/newsweek/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "newsweek_search": EndpointDefinition(
        path="/v2/newsweek/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "nike_product": EndpointDefinition(
        path="/v2/nike/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "northdata_company": EndpointDefinition(
        path="/v2/northdata/company",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "northdata_search": EndpointDefinition(
        path="/v2/northdata/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nos_article": EndpointDefinition(
        path="/v2/nos/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nos_search": EndpointDefinition(
        path="/v2/nos/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "novethic_article": EndpointDefinition(
        path="/v2/novethic/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "novethic_search": EndpointDefinition(
        path="/v2/novethic/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "npi_provider": EndpointDefinition(
        path="/v2/npi/provider",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "npi_search": EndpointDefinition(
        path="/v2/npi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "npr_article": EndpointDefinition(
        path="/v2/npr/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "npr_search": EndpointDefinition(
        path="/v2/npr/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "nypost_article": EndpointDefinition(
        path="/v2/nypost/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "nypost_search": EndpointDefinition(
        path="/v2/nypost/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "oceanio_search": EndpointDefinition(
        path="/v2/oceanio/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "offerup_search": EndpointDefinition(
        path="/v2/offerup/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "olx_ad": EndpointDefinition(
        path="/v2/olx/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "olx_search": EndpointDefinition(
        path="/v2/olx/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "openhunts_product": EndpointDefinition(
        path="/v2/openhunts/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "openhunts_search": EndpointDefinition(
        path="/v2/openhunts/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "opisto_product": EndpointDefinition(
        path="/v2/opisto/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "opisto_search": EndpointDefinition(
        path="/v2/opisto/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "oscaro_product": EndpointDefinition(
        path="/v2/oscaro/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "oscaro_search": EndpointDefinition(
        path="/v2/oscaro/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ouestfrance_article": EndpointDefinition(
        path="/v2/ouestfrance/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ouestfrance_search": EndpointDefinition(
        path="/v2/ouestfrance/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "ovoko_ad": EndpointDefinition(
        path="/v2/ovoko/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ovoko_search": EndpointDefinition(
        path="/v2/ovoko/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "owler_company_info": EndpointDefinition(
        path="/v2/owler/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "owler_search": EndpointDefinition(
        path="/v2/owler/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pagesjaunes_page_info": EndpointDefinition(
        path="/v2/pagesjaunes/page/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pagesjaunes_search": EndpointDefinition(
        path="/v2/pagesjaunes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "patreon_profile_info": EndpointDefinition(
        path="/v2/patreon/profile/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "patreon_search": EndpointDefinition(
        path="/v2/patreon/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pcgamer_article": EndpointDefinition(
        path="/v2/pcgamer/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pcgamer_search": EndpointDefinition(
        path="/v2/pcgamer/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "peerlist_launch": EndpointDefinition(
        path="/v2/peerlist/launch",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "peerlist_search": EndpointDefinition(
        path="/v2/peerlist/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "petsmart_product": EndpointDefinition(
        path="/v2/petsmart/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "petsmart_search": EndpointDefinition(
        path="/v2/petsmart/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "picard_product": EndpointDefinition(
        path="/v2/picard/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "picard_search": EndpointDefinition(
        path="/v2/picard/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pinterest_user_info": EndpointDefinition(
        path="/v2/pinterest/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pitchbook_company_info": EndpointDefinition(
        path="/v2/pitchbook/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pitchbook_search": EndpointDefinition(
        path="/v2/pitchbook/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pointp_product": EndpointDefinition(
        path="/v2/pointp/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "pointp_search": EndpointDefinition(
        path="/v2/pointp/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "polygon_article": EndpointDefinition(
        path="/v2/polygon/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "polygon_search": EndpointDefinition(
        path="/v2/polygon/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "poshmark_product": EndpointDefinition(
        path="/v2/poshmark/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "poshmark_search": EndpointDefinition(
        path="/v2/poshmark/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "prnewswire_article": EndpointDefinition(
        path="/v2/prnewswire/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "prnewswire_search": EndpointDefinition(
        path="/v2/prnewswire/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "producthunt_product_info": EndpointDefinition(
        path="/v2/producthunt/product/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "propublica_article": EndpointDefinition(
        path="/v2/propublica/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "propublica_search": EndpointDefinition(
        path="/v2/propublica/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "proshop_product": EndpointDefinition(
        path="/v2/proshop/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "proshop_search": EndpointDefinition(
        path="/v2/proshop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "puma_product": EndpointDefinition(
        path="/v2/puma/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "puma_search": EndpointDefinition(
        path="/v2/puma/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "quoka_ad": EndpointDefinition(
        path="/v2/quoka/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "quoka_search": EndpointDefinition(
        path="/v2/quoka/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rappi_product": EndpointDefinition(
        path="/v2/rappi/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rappi_search": EndpointDefinition(
        path="/v2/rappi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ratemyprofessors_professor": EndpointDefinition(
        path="/v2/ratemyprofessors/professor",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ratemyprofessors_search": EndpointDefinition(
        path="/v2/ratemyprofessors/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "realestatecomau_search": EndpointDefinition(
        path="/v2/realestatecomau/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "realtor_property": EndpointDefinition(
        path="/v2/realtor/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "realtor_search": EndpointDefinition(
        path="/v2/realtor/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "redfin_property": EndpointDefinition(
        path="/v2/redfin/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "redfin_search": EndpointDefinition(
        path="/v2/redfin/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reichelt_product": EndpointDefinition(
        path="/v2/reichelt/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reichelt_search": EndpointDefinition(
        path="/v2/reichelt/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reporterre_article": EndpointDefinition(
        path="/v2/reporterre/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reporterre_search": EndpointDefinition(
        path="/v2/reporterre/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "repubblica_article": EndpointDefinition(
        path="/v2/repubblica/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "repubblica_search": EndpointDefinition(
        path="/v2/repubblica/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "responsiblestatecraft_article": EndpointDefinition(
        path="/v2/responsiblestatecraft/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "responsiblestatecraft_search": EndpointDefinition(
        path="/v2/responsiblestatecraft/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "restaurantdive_article": EndpointDefinition(
        path="/v2/restaurantdive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "restaurantdive_search": EndpointDefinition(
        path="/v2/restaurantdive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "retaildive_article": EndpointDefinition(
        path="/v2/retaildive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "retaildive_search": EndpointDefinition(
        path="/v2/retaildive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "reuters_article": EndpointDefinition(
        path="/v2/reuters/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reuters_search": EndpointDefinition(
        path="/v2/reuters/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reverb_product": EndpointDefinition(
        path="/v2/reverb/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "reverb_search": EndpointDefinition(
        path="/v2/reverb/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rexel_product": EndpointDefinition(
        path="/v2/rexel/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rexel_search": EndpointDefinition(
        path="/v2/rexel/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rfi_article": EndpointDefinition(
        path="/v2/rfi/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rfi_search": EndpointDefinition(
        path="/v2/rfi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "rightmove_property": EndpointDefinition(
        path="/v2/rightmove/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rightmove_search": EndpointDefinition(
        path="/v2/rightmove/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rockpapershotgun_article": EndpointDefinition(
        path="/v2/rockpapershotgun/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rockpapershotgun_search": EndpointDefinition(
        path="/v2/rockpapershotgun/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "royalcaribbean_search": EndpointDefinition(
        path="/v2/royalcaribbean/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "rsonline_product": EndpointDefinition(
        path="/v2/rsonline/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rsonline_search": EndpointDefinition(
        path="/v2/rsonline/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rtbf_article": EndpointDefinition(
        path="/v2/rtbf/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rtbf_search": EndpointDefinition(
        path="/v2/rtbf/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "rts_article": EndpointDefinition(
        path="/v2/rts/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rts_search": EndpointDefinition(
        path="/v2/rts/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "rusi_article": EndpointDefinition(
        path="/v2/rusi/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "rusi_search": EndpointDefinition(
        path="/v2/rusi/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "saashub_alternatives": EndpointDefinition(
        path="/v2/saashub/alternatives",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "saashub_product": EndpointDefinition(
        path="/v2/saashub/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "saashub_search": EndpointDefinition(
        path="/v2/saashub/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "scmp_article": EndpointDefinition(
        path="/v2/scmp/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "scmp_search": EndpointDefinition(
        path="/v2/scmp/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "scotusblog_article": EndpointDefinition(
        path="/v2/scotusblog/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "scotusblog_search": EndpointDefinition(
        path="/v2/scotusblog/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "securityweek_article": EndpointDefinition(
        path="/v2/securityweek/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "securityweek_search": EndpointDefinition(
        path="/v2/securityweek/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "seek_job": EndpointDefinition(
        path="/v2/seek/job",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seek_search": EndpointDefinition(
        path="/v2/seek/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seekingalpha_article": EndpointDefinition(
        path="/v2/seekingalpha/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seekingalpha_search": EndpointDefinition(
        path="/v2/seekingalpha/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "seloger_agency": EndpointDefinition(
        path="/v2/seloger/agency",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seloger_agency_rent": EndpointDefinition(
        path="/v2/seloger/agency/rent",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seloger_agency_sale": EndpointDefinition(
        path="/v2/seloger/agency/sale",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seloger_property": EndpointDefinition(
        path="/v2/seloger/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "seloger_search": EndpointDefinition(
        path="/v2/seloger/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "sephora_product": EndpointDefinition(
        path="/v2/sephora/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "sephora_search": EndpointDefinition(
        path="/v2/sephora/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shein_product": EndpointDefinition(
        path="/v2/shein/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shein_search": EndpointDefinition(
        path="/v2/shein/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shophouzz_product": EndpointDefinition(
        path="/v2/shophouzz/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shopify_apps": EndpointDefinition(
        path="/v2/shopify/apps",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shopify_catalog": EndpointDefinition(
        path="/v2/shopify/catalog",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shopify_collections": EndpointDefinition(
        path="/v2/shopify/collections",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "shopify_product": EndpointDefinition(
        path="/v2/shopify/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "si_article": EndpointDefinition(
        path="/v2/si/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "si_search": EndpointDefinition(
        path="/v2/si/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "similarweb_domain": EndpointDefinition(
        path="/v2/similarweb/domain",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "similarweb_search": EndpointDefinition(
        path="/v2/similarweb/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "skruvat_product": EndpointDefinition(
        path="/v2/skruvat/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "skruvat_search": EndpointDefinition(
        path="/v2/skruvat/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "slate_article": EndpointDefinition(
        path="/v2/slate/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "slate_search": EndpointDefinition(
        path="/v2/slate/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "smh_article": EndpointDefinition(
        path="/v2/smh/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "smh_search": EndpointDefinition(
        path="/v2/smh/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "snapeda_product": EndpointDefinition(
        path="/v2/snapeda/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "snapeda_search": EndpointDefinition(
        path="/v2/snapeda/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "spiegel_article": EndpointDefinition(
        path="/v2/spiegel/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "spiegel_search": EndpointDefinition(
        path="/v2/spiegel/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "stadiumgoods_product": EndpointDefinition(
        path="/v2/stadiumgoods/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "starbucks_menu": EndpointDefinition(
        path="/v2/starbucks/menu",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "starbucks_product": EndpointDefinition(
        path="/v2/starbucks/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "starbucks_search": EndpointDefinition(
        path="/v2/starbucks/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "statnews_article": EndpointDefinition(
        path="/v2/statnews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "statnews_search": EndpointDefinition(
        path="/v2/statnews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "stats": EndpointDefinition(
        path="/v2/stats",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "steam_product": EndpointDefinition(
        path="/v2/steam/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "steam_search": EndpointDefinition(
        path="/v2/steam/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "stockx_product": EndpointDefinition(
        path="/v2/stockx/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "stockx_search": EndpointDefinition(
        path="/v2/stockx/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "stockx_trends": EndpointDefinition(
        path="/v2/stockx/trends",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "straitstimes_article": EndpointDefinition(
        path="/v2/straitstimes/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "straitstimes_search": EndpointDefinition(
        path="/v2/straitstimes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "stubhub_event": EndpointDefinition(
        path="/v2/stubhub/event",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "stubhub_search": EndpointDefinition(
        path="/v2/stubhub/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "subito_ad": EndpointDefinition(
        path="/v2/subito/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "subito_search": EndpointDefinition(
        path="/v2/subito/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "supplychaindive_article": EndpointDefinition(
        path="/v2/supplychaindive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "supplychaindive_search": EndpointDefinition(
        path="/v2/supplychaindive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "taaft_search": EndpointDefinition(
        path="/v2/taaft/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "taaft_tool": EndpointDefinition(
        path="/v2/taaft/tool",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "target_product": EndpointDefinition(
        path="/v2/target/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "target_search": EndpointDefinition(
        path="/v2/target/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tdlr_license": EndpointDefinition(
        path="/v2/tdlr/license",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tdlr_search": EndpointDefinition(
        path="/v2/tdlr/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "techcrunch_article": EndpointDefinition(
        path="/v2/techcrunch/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "techcrunch_search": EndpointDefinition(
        path="/v2/techcrunch/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "ted_notice": EndpointDefinition(
        path="/v2/ted/notice",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ted_search": EndpointDefinition(
        path="/v2/ted/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thalia_product": EndpointDefinition(
        path="/v2/thalia/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thalia_search": EndpointDefinition(
        path="/v2/thalia/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thansen_product": EndpointDefinition(
        path="/v2/thansen/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thansen_search": EndpointDefinition(
        path="/v2/thansen/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theconversation_article": EndpointDefinition(
        path="/v2/theconversation/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theconversation_search": EndpointDefinition(
        path="/v2/theconversation/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thediplomat_article": EndpointDefinition(
        path="/v2/thediplomat/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thediplomat_search": EndpointDefinition(
        path="/v2/thediplomat/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thefork_restaurant": EndpointDefinition(
        path="/v2/thefork/restaurant",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thefork_search": EndpointDefinition(
        path="/v2/thefork/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theguardian_article": EndpointDefinition(
        path="/v2/theguardian/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theguardian_search": EndpointDefinition(
        path="/v2/theguardian/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thehackernews_article": EndpointDefinition(
        path="/v2/thehackernews/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thehackernews_search": EndpointDefinition(
        path="/v2/thehackernews/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thehill_article": EndpointDefinition(
        path="/v2/thehill/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thehill_search": EndpointDefinition(
        path="/v2/thehill/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thehindu_article": EndpointDefinition(
        path="/v2/thehindu/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thehindu_search": EndpointDefinition(
        path="/v2/thehindu/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "theintercept_article": EndpointDefinition(
        path="/v2/theintercept/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theintercept_search": EndpointDefinition(
        path="/v2/theintercept/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "therealdeal_article": EndpointDefinition(
        path="/v2/therealdeal/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "therealdeal_search": EndpointDefinition(
        path="/v2/therealdeal/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "therecord_article": EndpointDefinition(
        path="/v2/therecord/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "therecord_search": EndpointDefinition(
        path="/v2/therecord/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "theverge_article": EndpointDefinition(
        path="/v2/theverge/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "theverge_search": EndpointDefinition(
        path="/v2/theverge/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "thomasnet_company": EndpointDefinition(
        path="/v2/thomasnet/company",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "thomasnet_search": EndpointDefinition(
        path="/v2/thomasnet/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ticketmaster_event": EndpointDefinition(
        path="/v2/ticketmaster/event",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "ticketmaster_search": EndpointDefinition(
        path="/v2/ticketmaster/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tiktok_post_info": EndpointDefinition(
        path="/v2/tiktok/post/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tiktok_user_info": EndpointDefinition(
        path="/v2/tiktok/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tiktoktopads_ad": EndpointDefinition(
        path="/v2/tiktoktopads/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tiktoktopads_search": EndpointDefinition(
        path="/v2/tiktoktopads/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "time_article": EndpointDefinition(
        path="/v2/time/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "time_search": EndpointDefinition(
        path="/v2/time/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "timesofindia_article": EndpointDefinition(
        path="/v2/timesofindia/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "timesofindia_search": EndpointDefinition(
        path="/v2/timesofindia/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "tinylaunch_product": EndpointDefinition(
        path="/v2/tinylaunch/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tinylaunch_search": EndpointDefinition(
        path="/v2/tinylaunch/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tori_ad": EndpointDefinition(
        path="/v2/tori/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tori_search": EndpointDefinition(
        path="/v2/tori/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tradeaplane_listing": EndpointDefinition(
        path="/v2/tradeaplane/listing",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tradeaplane_search": EndpointDefinition(
        path="/v2/tradeaplane/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tradera_ad": EndpointDefinition(
        path="/v2/tradera/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tradera_search": EndpointDefinition(
        path="/v2/tradera/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "trustpilot_company_info": EndpointDefinition(
        path="/v2/trustpilot/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tutti_ad": EndpointDefinition(
        path="/v2/tutti/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tutti_search": EndpointDefinition(
        path="/v2/tutti/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tweedehands_ad": EndpointDefinition(
        path="/v2/tweedehands/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "tweedehands_search": EndpointDefinition(
        path="/v2/tweedehands/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "uneed_alternatives": EndpointDefinition(
        path="/v2/uneed/alternatives",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "uneed_product": EndpointDefinition(
        path="/v2/uneed/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "uneed_search": EndpointDefinition(
        path="/v2/uneed/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "uniqlo_product": EndpointDefinition(
        path="/v2/uniqlo/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "untappd_beer": EndpointDefinition(
        path="/v2/untappd/beer",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "untappd_search": EndpointDefinition(
        path="/v2/untappd/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "upwork_freelancer": EndpointDefinition(
        path="/v2/upwork/freelancer",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "upwork_jobs": EndpointDefinition(
        path="/v2/upwork/jobs",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "upwork_services": EndpointDefinition(
        path="/v2/upwork/services",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "upwork_services_info": EndpointDefinition(
        path="/v2/upwork/services/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "usage": EndpointDefinition(
        path="/v2/usage",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "usaspending_award": EndpointDefinition(
        path="/v2/usaspending/award",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "usaspending_search": EndpointDefinition(
        path="/v2/usaspending/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "usatoday_article": EndpointDefinition(
        path="/v2/usatoday/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "usatoday_search": EndpointDefinition(
        path="/v2/usatoday/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "utilitydive_article": EndpointDefinition(
        path="/v2/utilitydive/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "utilitydive_search": EndpointDefinition(
        path="/v2/utilitydive/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "v_20minutes_article": EndpointDefinition(
        path="/v2/20minutes/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "v_20minutes_search": EndpointDefinition(
        path="/v2/20minutes/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "variety_article": EndpointDefinition(
        path="/v2/variety/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "variety_search": EndpointDefinition(
        path="/v2/variety/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "verkkokauppa_product": EndpointDefinition(
        path="/v2/verkkokauppa/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "verkkokauppa_search": EndpointDefinition(
        path="/v2/verkkokauppa/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vestiairecollective_product": EndpointDefinition(
        path="/v2/vestiairecollective/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vestiairecollective_search": EndpointDefinition(
        path="/v2/vestiairecollective/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vg247_article": EndpointDefinition(
        path="/v2/vg247/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vg247_search": EndpointDefinition(
        path="/v2/vg247/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "vikingcruises_search": EndpointDefinition(
        path="/v2/vikingcruises/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vinted_item": EndpointDefinition(
        path="/v2/vinted/item",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vinted_search": EndpointDefinition(
        path="/v2/vinted/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vinted_user_info": EndpointDefinition(
        path="/v2/vinted/user/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "virginvoyages_sailing": EndpointDefinition(
        path="/v2/virginvoyages/sailing",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "virginvoyages_search": EndpointDefinition(
        path="/v2/virginvoyages/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "vivanuncios_ad": EndpointDefinition(
        path="/v2/vivanuncios/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vivanuncios_search": EndpointDefinition(
        path="/v2/vivanuncios/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vivareal_property": EndpointDefinition(
        path="/v2/vivareal/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vivareal_search": EndpointDefinition(
        path="/v2/vivareal/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vox_article": EndpointDefinition(
        path="/v2/vox/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "vox_search": EndpointDefinition(
        path="/v2/vox/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "wallapop_ad": EndpointDefinition(
        path="/v2/wallapop/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "wallapop_search": EndpointDefinition(
        path="/v2/wallapop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "walmart_product": EndpointDefinition(
        path="/v2/walmart/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "walmart_reviews": EndpointDefinition(
        path="/v2/walmart/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "walmart_search": EndpointDefinition(
        path="/v2/walmart/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "walmart_seller": EndpointDefinition(
        path="/v2/walmart/seller",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "walmart_suggest": EndpointDefinition(
        path="/v2/walmart/suggest",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "warontherocks_article": EndpointDefinition(
        path="/v2/warontherocks/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "warontherocks_search": EndpointDefinition(
        path="/v2/warontherocks/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "washingtonpost_article": EndpointDefinition(
        path="/v2/washingtonpost/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "washingtonpost_search": EndpointDefinition(
        path="/v2/washingtonpost/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "website_antibot": EndpointDefinition(
        path="/v2/website/antibot",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "website_crawler": EndpointDefinition(
        path="/v2/website/crawler",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "website_email_phone_extractor": EndpointDefinition(
        path="/v2/website/email_phone_extractor",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "website_rendering": EndpointDefinition(
        path="/v2/website/rendering",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "website_screenshot": EndpointDefinition(
        path="/v2/website/screenshot",
        methods=(
            "GET",
            "POST",
        ),
        response="any",
        required=("url",),
    ),
    "website_technology": EndpointDefinition(
        path="/v2/website/technology",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "website_webunlocker": EndpointDefinition(
        path="/v2/website/webunlocker",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "weibo_post_info": EndpointDefinition(
        path="/v2/weibo/post/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "weibo_search": EndpointDefinition(
        path="/v2/weibo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "welcometothejungle_company": EndpointDefinition(
        path="/v2/welcometothejungle/company",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "welcometothejungle_search": EndpointDefinition(
        path="/v2/welcometothejungle/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "wellfound_company_info": EndpointDefinition(
        path="/v2/wellfound/company/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "whatnot_product": EndpointDefinition(
        path="/v2/whatnot/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "whatnot_search": EndpointDefinition(
        path="/v2/whatnot/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "willhaben_ad": EndpointDefinition(
        path="/v2/willhaben/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "willhaben_search": EndpointDefinition(
        path="/v2/willhaben/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "worten_product": EndpointDefinition(
        path="/v2/worten/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "worten_search": EndpointDefinition(
        path="/v2/worten/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "x_post_info": EndpointDefinition(
        path="/v2/x/post/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "x_profile_info": EndpointDefinition(
        path="/v2/x/profile/info",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yahoo_search": EndpointDefinition(
        path="/v2/yahoo/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yahoofinance_article": EndpointDefinition(
        path="/v2/yahoofinance/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yahoofinance_search": EndpointDefinition(
        path="/v2/yahoofinance/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "yahoosports_article": EndpointDefinition(
        path="/v2/yahoosports/article",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yahoosports_search": EndpointDefinition(
        path="/v2/yahoosports/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=(),
    ),
    "yellowpages_business": EndpointDefinition(
        path="/v2/yellowpages/business",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yellowpages_search": EndpointDefinition(
        path="/v2/yellowpages/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yelp_business": EndpointDefinition(
        path="/v2/yelp/business",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yelp_reviews": EndpointDefinition(
        path="/v2/yelp/reviews",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "yelp_search": EndpointDefinition(
        path="/v2/yelp/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zalando_product": EndpointDefinition(
        path="/v2/zalando/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zalando_search": EndpointDefinition(
        path="/v2/zalando/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zapimoveis_ad": EndpointDefinition(
        path="/v2/zapimoveis/ad",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zapimoveis_search": EndpointDefinition(
        path="/v2/zapimoveis/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zazzle_product": EndpointDefinition(
        path="/v2/zazzle/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zazzle_search": EndpointDefinition(
        path="/v2/zazzle/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zillow_property": EndpointDefinition(
        path="/v2/zillow/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zillow_search": EndpointDefinition(
        path="/v2/zillow/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zonaprop_property": EndpointDefinition(
        path="/v2/zonaprop/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zonaprop_search": EndpointDefinition(
        path="/v2/zonaprop/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zoopla_property": EndpointDefinition(
        path="/v2/zoopla/property",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zoopla_search": EndpointDefinition(
        path="/v2/zoopla/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zooplus_product": EndpointDefinition(
        path="/v2/zooplus/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zooplus_search": EndpointDefinition(
        path="/v2/zooplus/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zoro_product": EndpointDefinition(
        path="/v2/zoro/product",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
    "zoro_search": EndpointDefinition(
        path="/v2/zoro/search",
        methods=(
            "GET",
            "POST",
        ),
        response="json",
        required=("query",),
    ),
}
