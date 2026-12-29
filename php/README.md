# Crawlora Fanatics Live API client for PHP (`crawlora/fanaticslive`)

This PHP package calls Crawlora's hosted Fanatics Live API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering league and shop discovery, live and replay shows, card breaks, and spot search. It does not call or scrape Fanatics Live directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-pricing)

## Install

```sh
composer require crawlora/fanaticslive
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Fanaticslive\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("fanaticslive-leagues", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Fanatics Live API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-fanaticslive). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md).
