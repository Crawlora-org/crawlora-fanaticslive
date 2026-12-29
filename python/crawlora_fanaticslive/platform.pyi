from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelFanaticsliveSpotSearchResponseDoc = TypedDict('ModelFanaticsliveSpotSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveSpotSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveSpotSearchResponse = TypedDict('ModelFanaticsliveSpotSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
    'query': NotRequired[str],
    'spots': NotRequired[list[ModelFanaticsliveSpotSearchResult]],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelFanaticsliveSpotSearchResult = TypedDict('ModelFanaticsliveSpotSearchResult', {
    'break_id': NotRequired[str],
    'break_title': NotRequired[str],
    'break_to_vault_eligible': NotRequired[bool],
    'categories': NotRequired[list[ModelFanaticsliveSpotSearchCategory]],
    'channel_id': NotRequired[str],
    'channel_name': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'leagues': NotRequired[list[str]],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[int],
    'products': NotRequired[list[ModelFanaticsliveSpotSearchProduct]],
    'regions': NotRequired[dict[str, int]],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'shop_slug': NotRequired[str],
    'show_country': NotRequired[str],
    'show_id': NotRequired[str],
    'show_name': NotRequired[str],
    'show_starts_at': NotRequired[str],
    'show_status': NotRequired[str],
    'updated_at': NotRequired[int],
}, total=False)

ModelFanaticsliveSpotSearchProduct = TypedDict('ModelFanaticsliveSpotSearchProduct', {
    'id': NotRequired[str],
    'is_digital': NotRequired[bool],
    'name': NotRequired[str],
    'quantity': NotRequired[int],
}, total=False)

ModelFanaticsliveSpotSearchCategory = TypedDict('ModelFanaticsliveSpotSearchCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelFanaticsliveShowSpotsResponseDoc = TypedDict('ModelFanaticsliveShowSpotsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveShowSpotsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveShowSpotsResponse = TypedDict('ModelFanaticsliveShowSpotsResponse', {
    'breaks': NotRequired[list[ModelFanaticsliveBreakDetail]],
    'channel': NotRequired[ModelFanaticsliveLiveShowChannel],
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'starts_at': NotRequired[str],
    'status': NotRequired[Literal['ACTIVE', 'PREPARING', 'COMPLETE']],
}, total=False)

ModelFanaticsliveLiveShowChannel = TypedDict('ModelFanaticsliveLiveShowChannel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'shop': NotRequired[ModelFanaticsliveLiveShowShop],
}, total=False)

ModelFanaticsliveLiveShowShop = TypedDict('ModelFanaticsliveLiveShowShop', {
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelFanaticsliveBreakDetail = TypedDict('ModelFanaticsliveBreakDetail', {
    'break_items_counts': NotRequired[ModelFanaticsliveBreakSpotsCounts],
    'break_mechanic_type': NotRequired[str],
    'break_spots_counts': NotRequired[ModelFanaticsliveBreakSpotsCounts],
    'break_to_vault_eligible': NotRequired[bool],
    'description': NotRequired[str],
    'extended_bidding_enabled': NotRequired[bool],
    'id': NotRequired[str],
    'inserted_at': NotRequired[str],
    'lowest_spot_price': NotRequired[ModelFanaticsliveMoney],
    'minimum_bid': NotRequired[ModelFanaticsliveMoney],
    'parent_break_id': NotRequired[str],
    'pricing_type': NotRequired[Literal['SET_PRICE', 'AUCTION']],
    'products': NotRequired[list[ModelFanaticsliveBreakProduct]],
    'selection_type': NotRequired[Literal['PICK_YOUR_SLOT', 'RANDOM']],
    'show': NotRequired[ModelFanaticsliveBreakShow],
    'spots': NotRequired[list[ModelFanaticsliveBreakSpot]],
    'status': NotRequired[Literal['READY', 'RIPPING', 'COMPLETE']],
    'template': NotRequired[ModelFanaticsliveBreakTemplate],
    'title': NotRequired[str],
    'tradebacks_enabled': NotRequired[bool],
    'type': NotRequired[Literal['PERSONAL', 'GROUP']],
}, total=False)

ModelFanaticsliveBreakTemplate = TypedDict('ModelFanaticsliveBreakTemplate', {
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelFanaticsliveBreakSpot = TypedDict('ModelFanaticsliveBreakSpot', {
    'buyer': NotRequired[ModelFanaticsliveSpotBuyer],
    'digital_rip_status': NotRequired[str],
    'id': NotRequired[str],
    'label': NotRequired[str],
    'label_abbreviation': NotRequired[str],
    'logo_url': NotRequired[str],
    'previous_price': NotRequired[ModelFanaticsliveMoney],
    'price': NotRequired[ModelFanaticsliveMoney],
    'price_discount_percentage': NotRequired[float],
    'purchasable': NotRequired[bool],
    'raw_price': NotRequired[ModelFanaticsliveMoney],
    'spot_number': NotRequired[int],
}, total=False)

ModelFanaticsliveMoney = TypedDict('ModelFanaticsliveMoney', {
    'amount': NotRequired[float],
    'amount_display': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

ModelFanaticsliveSpotBuyer = TypedDict('ModelFanaticsliveSpotBuyer', {
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelFanaticsliveBreakShow = TypedDict('ModelFanaticsliveBreakShow', {
    'channel': NotRequired[ModelFanaticsliveLiveShowChannel],
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'starts_at': NotRequired[str],
    'status': NotRequired[Literal['ACTIVE', 'PREPARING', 'COMPLETE']],
}, total=False)

ModelFanaticsliveBreakProduct = TypedDict('ModelFanaticsliveBreakProduct', {
    'cards_per_pack': NotRequired[int],
    'category': NotRequired[str],
    'id': NotRequired[str],
    'is_digital': NotRequired[bool],
    'name': NotRequired[str],
    'packs_per_box': NotRequired[int],
    'product_type': NotRequired[str],
    'quantity': NotRequired[int],
}, total=False)

ModelFanaticsliveBreakSpotsCounts = TypedDict('ModelFanaticsliveBreakSpotsCounts', {
    'available': NotRequired[int],
    'claimed': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelFanaticsliveInstantRipsResponseDoc = TypedDict('ModelFanaticsliveInstantRipsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveInstantRipsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveInstantRipsResponse = TypedDict('ModelFanaticsliveInstantRipsResponse', {
    'channel_name': NotRequired[str],
    'current_break': NotRequired[ModelFanaticsliveInstantRipsBreak],
    'shop_name': NotRequired[str],
    'show_id': NotRequired[str],
}, total=False)

ModelFanaticsliveInstantRipsBreak = TypedDict('ModelFanaticsliveInstantRipsBreak', {
    'current_instant_rip_break_spot': NotRequired[ModelFanaticsliveCurrentInstantRipBreakSpot],
    'id': NotRequired[str],
    'products': NotRequired[list[ModelFanaticsliveInstantRipBreakProduct]],
    'spots': NotRequired[list[ModelFanaticsliveInstantRipBreakSpot]],
    'status': NotRequired[Literal['READY', 'RIPPING', 'COMPLETE']],
}, total=False)

ModelFanaticsliveInstantRipBreakSpot = TypedDict('ModelFanaticsliveInstantRipBreakSpot', {
    'digital_rip_status': NotRequired[str],
    'id': NotRequired[str],
}, total=False)

ModelFanaticsliveInstantRipBreakProduct = TypedDict('ModelFanaticsliveInstantRipBreakProduct', {
    'is_digital': NotRequired[bool],
    'product_id': NotRequired[str],
}, total=False)

ModelFanaticsliveCurrentInstantRipBreakSpot = TypedDict('ModelFanaticsliveCurrentInstantRipBreakSpot', {
    'digital_rip_status': NotRequired[str],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelFanaticsliveInstantRipItem]],
    'user': NotRequired[ModelFanaticsliveInstantRipUser],
}, total=False)

ModelFanaticsliveInstantRipUser = TypedDict('ModelFanaticsliveInstantRipUser', {
    'avatar_url': NotRequired[str],
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelFanaticsliveInstantRipItem = TypedDict('ModelFanaticsliveInstantRipItem', {
    'grading_service': NotRequired[str],
    'id': NotRequired[str],
    'image_urls': NotRequired[list[str]],
    'item_type': NotRequired[str],
    'reveal_state': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelFanaticsliveShowResponseDoc = TypedDict('ModelFanaticsliveShowResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveShowResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveShowResponse = TypedDict('ModelFanaticsliveShowResponse', {
    'breaks': NotRequired[list[ModelFanaticsliveBreakSummary]],
    'channel': NotRequired[ModelFanaticsliveShowChannel],
    'country': NotRequired[str],
    'cover_image_url': NotRequired[str],
    'current_auction': NotRequired[ModelFanaticsliveCurrentAuction],
    'current_break': NotRequired[ModelFanaticsliveCurrentBreak],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'leagues': NotRequired[list[str]],
    'name': NotRequired[str],
    'starts_at': NotRequired[str],
    'status': NotRequired[Literal['ACTIVE', 'PREPARING', 'COMPLETE']],
    'viewers': NotRequired[int],
}, total=False)

ModelFanaticsliveCurrentBreak = TypedDict('ModelFanaticsliveCurrentBreak', {
    'break_spots_counts': NotRequired[ModelFanaticsliveBreakSpotsCounts],
    'id': NotRequired[str],
    'minimum_bid': NotRequired[ModelFanaticsliveMoney],
    'pricing_type': NotRequired[Literal['SET_PRICE', 'AUCTION']],
    'status': NotRequired[Literal['READY', 'RIPPING', 'COMPLETE']],
    'title': NotRequired[str],
    'type': NotRequired[Literal['PERSONAL', 'GROUP']],
}, total=False)

ModelFanaticsliveCurrentAuction = TypedDict('ModelFanaticsliveCurrentAuction', {
    'break_mechanic_expiration': NotRequired[str],
    'break_mechanic_revealed_spots': NotRequired[list[ModelFanaticsliveAuctionSpot]],
    'break_mechanic_threshold': NotRequired[ModelFanaticsliveMoney],
    'break_mechanic_type': NotRequired[str],
    'disallow_outbidding_self': NotRequired[bool],
    'ends_at': NotRequired[str],
    'failure_reason': NotRequired[str],
    'high_bid': NotRequired[ModelFanaticsliveMoney],
    'high_bid_local': NotRequired[ModelFanaticsliveMoney],
    'high_bidder': NotRequired[ModelFanaticsliveSpotBuyer],
    'id': NotRequired[str],
    'initial_duration_seconds': NotRequired[int],
    'minimum_bid': NotRequired[ModelFanaticsliveMoney],
    'next_bid': NotRequired[ModelFanaticsliveMoney],
    'next_bid_local': NotRequired[ModelFanaticsliveMoney],
    'publish_id': NotRequired[str],
    'spot': NotRequired[ModelFanaticsliveAuctionSpot],
    'status': NotRequired[Literal['ACTIVE', 'SELECTION_PENDING', 'COMPLETE', 'FAILED']],
    'trusted_users_only': NotRequired[bool],
}, total=False)

ModelFanaticsliveAuctionSpot = TypedDict('ModelFanaticsliveAuctionSpot', {
    'id': NotRequired[str],
    'label': NotRequired[str],
    'spot_number': NotRequired[int],
}, total=False)

ModelFanaticsliveShowChannel = TypedDict('ModelFanaticsliveShowChannel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'shop': NotRequired[ModelFanaticsliveShowChannelShop],
}, total=False)

ModelFanaticsliveShowChannelShop = TypedDict('ModelFanaticsliveShowChannelShop', {
    'description': NotRequired[str],
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelFanaticsliveBreakSummary = TypedDict('ModelFanaticsliveBreakSummary', {
    'id': NotRequired[str],
    'minimum_bid': NotRequired[ModelFanaticsliveMoney],
    'pricing_type': NotRequired[Literal['SET_PRICE', 'AUCTION']],
    'status': NotRequired[Literal['READY', 'RIPPING', 'COMPLETE']],
    'title': NotRequired[str],
    'type': NotRequired[Literal['PERSONAL', 'GROUP']],
}, total=False)

ModelFanaticsliveShopsResponseDoc = TypedDict('ModelFanaticsliveShopsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveShopsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveShopsResponse = TypedDict('ModelFanaticsliveShopsResponse', {
    'shops': NotRequired[list[ModelFanaticsliveShopSummary]],
}, total=False)

ModelFanaticsliveShopSummary = TypedDict('ModelFanaticsliveShopSummary', {
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelFanaticsliveShopShowsResponseDoc = TypedDict('ModelFanaticsliveShopShowsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveShopShowsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveShopShowsResponse = TypedDict('ModelFanaticsliveShopShowsResponse', {
    'has_more': NotRequired[bool],
    'next_cursor': NotRequired[str],
    'shows': NotRequired[list[ModelFanaticsliveLiveShow]],
    'slug': NotRequired[str],
    'status': NotRequired[Literal['live', 'replay']],
}, total=False)

ModelFanaticsliveLiveShow = TypedDict('ModelFanaticsliveLiveShow', {
    'channel': NotRequired[ModelFanaticsliveLiveShowChannel],
    'cover_image_url': NotRequired[str],
    'description': NotRequired[str],
    'id': NotRequired[str],
    'leagues': NotRequired[list[str]],
    'name': NotRequired[str],
    'starts_at': NotRequired[str],
    'status': NotRequired[Literal['ACTIVE', 'PREPARING', 'COMPLETE']],
    'viewers': NotRequired[int],
}, total=False)

ModelFanaticsliveShopResponseDoc = TypedDict('ModelFanaticsliveShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveShopResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveShopResponse = TypedDict('ModelFanaticsliveShopResponse', {
    'channels': NotRequired[list[ModelFanaticsliveShopChannel]],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'links': NotRequired[ModelFanaticsliveShopLinks],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'staffers': NotRequired[list[ModelFanaticsliveShopStaffer]],
}, total=False)

ModelFanaticsliveShopStaffer = TypedDict('ModelFanaticsliveShopStaffer', {
    'id': NotRequired[str],
    'username': NotRequired[str],
}, total=False)

ModelFanaticsliveShopLinks = TypedDict('ModelFanaticsliveShopLinks', {
    'instagram': NotRequired[str],
    'tiktok': NotRequired[str],
    'web': NotRequired[str],
    'x': NotRequired[str],
    'youtube': NotRequired[str],
}, total=False)

ModelFanaticsliveShopChannel = TypedDict('ModelFanaticsliveShopChannel', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelFanaticsliveLeaguesResponseDoc = TypedDict('ModelFanaticsliveLeaguesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveLeaguesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveLeaguesResponse = TypedDict('ModelFanaticsliveLeaguesResponse', {
    'leagues': NotRequired[list[ModelFanaticsliveLeague]],
}, total=False)

ModelFanaticsliveLeague = TypedDict('ModelFanaticsliveLeague', {
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelFanaticsliveChannelResponseDoc = TypedDict('ModelFanaticsliveChannelResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveChannelResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveChannelResponse = TypedDict('ModelFanaticsliveChannelResponse', {
    'id': NotRequired[str],
    'live_shows': NotRequired[list[ModelFanaticsliveLiveShow]],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'replay_shows': NotRequired[list[ModelFanaticsliveLiveShow]],
    'shop': NotRequired[ModelFanaticsliveChannelShopSummary],
}, total=False)

ModelFanaticsliveChannelShopSummary = TypedDict('ModelFanaticsliveChannelShopSummary', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelFanaticsliveBrowseResponseDoc = TypedDict('ModelFanaticsliveBrowseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveBrowseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFanaticsliveBrowseResponse = TypedDict('ModelFanaticsliveBrowseResponse', {
    'league': NotRequired[str],
    'shows': NotRequired[list[ModelFanaticsliveLiveShow]],
}, total=False)

ModelFanaticsliveBreakResponseDoc = TypedDict('ModelFanaticsliveBreakResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFanaticsliveBreakDetail],
    'msg': NotRequired[str],
}, total=False)

FanaticsliveBreakResponse = ModelFanaticsliveBreakResponseDoc
FanaticsliveBreakParams = TypedDict('FanaticsliveBreakParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

FanaticsliveBrowseResponse = ModelFanaticsliveBrowseResponseDoc
FanaticsliveBrowseParams = TypedDict('FanaticsliveBrowseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['NFL', 'NCAA_FB', 'NBA', 'MLB', 'SOCCER', 'NHL', 'POKEMON', 'STAR_WARS', 'MLS', 'UFC', 'WWE', 'F1', 'NASCAR', 'DISNEY', 'GARBAGE_PAIL_KIDS', 'MAGIC_THE_GATHERING', 'WNBA', 'NCAA_BK', 'GOLF', 'VEE_FRIENDS', 'DUDE_PERFECT', 'OTHER', 'ORIGINALS']],
}, total=False)

FanaticsliveChannelResponse = ModelFanaticsliveChannelResponseDoc
FanaticsliveChannelParams = TypedDict('FanaticsliveChannelParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

FanaticsliveLeaguesResponse = ModelFanaticsliveLeaguesResponseDoc
FanaticsliveLeaguesParams = TypedDict('FanaticsliveLeaguesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticsliveShopResponse = ModelFanaticsliveShopResponseDoc
FanaticsliveShopParams = TypedDict('FanaticsliveShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

FanaticsliveShopShowsResponse = ModelFanaticsliveShopShowsResponseDoc
FanaticsliveShopShowsParams = TypedDict('FanaticsliveShopShowsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'status': Required[Literal['live', 'replay']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

FanaticsliveShopsResponse = ModelFanaticsliveShopsResponseDoc
FanaticsliveShopsParams = TypedDict('FanaticsliveShopsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

FanaticsliveShowResponse = ModelFanaticsliveShowResponseDoc
FanaticsliveShowParams = TypedDict('FanaticsliveShowParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

FanaticsliveInstantRipsResponse = ModelFanaticsliveInstantRipsResponseDoc
FanaticsliveInstantRipsParams = TypedDict('FanaticsliveInstantRipsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

FanaticsliveShowSpotsResponse = ModelFanaticsliveShowSpotsResponseDoc
FanaticsliveShowSpotsParams = TypedDict('FanaticsliveShowSpotsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

FanaticsliveSpotSearchResponse = ModelFanaticsliveSpotSearchResponseDoc
FanaticsliveSpotSearchParams = TypedDict('FanaticsliveSpotSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'region': NotRequired[Literal['AT', 'DE', 'GB', 'US']],
    'league': NotRequired[str],
    'shop_name': NotRequired[str],
    'show_id': NotRequired[str],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

class FanaticsliveGroup:
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakStreamParams]) -> BinaryIO: ...
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakTextResponseParams]) -> str: ...
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakDefaultParams]) -> FanaticsliveBreakResponse: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseDefaultParams]) -> FanaticsliveBrowseResponse: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelStreamParams]) -> BinaryIO: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelTextResponseParams]) -> str: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelDefaultParams]) -> FanaticsliveChannelResponse: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesDefaultParams]) -> FanaticsliveLeaguesResponse: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopDefaultParams]) -> FanaticsliveShopResponse: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsTextResponseParams]) -> str: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsDefaultParams]) -> FanaticsliveShopShowsResponse: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsStreamParams]) -> BinaryIO: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsTextResponseParams]) -> str: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsDefaultParams]) -> FanaticsliveShopsResponse: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowStreamParams]) -> BinaryIO: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowTextResponseParams]) -> str: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowDefaultParams]) -> FanaticsliveShowResponse: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsTextResponseParams]) -> str: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsDefaultParams]) -> FanaticsliveInstantRipsResponse: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsStreamParams]) -> BinaryIO: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsTextResponseParams]) -> str: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsDefaultParams]) -> FanaticsliveShowSpotsResponse: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchStreamParams]) -> BinaryIO: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchTextResponseParams]) -> str: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchDefaultParams]) -> FanaticsliveSpotSearchResponse: ...

