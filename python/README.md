# crawlora-fanaticslive — Fanatics Live API client for Python

Python client for Crawlora's hosted Fanatics Live API. It exposes 11 API endpoints covering league and shop discovery, live and replay shows, card breaks, and spot search. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-homepage); the package does not run a browser or scrape
Fanatics Live locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Fanatics Live or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-pricing)

## Install

```sh
python -m pip install crawlora-fanaticslive
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_fanaticslive import FanaticsLiveClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FanaticsLiveClient(api_key=api_key) as client:
    result_1 = client.leagues()
    print(result_1)
    result_2 = client.browse(league='POKEMON')
    print(result_2)
```

The package also exports `Client` as an alias for `FanaticsLiveClient`. Operation
methods are available directly in snake_case and through the `fanaticslive`
group. The async package client is `AsyncFanaticsLiveClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_fanaticslive import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.leagues()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/examples/python.py) for a complete usage example.

## Supported Fanatics Live API endpoints

This package exposes every route below through direct snake_case methods and the `fanaticslive` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
