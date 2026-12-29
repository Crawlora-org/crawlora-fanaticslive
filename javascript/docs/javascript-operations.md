# Crawlora Fanatics Live JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fanaticslive | `fanaticslive.break` | `fanaticslive-break` | `GET /fanaticslive/break/{id}` | `id` (path string required) | `ApiKeyAuth` | `FanaticsliveBreakResponse` |  |
| fanaticslive | `fanaticslive.browse` | `fanaticslive-browse` | `GET /fanaticslive/browse` | `league` (query "NFL" \| "NCAA_FB" \| "NBA" \| "MLB" \| "SOCCER" \| "NHL" \| "POKEMON" \| "STAR_WARS" \| "MLS" \| "UFC" \| "WWE" \| "F1" \| "NASCAR" \| "DISNEY" \| "GARBAGE_PAIL_KIDS" \| "MAGIC_THE_GATHERING" \| "WNBA" \| "NCAA_BK" \| "GOLF" \| "VEE_FRIENDS" \| "DUDE_PERFECT" \| "OTHER" \| "ORIGINALS" required) | `ApiKeyAuth` | `FanaticsliveBrowseResponse` |  |
| fanaticslive | `fanaticslive.channel` | `fanaticslive-channel` | `GET /fanaticslive/channel/{id}` | `id` (path string required) | `ApiKeyAuth` | `FanaticsliveChannelResponse` |  |
| fanaticslive | `fanaticslive.leagues` | `fanaticslive-leagues` | `GET /fanaticslive/leagues` | none | `ApiKeyAuth` | `FanaticsliveLeaguesResponse` |  |
| fanaticslive | `fanaticslive.shop` | `fanaticslive-shop` | `GET /fanaticslive/shop/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `FanaticsliveShopResponse` |  |
| fanaticslive | `fanaticslive.shopShows` | `fanaticslive-shop-shows` | `GET /fanaticslive/shop/{slug}/shows` | `slug` (path string required)<br>`status` (query "live" \| "replay" required)<br>`after` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `FanaticsliveShopShowsResponse` |  |
| fanaticslive | `fanaticslive.shops` | `fanaticslive-shops` | `GET /fanaticslive/shops` | none | `ApiKeyAuth` | `FanaticsliveShopsResponse` |  |
| fanaticslive | `fanaticslive.show` | `fanaticslive-show` | `GET /fanaticslive/show/{id}` | `id` (path string required) | `ApiKeyAuth` | `FanaticsliveShowResponse` |  |
| fanaticslive | `fanaticslive.instantRips` | `fanaticslive-instant-rips` | `GET /fanaticslive/show/{id}/instant-rips` | `id` (path string required) | `ApiKeyAuth` | `FanaticsliveInstantRipsResponse` |  |
| fanaticslive | `fanaticslive.showSpots` | `fanaticslive-show-spots` | `GET /fanaticslive/show/{id}/spots` | `id` (path string required) | `ApiKeyAuth` | `FanaticsliveShowSpotsResponse` |  |
| fanaticslive | `fanaticslive.spotSearch` | `fanaticslive-spot-search` | `GET /fanaticslive/spots/search` | `q` (query string)<br>`region` (query "AT" \| "DE" \| "GB" \| "US")<br>`league` (query string)<br>`shop_name` (query string)<br>`show_id` (query string)<br>`min_price` (query number)<br>`max_price` (query number)<br>`page` (query number)<br>`per_page` (query number) | `ApiKeyAuth` | `FanaticsliveSpotSearchResponse` |  |