OperationId = Literal[
    'fanaticslive-break',
    'fanaticslive-browse',
    'fanaticslive-channel',
    'fanaticslive-leagues',
    'fanaticslive-shop',
    'fanaticslive-shop-shows',
    'fanaticslive-shops',
    'fanaticslive-show',
    'fanaticslive-instant-rips',
    'fanaticslive-show-spots',
    'fanaticslive-spot-search',
]

class CrawloraClient:
    fanaticslive: FanaticsliveGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-break'],
        params: FanaticsliveBreakParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveBreakResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-browse'],
        params: FanaticsliveBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveBrowseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-channel'],
        params: FanaticsliveChannelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveChannelResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-leagues'],
        params: FanaticsliveLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveLeaguesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-shop'],
        params: FanaticsliveShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-shop-shows'],
        params: FanaticsliveShopShowsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopShowsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-shops'],
        params: FanaticsliveShopsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-show'],
        params: FanaticsliveShowParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShowResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-instant-rips'],
        params: FanaticsliveInstantRipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveInstantRipsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-show-spots'],
        params: FanaticsliveShowSpotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShowSpotsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fanaticslive-spot-search'],
        params: FanaticsliveSpotSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveSpotSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-break'],
        params: FanaticsliveBreakParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveBreakResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-browse'],
        params: FanaticsliveBrowseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveBrowseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-channel'],
        params: FanaticsliveChannelParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveChannelResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-leagues'],
        params: FanaticsliveLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveLeaguesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-shop'],
        params: FanaticsliveShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-shop-shows'],
        params: FanaticsliveShopShowsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopShowsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-shops'],
        params: FanaticsliveShopsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShopsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-show'],
        params: FanaticsliveShowParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShowResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-instant-rips'],
        params: FanaticsliveInstantRipsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveInstantRipsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-show-spots'],
        params: FanaticsliveShowSpotsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveShowSpotsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fanaticslive-spot-search'],
        params: FanaticsliveSpotSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FanaticsliveSpotSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class FanaticsLiveClient(CrawloraClient):
    def __enter__(self) -> FanaticsLiveClient: ...
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakStreamParams]) -> BinaryIO: ...
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakTextResponseParams]) -> str: ...
    @overload
    def break_(self, **params: Unpack[FanaticsliveBreakDefaultParams]) -> FanaticsliveBreakResponse: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseStreamParams]) -> BinaryIO: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseTextResponseParams]) -> str: ...
    @overload
    def browse(self, **params: Unpack[FanaticsliveBrowseDefaultParams]) -> FanaticsliveBrowseResponse: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelStreamParams]) -> BinaryIO: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelTextResponseParams]) -> str: ...
    @overload
    def channel(self, **params: Unpack[FanaticsliveChannelDefaultParams]) -> FanaticsliveChannelResponse: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[FanaticsliveLeaguesDefaultParams]) -> FanaticsliveLeaguesResponse: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[FanaticsliveShopDefaultParams]) -> FanaticsliveShopResponse: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsTextResponseParams]) -> str: ...
    @overload
    def shop_shows(self, **params: Unpack[FanaticsliveShopShowsDefaultParams]) -> FanaticsliveShopShowsResponse: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsStreamParams]) -> BinaryIO: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsTextResponseParams]) -> str: ...
    @overload
    def shops(self, **params: Unpack[FanaticsliveShopsDefaultParams]) -> FanaticsliveShopsResponse: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowStreamParams]) -> BinaryIO: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowTextResponseParams]) -> str: ...
    @overload
    def show(self, **params: Unpack[FanaticsliveShowDefaultParams]) -> FanaticsliveShowResponse: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsStreamParams]) -> BinaryIO: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsTextResponseParams]) -> str: ...
    @overload
    def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsDefaultParams]) -> FanaticsliveInstantRipsResponse: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsStreamParams]) -> BinaryIO: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsTextResponseParams]) -> str: ...
    @overload
    def show_spots(self, **params: Unpack[FanaticsliveShowSpotsDefaultParams]) -> FanaticsliveShowSpotsResponse: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchStreamParams]) -> BinaryIO: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchTextResponseParams]) -> str: ...
    @overload
    def spot_search(self, **params: Unpack[FanaticsliveSpotSearchDefaultParams]) -> FanaticsliveSpotSearchResponse: ...

class AsyncFanaticsLiveClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFanaticsLiveClient: ...
    fanaticslive: _AsyncFanaticsliveGroup
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakStreamParams]) -> BinaryIO: ...
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakTextResponseParams]) -> str: ...
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakDefaultParams]) -> FanaticsliveBreakResponse: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseDefaultParams]) -> FanaticsliveBrowseResponse: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelStreamParams]) -> BinaryIO: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelTextResponseParams]) -> str: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelDefaultParams]) -> FanaticsliveChannelResponse: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesDefaultParams]) -> FanaticsliveLeaguesResponse: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopDefaultParams]) -> FanaticsliveShopResponse: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsTextResponseParams]) -> str: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsDefaultParams]) -> FanaticsliveShopShowsResponse: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsStreamParams]) -> BinaryIO: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsTextResponseParams]) -> str: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsDefaultParams]) -> FanaticsliveShopsResponse: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowStreamParams]) -> BinaryIO: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowTextResponseParams]) -> str: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowDefaultParams]) -> FanaticsliveShowResponse: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsTextResponseParams]) -> str: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsDefaultParams]) -> FanaticsliveInstantRipsResponse: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsStreamParams]) -> BinaryIO: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsTextResponseParams]) -> str: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsDefaultParams]) -> FanaticsliveShowSpotsResponse: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchTextResponseParams]) -> str: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchDefaultParams]) -> FanaticsliveSpotSearchResponse: ...

