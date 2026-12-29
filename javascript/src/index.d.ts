import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class FanaticsLiveClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  break(params: OperationParamsMap["fanaticslive-break"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browse(params: OperationParamsMap["fanaticslive-browse"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  channel(params: OperationParamsMap["fanaticslive-channel"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagues(params?: OperationParamsMap["fanaticslive-leagues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shop(params: OperationParamsMap["fanaticslive-shop"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shopShows(params: OperationParamsMap["fanaticslive-shop-shows"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  shops(params?: OperationParamsMap["fanaticslive-shops"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  show(params: OperationParamsMap["fanaticslive-show"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instantRips(params: OperationParamsMap["fanaticslive-instant-rips"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showSpots(params: OperationParamsMap["fanaticslive-show-spots"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  spotSearch(params?: OperationParamsMap["fanaticslive-spot-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  break(params: OperationParamsMap["fanaticslive-break"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browse(params: OperationParamsMap["fanaticslive-browse"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  channel(params: OperationParamsMap["fanaticslive-channel"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagues(params?: OperationParamsMap["fanaticslive-leagues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shop(params: OperationParamsMap["fanaticslive-shop"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shopShows(params: OperationParamsMap["fanaticslive-shop-shows"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  shops(params?: OperationParamsMap["fanaticslive-shops"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  show(params: OperationParamsMap["fanaticslive-show"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instantRips(params: OperationParamsMap["fanaticslive-instant-rips"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showSpots(params: OperationParamsMap["fanaticslive-show-spots"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  spotSearch(params?: OperationParamsMap["fanaticslive-spot-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  break(...args: OperationRequestArgs<"fanaticslive-break">): Promise<OperationResponseMap["fanaticslive-break"]>;
  browse(...args: OperationRequestArgs<"fanaticslive-browse">): Promise<OperationResponseMap["fanaticslive-browse"]>;
  channel(...args: OperationRequestArgs<"fanaticslive-channel">): Promise<OperationResponseMap["fanaticslive-channel"]>;
  leagues(...args: OperationRequestArgs<"fanaticslive-leagues">): Promise<OperationResponseMap["fanaticslive-leagues"]>;
  shop(...args: OperationRequestArgs<"fanaticslive-shop">): Promise<OperationResponseMap["fanaticslive-shop"]>;
  shopShows(...args: OperationRequestArgs<"fanaticslive-shop-shows">): Promise<OperationResponseMap["fanaticslive-shop-shows"]>;
  shops(...args: OperationRequestArgs<"fanaticslive-shops">): Promise<OperationResponseMap["fanaticslive-shops"]>;
  show(...args: OperationRequestArgs<"fanaticslive-show">): Promise<OperationResponseMap["fanaticslive-show"]>;
  instantRips(...args: OperationRequestArgs<"fanaticslive-instant-rips">): Promise<OperationResponseMap["fanaticslive-instant-rips"]>;
  showSpots(...args: OperationRequestArgs<"fanaticslive-show-spots">): Promise<OperationResponseMap["fanaticslive-show-spots"]>;
  spotSearch(...args: OperationRequestArgs<"fanaticslive-spot-search">): Promise<OperationResponseMap["fanaticslive-spot-search"]>;
}
export { FanaticsLiveClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default FanaticsLiveClient;
