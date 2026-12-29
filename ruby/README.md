# Crawlora Fanatics Live API client for Ruby (`crawlora-fanaticslive`)

This Ruby gem calls Crawlora's hosted Fanatics Live API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering league and shop discovery, live and replay shows, card breaks, and spot search; it does not call or scrape Fanatics Live directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-pricing)

## Install

```ruby
gem "crawlora-fanaticslive"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/fanaticslive"

client = Crawlora::Fanaticslive::Client.new
result = client.request("fanaticslive-leagues", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Fanaticslive::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Fanatics Live API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-fanaticslive) for account setup, the API operation reference, and release history.