class _AsyncFanaticsliveGroup:
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakStreamParams]) -> BinaryIO: ...
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakTextResponseParams]) -> str: ...
    @overload
    async def break_(self, **params: Unpack[FanaticsliveBreakDefaultParams]) -> FanaticsliveBreakResponse: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseStreamParams]) -> BinaryIO: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseTextResponseParams]) -> str: ...
    @overload
    async def browse(self, **params: Unpack[FanaticsliveBrowseDefaultParams]) -> FanaticsliveBrowseResponse: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelStreamParams]) -> BinaryIO: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelTextResponseParams]) -> str: ...
    @overload
    async def channel(self, **params: Unpack[FanaticsliveChannelDefaultParams]) -> FanaticsliveChannelResponse: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[FanaticsliveLeaguesDefaultParams]) -> FanaticsliveLeaguesResponse: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[FanaticsliveShopDefaultParams]) -> FanaticsliveShopResponse: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsTextResponseParams]) -> str: ...
    @overload
    async def shop_shows(self, **params: Unpack[FanaticsliveShopShowsDefaultParams]) -> FanaticsliveShopShowsResponse: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsStreamParams]) -> BinaryIO: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsTextResponseParams]) -> str: ...
    @overload
    async def shops(self, **params: Unpack[FanaticsliveShopsDefaultParams]) -> FanaticsliveShopsResponse: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowStreamParams]) -> BinaryIO: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowTextResponseParams]) -> str: ...
    @overload
    async def show(self, **params: Unpack[FanaticsliveShowDefaultParams]) -> FanaticsliveShowResponse: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsStreamParams]) -> BinaryIO: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsTextResponseParams]) -> str: ...
    @overload
    async def instant_rips(self, **params: Unpack[FanaticsliveInstantRipsDefaultParams]) -> FanaticsliveInstantRipsResponse: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsStreamParams]) -> BinaryIO: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsTextResponseParams]) -> str: ...
    @overload
    async def show_spots(self, **params: Unpack[FanaticsliveShowSpotsDefaultParams]) -> FanaticsliveShowSpotsResponse: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchTextResponseParams]) -> str: ...
    @overload
    async def spot_search(self, **params: Unpack[FanaticsliveSpotSearchDefaultParams]) -> FanaticsliveSpotSearchResponse: ...

