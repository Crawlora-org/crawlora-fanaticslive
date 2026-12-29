"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class FanaticsLiveClient(CrawloraClient):
    """Synchronous Fanatics Live API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-fanaticslive-python/0.1.0')
        super().__init__(*args, **kwargs)

    def break_(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-break', params, response_type=response_type, timeout=timeout, headers=headers)

    def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    def channel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-channel', params, response_type=response_type, timeout=timeout, headers=headers)

    def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-shop', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop_shows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-shop-shows', params, response_type=response_type, timeout=timeout, headers=headers)

    def shops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-shops', params, response_type=response_type, timeout=timeout, headers=headers)

    def show(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-show', params, response_type=response_type, timeout=timeout, headers=headers)

    def instant_rips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-instant-rips', params, response_type=response_type, timeout=timeout, headers=headers)

    def show_spots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-show-spots', params, response_type=response_type, timeout=timeout, headers=headers)

    def spot_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('fanaticslive-spot-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFanaticsLiveClient(AsyncCrawloraClient):
    """Asynchronous Fanatics Live API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-fanaticslive-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def break_(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-break', params, response_type=response_type, timeout=timeout, headers=headers)

    async def browse(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-browse', params, response_type=response_type, timeout=timeout, headers=headers)

    async def channel(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-channel', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-shop', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop_shows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-shop-shows', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-shops', params, response_type=response_type, timeout=timeout, headers=headers)

    async def show(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-show', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instant_rips(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-instant-rips', params, response_type=response_type, timeout=timeout, headers=headers)

    async def show_spots(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-show-spots', params, response_type=response_type, timeout=timeout, headers=headers)

    async def spot_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('fanaticslive-spot-search', params, response_type=response_type, timeout=timeout, headers=headers)
