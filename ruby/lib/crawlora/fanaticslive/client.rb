require "json"
require "net/http"
require "uri"

module Crawlora
  module Fanaticslive
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"fanaticslive-break": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-break", "method": "GET", "params": [{"description": "Fanatics Live break id (UUID), e.g. from a show's breaks[].id or a spot search result's break_id", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "9eb13043-0c5d-4281-9cae-27c6949be42f"}], "path": "/fanaticslive/break/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-browse": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-browse", "method": "GET", "params": [{"description": "Fanatics Live league type code. See GET /fanaticslive/leagues for the full list.", "enum": ["NFL", "NCAA_FB", "NBA", "MLB", "SOCCER", "NHL", "POKEMON", "STAR_WARS", "MLS", "UFC", "WWE", "F1", "NASCAR", "DISNEY", "GARBAGE_PAIL_KIDS", "MAGIC_THE_GATHERING", "WNBA", "NCAA_BK", "GOLF", "VEE_FRIENDS", "DUDE_PERFECT", "OTHER", "ORIGINALS"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "POKEMON"}], "path": "/fanaticslive/browse", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["NFL", "NCAA_FB", "NBA", "MLB", "SOCCER", "NHL", "POKEMON", "STAR_WARS", "MLS", "UFC", "WWE", "F1", "NASCAR", "DISNEY", "GARBAGE_PAIL_KIDS", "MAGIC_THE_GATHERING", "WNBA", "NCAA_BK", "GOLF", "VEE_FRIENDS", "DUDE_PERFECT", "OTHER", "ORIGINALS"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fanaticslive-channel": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-channel", "method": "GET", "params": [{"description": "Fanatics Live channel id (a UUID), e.g. from a shop or show result's channel.id field", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "adc4b55f-5e10-4ed0-8680-11875cfe1c94"}], "path": "/fanaticslive/channel/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-instant-rips": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-instant-rips", "method": "GET", "params": [{"description": "Fanatics Live show id, the same id GET /fanaticslive/show/{id} takes", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "186f8cac-d031-436a-b46d-9d9f0b839df2"}], "path": "/fanaticslive/show/{id}/instant-rips", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-leagues": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-leagues", "method": "GET", "params": [], "path": "/fanaticslive/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-shop": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shop", "method": "GET", "params": [{"description": "Fanatics Live shop slug, e.g. from a shops-list result's slug field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "we-the-hobby"}], "path": "/fanaticslive/shop/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-shop-shows": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shop-shows", "method": "GET", "params": [{"description": "Fanatics Live shop slug, e.g. from a shops-list result's slug field", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "going-twice"}, {"description": "Which show list to return", "enum": ["live", "replay"], "in": "query", "name": "status", "required": true, "type": "string", "x-example": "live"}, {"description": "Pagination cursor from a previous response's next_cursor", "in": "query", "name": "after", "type": "string"}, {"description": "Max shows to return, 1-30 (default 24)", "in": "query", "maximum": 30, "minimum": 1, "name": "limit", "type": "integer", "x-example": 24}], "path": "/fanaticslive/shop/{slug}/shows", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["live", "replay"], "in": "query", "name": "status", "required": true, "type": "string"}, {"in": "query", "name": "after", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "fanaticslive-shops": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-shops", "method": "GET", "params": [], "path": "/fanaticslive/shops", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-show": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-show", "method": "GET", "params": [{"description": "Fanatics Live show id, e.g. from a browse result's id field", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "1b1aeec0-346b-4c8f-941a-bcb8af558a5a"}], "path": "/fanaticslive/show/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-show-spots": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-show-spots", "method": "GET", "params": [{"description": "Fanatics Live show id (UUID), e.g. from /fanaticslive/shop/{slug}/shows", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "ed313a70-1a45-407f-8970-0784ee053cc3"}], "path": "/fanaticslive/show/{id}/spots", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "fanaticslive-spot-search": {"bodyParam": null, "bodyRequired": false, "id": "fanaticslive-spot-search", "method": "GET", "params": [{"description": "Search text: team, player, product, break title, shop or show name", "in": "query", "name": "q", "type": "string", "x-example": "Arsenal"}, {"description": "Market the spot is sold in", "enum": ["AT", "DE", "GB", "US"], "in": "query", "name": "region", "type": "string", "x-example": "GB"}, {"description": "League type code from /fanaticslive/leagues", "in": "query", "name": "league", "type": "string", "x-example": "SOCCER"}, {"description": "Exact shop display name", "in": "query", "name": "shop_name", "type": "string", "x-example": "SideCards"}, {"description": "Keep the spots of one show (UUID)", "in": "query", "name": "show_id", "type": "string"}, {"description": "Minimum spot price, inclusive, in the currency's minor unit (pence or cents)", "in": "query", "minimum": 0, "name": "min_price", "type": "integer", "x-example": 1000}, {"description": "Maximum spot price, inclusive, in the currency's minor unit (pence or cents)", "in": "query", "minimum": 0, "name": "max_price", "type": "integer", "x-example": 10000}, {"description": "1-based page number (default 1)", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-100 (default 28)", "in": "query", "maximum": 100, "minimum": 1, "name": "per_page", "type": "integer", "x-example": 28}], "path": "/fanaticslive/spots/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["AT", "DE", "GB", "US"], "in": "query", "name": "region", "type": "string"}, {"in": "query", "name": "league", "type": "string"}, {"in": "query", "name": "shop_name", "type": "string"}, {"in": "query", "name": "show_id", "type": "string"}, {"in": "query", "name": "min_price", "type": "integer"}, {"in": "query", "name": "max_price", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["fanaticslive-break", "fanaticslive-browse", "fanaticslive-channel", "fanaticslive-instant-rips", "fanaticslive-leagues", "fanaticslive-shop", "fanaticslive-shop-shows", "fanaticslive-shops", "fanaticslive-show", "fanaticslive-show-spots", "fanaticslive-spot-search"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-fanaticslive-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('break_') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-break', params, response_type: response_type)
      end
      define_method('browse') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-browse', params, response_type: response_type)
      end
      define_method('channel') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-channel', params, response_type: response_type)
      end
      define_method('leagues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-leagues', params, response_type: response_type)
      end
      define_method('shop') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-shop', params, response_type: response_type)
      end
      define_method('shop_shows') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-shop-shows', params, response_type: response_type)
      end
      define_method('shops') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-shops', params, response_type: response_type)
      end
      define_method('show') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-show', params, response_type: response_type)
      end
      define_method('instant_rips') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-instant-rips', params, response_type: response_type)
      end
      define_method('show_spots') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-show-spots', params, response_type: response_type)
      end
      define_method('spot_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('fanaticslive-spot-search', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