FanaticsliveBreakDefaultParams = TypedDict('FanaticsliveBreakDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

FanaticsliveBreakTextResponseParams = TypedDict('FanaticsliveBreakTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

FanaticsliveBreakStreamParams = TypedDict('FanaticsliveBreakStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

FanaticsliveBrowseDefaultParams = TypedDict('FanaticsliveBrowseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['NFL', 'NCAA_FB', 'NBA', 'MLB', 'SOCCER', 'NHL', 'POKEMON', 'STAR_WARS', 'MLS', 'UFC', 'WWE', 'F1', 'NASCAR', 'DISNEY', 'GARBAGE_PAIL_KIDS', 'MAGIC_THE_GATHERING', 'WNBA', 'NCAA_BK', 'GOLF', 'VEE_FRIENDS', 'DUDE_PERFECT', 'OTHER', 'ORIGINALS']],
}, total=False)

FanaticsliveBrowseTextResponseParams = TypedDict('FanaticsliveBrowseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['NFL', 'NCAA_FB', 'NBA', 'MLB', 'SOCCER', 'NHL', 'POKEMON', 'STAR_WARS', 'MLS', 'UFC', 'WWE', 'F1', 'NASCAR', 'DISNEY', 'GARBAGE_PAIL_KIDS', 'MAGIC_THE_GATHERING', 'WNBA', 'NCAA_BK', 'GOLF', 'VEE_FRIENDS', 'DUDE_PERFECT', 'OTHER', 'ORIGINALS']],
}, total=False)

FanaticsliveBrowseStreamParams = TypedDict('FanaticsliveBrowseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['NFL', 'NCAA_FB', 'NBA', 'MLB', 'SOCCER', 'NHL', 'POKEMON', 'STAR_WARS', 'MLS', 'UFC', 'WWE', 'F1', 'NASCAR', 'DISNEY', 'GARBAGE_PAIL_KIDS', 'MAGIC_THE_GATHERING', 'WNBA', 'NCAA_BK', 'GOLF', 'VEE_FRIENDS', 'DUDE_PERFECT', 'OTHER', 'ORIGINALS']],
}, total=False)

