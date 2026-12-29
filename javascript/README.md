# @crawlora-org/fanaticslive — Fanatics Live API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Fanatics Live API.
It exposes 11 API endpoints for league and shop discovery, live and replay shows, card breaks, and spot search through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-homepage). It does not run a browser or scrape Fanatics Live locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Fanatics Live or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-pricing)

## Install

```sh
npm install @crawlora-org/fanaticslive
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { FanaticsLiveClient } from "@crawlora-org/fanaticslive";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FanaticsLiveClient({ apiKey });
const result1 = await client.leagues({});
console.log(result1);
const result2 = await client.browse({ league: "POKEMON" });
console.log(result2);
```

The client also exports `Client` as an alias for `FanaticsLiveClient`. Operation
methods are available directly in camelCase and through the `fanaticslive`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Fanatics Live API endpoints

This package exposes each route below as a direct method and through the `fanaticslive` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
