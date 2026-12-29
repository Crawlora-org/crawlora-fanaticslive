<?php

declare(strict_types=1);

namespace Crawlora\Fanaticslive;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'fanaticslive';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["fanaticslive-break", "fanaticslive-browse", "fanaticslive-channel", "fanaticslive-instant-rips", "fanaticslive-leagues", "fanaticslive-shop", "fanaticslive-shop-shows", "fanaticslive-shops", "fanaticslive-show", "fanaticslive-show-spots", "fanaticslive-spot-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"fanaticslive-break": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-break", "method": "GET", "params": [{"description": "Fanatics Live break id (UUID), e.g. from a show's breaks[].id or a spot search result's break_id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "9eb13043-0c5d-4281-9cae-27c6949be42f"}], "path": "/fanaticslive/break/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-browse": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-browse", "method": "GET", "params": [{"description": "Fanatics Live league type code. See GET /fanaticslive/leagues for the full list.", "enum": ["NFL", "NCAA_FB", "NBA", "MLB", "SOCCER", "NHL", "POKEMON", "STAR_WARS", "MLS", "UFC", "WWE", "F1", "NASCAR", "DISNEY", "GARBAGE_PAIL_KIDS", "MAGIC_THE_GATHERING", "WNBA", "NCAA_BK", "GOLF", "VEE_FRIENDS", "DUDE_PERFECT", "OTHER", "ORIGINALS"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "POKEMON"}], "path": "/fanaticslive/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["NFL", "NCAA_FB", "NBA", "MLB", "SOCCER", "NHL", "POKEMON", "STAR_WARS", "MLS", "UFC", "WWE", "F1", "NASCAR", "DISNEY", "GARBAGE_PAIL_KIDS", "MAGIC_THE_GATHERING", "WNBA", "NCAA_BK", "GOLF", "VEE_FRIENDS", "DUDE_PERFECT", "OTHER", "ORIGINALS"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticslive-channel": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-channel", "method": "GET", "params": [{"description": "Fanatics Live channel id (a UUID), e.g. from a shop or show result's channel.id field", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "adc4b55f-5e10-4ed0-8680-11875cfe1c94"}], "path": "/fanaticslive/channel/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-instant-rips": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-instant-rips", "method": "GET", "params": [{"description": "Fanatics Live show id, the same id GET /fanaticslive/show/{id} takes", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "186f8cac-d031-436a-b46d-9d9f0b839df2"}], "path": "/fanaticslive/show/{id}/instant-rips", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-leagues": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-leagues", "method": "GET", "params": [], "path": "/fanaticslive/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-shop": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shop", "method": "GET", "params": [{"description": "Fanatics Live shop slug, e.g. from a shops-list result's slug field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "we-the-hobby"}], "path": "/fanaticslive/shop/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-shop-shows": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shop-shows", "method": "GET", "params": [{"description": "Fanatics Live shop slug, e.g. from a shops-list result's slug field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "going-twice"}, {"description": "Which show list to return", "enum": ["live", "replay"], "in": "query", "name": "status", "required": true, "type": "string", "x-example": "live"}, {"description": "Pagination cursor from a previous response's next_cursor", "in": "query", "name": "after", "type": "string"}, {"description": "Max shows to return, 1-30 (default 24)", "in": "query", "maximum": 30, "minimum": 1, "name": "limit", "type": "integer", "x-example": 24}], "path": "/fanaticslive/shop/{slug}/shows", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["live", "replay"], "in": "query", "name": "status", "required": true, "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticslive-shops": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shops", "method": "GET", "params": [], "path": "/fanaticslive/shops", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-show": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-show", "method": "GET", "params": [{"description": "Fanatics Live show id, e.g. from a browse result's id field", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1b1aeec0-346b-4c8f-941a-bcb8af558a5a"}], "path": "/fanaticslive/show/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-show-spots": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-show-spots", "method": "GET", "params": [{"description": "Fanatics Live show id (UUID), e.g. from /fanaticslive/shop/{slug}/shows", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "ed313a70-1a45-407f-8970-0784ee053cc3"}], "path": "/fanaticslive/show/{id}/spots", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-spot-search": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-spot-search", "method": "GET", "params": [{"description": "Search text: team, player, product, break title, shop or show name", "in": "query", "name": "q", "type": "string", "x-example": "Arsenal"}, {"description": "Market the spot is sold in", "enum": ["AT", "DE", "GB", "US"], "in": "query", "name": "region", "type": "string", "x-example": "GB"}, {"description": "League type code from /fanaticslive/leagues", "in": "query", "name": "league", "type": "string", "x-example": "SOCCER"}, {"description": "Exact shop display name", "in": "query", "name": "shop_name", "type": "string", "x-example": "SideCards"}, {"description": "Keep the spots of one show (UUID)", "in": "query", "name": "show_id", "type": "string"}, {"description": "Minimum spot price, inclusive, in the currency's minor unit (pence or cents)", "in": "query", "minimum": 0, "name": "min_price", "type": "integer", "x-example": 1000}, {"description": "Maximum spot price, inclusive, in the currency's minor unit (pence or cents)", "in": "query", "minimum": 0, "name": "max_price", "type": "integer", "x-example": 10000}, {"description": "1-based page number (default 1)", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-100 (default 28)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer", "x-example": 28}], "path": "/fanaticslive/spots/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["AT", "DE", "GB", "US"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "league", "type": "string"}, {"in": "query", "name": "shop_name", "type": "string"}, {"in": "query", "name": "show_id", "type": "string"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-fanaticslive-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function break_(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-break", $params, $responseType);
    }
    public function browse(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-browse", $params, $responseType);
    }
    public function channel(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-channel", $params, $responseType);
    }
    public function leagues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-leagues", $params, $responseType);
    }
    public function shop(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-shop", $params, $responseType);
    }
    public function shop_shows(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-shop-shows", $params, $responseType);
    }
    public function shops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-shops", $params, $responseType);
    }
    public function show(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-show", $params, $responseType);
    }
    public function instant_rips(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-instant-rips", $params, $responseType);
    }
    public function show_spots(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-show-spots", $params, $responseType);
    }
    public function spot_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fanaticslive-spot-search", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
