# Fanatics Live API endpoint reference and client usage

This reference lists all 11 public Fanatics Live API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/fanaticslive`, `crawlora-fanaticslive`, and `crawlora-fanaticslive` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Fanatics Live locally; Crawlora is independent from and not endorsed by Fanatics Live or its owners.

The package tracks the public API contract revision `sha256:daf202f097c9e5c61479e0c36a8dc0c8f3e5115c081547887161d5b3d5207d81` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `fanaticslive`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `break` | `break_` | `fanaticslive.break_` | `GET /fanaticslive/break/{id}` | `id` (path, required) | Get a Fanatics Live break with every spot |
| `browse` | `browse` | `fanaticslive.browse` | `GET /fanaticslive/browse` | `league` (query, required; values: `NFL`, `NCAA_FB`, `NBA`, `MLB`, `SOCCER`, `NHL`, `POKEMON`, `STAR_WARS`, `MLS`, `UFC`, `WWE`, `F1`, `NASCAR`, `DISNEY`, `GARBAGE_PAIL_KIDS`, `MAGIC_THE_GATHERING`, `WNBA`, `NCAA_BK`, `GOLF`, `VEE_FRIENDS`, `DUDE_PERFECT`, `OTHER`, `ORIGINALS`) | Browse Fanatics Live shows by league |
| `channel` | `channel` | `fanaticslive.channel` | `GET /fanaticslive/channel/{id}` | `id` (path, required) | Get a Fanatics Live channel's detail page |
| `instantRips` | `instant_rips` | `fanaticslive.instant_rips` | `GET /fanaticslive/show/{id}/instant-rips` | `id` (path, required) | Get a Fanatics Live show's current instant-rip state |
| `leagues` | `leagues` | `fanaticslive.leagues` | `GET /fanaticslive/leagues` | — | Get Fanatics Live's league taxonomy |
| `shop` | `shop` | `fanaticslive.shop` | `GET /fanaticslive/shop/{slug}` | `slug` (path, required) | Get a Fanatics Live shop's public profile |
| `shops` | `shops` | `fanaticslive.shops` | `GET /fanaticslive/shops` | — | Get Fanatics Live's shop directory |
| `shopShows` | `shop_shows` | `fanaticslive.shop_shows` | `GET /fanaticslive/shop/{slug}/shows` | `slug` (path, required), `status` (query, required; values: `live`, `replay`), `after` (query, optional), `limit` (query, optional) | Get a Fanatics Live shop's own live or replay show list |
| `show` | `show` | `fanaticslive.show` | `GET /fanaticslive/show/{id}` | `id` (path, required) | Get a Fanatics Live show's detail page |
| `showSpots` | `show_spots` | `fanaticslive.show_spots` | `GET /fanaticslive/show/{id}/spots` | `id` (path, required) | Get every break and spot of a Fanatics Live show |
| `spotSearch` | `spot_search` | `fanaticslive.spot_search` | `GET /fanaticslive/spots/search` | `q` (query, optional), `region` (query, optional; values: `AT`, `DE`, `GB`, `US`), `league` (query, optional), `shop_name` (query, optional), `show_id` (query, optional), `min_price` (query, optional), `max_price` (query, optional), `page` (query, optional), `per_page` (query, optional) | Search spots on sale in Fanatics Live breaks |

## Client forms

- JavaScript: import `FanaticsLiveClient` (also exported as `Client`) from `@crawlora-org/fanaticslive`; use `new FanaticsLiveClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `FanaticsLiveClient` (also exported as `Client`) from `crawlora_fanaticslive`; use `with FanaticsLiveClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFanaticsLiveClient`, used with `async with` and `await`.
- Rust: add `crawlora-fanaticslive` with Cargo; import `Client` and the generated operation parameter struct, then call `client.fanaticslive.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
