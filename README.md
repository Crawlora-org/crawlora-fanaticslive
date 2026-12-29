# Fanatics Live clients for Crawlora

Official Crawlora client packages for the hosted Fanatics Live API. Access 11 API endpoints covering league and shop discovery, live and replay shows, card breaks, and spot search from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Fanatics Live locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Fanatics Live or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/fanaticslive`](javascript/README.md)
- Python: [`crawlora-fanaticslive`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-fanaticslive`](go.mod)
- Ruby: [`crawlora-fanaticslive`](ruby/README.md)
- Java: [`net.crawlora:crawlora-fanaticslive:0.1.0`](java/README.md)
- PHP: [`crawlora/fanaticslive`](php/README.md)
- Rust: [`crawlora-fanaticslive`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public Fanatics Live API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fanaticslive/break/{id}` | `fanaticslive-break` | Get a Fanatics Live break with every spot |
| `GET` | `/fanaticslive/browse` | `fanaticslive-browse` | Browse Fanatics Live shows by league |
| `GET` | `/fanaticslive/channel/{id}` | `fanaticslive-channel` | Get a Fanatics Live channel's detail page |
| `GET` | `/fanaticslive/leagues` | `fanaticslive-leagues` | Get Fanatics Live's league taxonomy |
| `GET` | `/fanaticslive/shop/{slug}` | `fanaticslive-shop` | Get a Fanatics Live shop's public profile |
| `GET` | `/fanaticslive/shop/{slug}/shows` | `fanaticslive-shop-shows` | Get a Fanatics Live shop's own live or replay show list |
| `GET` | `/fanaticslive/shops` | `fanaticslive-shops` | Get Fanatics Live's shop directory |
| `GET` | `/fanaticslive/show/{id}` | `fanaticslive-show` | Get a Fanatics Live show's detail page |
| `GET` | `/fanaticslive/show/{id}/instant-rips` | `fanaticslive-instant-rips` | Get a Fanatics Live show's current instant-rip state |
| `GET` | `/fanaticslive/show/{id}/spots` | `fanaticslive-show-spots` | Get every break and spot of a Fanatics Live show |
| `GET` | `/fanaticslive/spots/search` | `fanaticslive-spot-search` | Search spots on sale in Fanatics Live breaks |

## License

MIT. See [LICENSE](LICENSE).