FanaticsliveChannelDefaultParams = TypedDict('FanaticsliveChannelDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

FanaticsliveChannelTextResponseParams = TypedDict('FanaticsliveChannelTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

FanaticsliveChannelStreamParams = TypedDict('FanaticsliveChannelStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

FanaticsliveLeaguesDefaultParams = TypedDict('FanaticsliveLeaguesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticsliveLeaguesTextResponseParams = TypedDict('FanaticsliveLeaguesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticsliveLeaguesStreamParams = TypedDict('FanaticsliveLeaguesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticsliveShopDefaultParams = TypedDict('FanaticsliveShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

FanaticsliveShopTextResponseParams = TypedDict('FanaticsliveShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

FanaticsliveShopStreamParams = TypedDict('FanaticsliveShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

FanaticsliveShopShowsDefaultParams = TypedDict('FanaticsliveShopShowsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'status': Required[Literal['live', 'replay']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

FanaticsliveShopShowsTextResponseParams = TypedDict('FanaticsliveShopShowsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'status': Required[Literal['live', 'replay']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

FanaticsliveShopShowsStreamParams = TypedDict('FanaticsliveShopShowsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'status': Required[Literal['live', 'replay']],
    'after': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

FanaticsliveShopsDefaultParams = TypedDict('FanaticsliveShopsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FanaticsliveShopsTextResponseParams = TypedDict('FanaticsliveShopsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FanaticsliveShopsStreamParams = TypedDict('FanaticsliveShopsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

FanaticsliveShowDefaultParams = TypedDict('FanaticsliveShowDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

FanaticsliveShowTextResponseParams = TypedDict('FanaticsliveShowTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

FanaticsliveShowStreamParams = TypedDict('FanaticsliveShowStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

FanaticsliveInstantRipsDefaultParams = TypedDict('FanaticsliveInstantRipsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

FanaticsliveInstantRipsTextResponseParams = TypedDict('FanaticsliveInstantRipsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

FanaticsliveInstantRipsStreamParams = TypedDict('FanaticsliveInstantRipsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

FanaticsliveShowSpotsDefaultParams = TypedDict('FanaticsliveShowSpotsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

FanaticsliveShowSpotsTextResponseParams = TypedDict('FanaticsliveShowSpotsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

FanaticsliveShowSpotsStreamParams = TypedDict('FanaticsliveShowSpotsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

FanaticsliveSpotSearchDefaultParams = TypedDict('FanaticsliveSpotSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'region': NotRequired[Literal['AT', 'DE', 'GB', 'US']],
    'league': NotRequired[str],
    'shop_name': NotRequired[str],
    'show_id': NotRequired[str],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticsliveSpotSearchTextResponseParams = TypedDict('FanaticsliveSpotSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'region': NotRequired[Literal['AT', 'DE', 'GB', 'US']],
    'league': NotRequired[str],
    'shop_name': NotRequired[str],
    'show_id': NotRequired[str],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

FanaticsliveSpotSearchStreamParams = TypedDict('FanaticsliveSpotSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'region': NotRequired[Literal['AT', 'DE', 'GB', 'US']],
    'league': NotRequired[str],
    'shop_name': NotRequired[str],
    'show_id': NotRequired[str],
    'min_price': NotRequired[int],
    'max_price': NotRequired[int],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)
