# Crawlora Fanatics Live Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fanaticslive | `fanaticslive.break_` | `fanaticslive-break` | `GET /fanaticslive/break/{id}` | `id` (path String required) | `ApiKeyAuth` | `FanaticsliveBreakResponse` |  |
| fanaticslive | `fanaticslive.browse` | `fanaticslive-browse` | `GET /fanaticslive/browse` | `league` (query String enum{NFL, NCAA_FB, NBA, MLB, SOCCER, NHL, POKEMON, STAR_WARS, MLS, UFC, WWE, F1, NASCAR, DISNEY, GARBAGE_PAIL_KIDS, MAGIC_THE_GATHERING, WNBA, NCAA_BK, GOLF, VEE_FRIENDS, DUDE_PERFECT, OTHER, ORIGINALS} required) | `ApiKeyAuth` | `FanaticsliveBrowseResponse` |  |
| fanaticslive | `fanaticslive.channel` | `fanaticslive-channel` | `GET /fanaticslive/channel/{id}` | `id` (path String required) | `ApiKeyAuth` | `FanaticsliveChannelResponse` |  |
| fanaticslive | `fanaticslive.leagues` | `fanaticslive-leagues` | `GET /fanaticslive/leagues` | none | `ApiKeyAuth` | `FanaticsliveLeaguesResponse` |  |
| fanaticslive | `fanaticslive.shop` | `fanaticslive-shop` | `GET /fanaticslive/shop/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `FanaticsliveShopResponse` |  |
| fanaticslive | `fanaticslive.shop_shows` | `fanaticslive-shop-shows` | `GET /fanaticslive/shop/{slug}/shows` | `slug` (path String required)<br>`status` (query String enum{live, replay} required)<br>`after` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `FanaticsliveShopShowsResponse` |  |
| fanaticslive | `fanaticslive.shops` | `fanaticslive-shops` | `GET /fanaticslive/shops` | none | `ApiKeyAuth` | `FanaticsliveShopsResponse` |  |
| fanaticslive | `fanaticslive.show` | `fanaticslive-show` | `GET /fanaticslive/show/{id}` | `id` (path String required) | `ApiKeyAuth` | `FanaticsliveShowResponse` |  |
| fanaticslive | `fanaticslive.instant_rips` | `fanaticslive-instant-rips` | `GET /fanaticslive/show/{id}/instant-rips` | `id` (path String required) | `ApiKeyAuth` | `FanaticsliveInstantRipsResponse` |  |
| fanaticslive | `fanaticslive.show_spots` | `fanaticslive-show-spots` | `GET /fanaticslive/show/{id}/spots` | `id` (path String required) | `ApiKeyAuth` | `FanaticsliveShowSpotsResponse` |  |
| fanaticslive | `fanaticslive.spot_search` | `fanaticslive-spot-search` | `GET /fanaticslive/spots/search` | `q` (query String)<br>`region` (query String enum{AT, DE, GB, US})<br>`league` (query String)<br>`shop_name` (query String)<br>`show_id` (query String)<br>`min_price` (query i64)<br>`max_price` (query i64)<br>`page` (query i64)<br>`per_page` (query i64) | `ApiKeyAuth` | `FanaticsliveSpotSearchResponse` |  |
