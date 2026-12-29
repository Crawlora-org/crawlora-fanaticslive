"""Typed Fanatics Live client for the Crawlora hosted API."""

from .platform import FanaticsLiveClient, AsyncFanaticsLiveClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FanaticsLiveClient
AsyncClient = AsyncFanaticsLiveClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Fanatics Live'
PLATFORM = 'fanaticslive'
CONTRACT_REVISION = 'sha256:daf202f097c9e5c61479e0c36a8dc0c8f3e5115c081547887161d5b3d5207d81'

__all__ = [
    "FanaticsLiveClient", "AsyncFanaticsLiveClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
