require_relative "lib/crawlora/fanaticslive/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-fanaticslive"
  spec.version = Crawlora::Fanaticslive::VERSION
  spec.summary = "Fanatics Live API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Fanatics Live API. Access league and shop discovery, live and replay shows, card breaks, and spot search. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fanaticslive-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-fanaticslive", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-fanaticslive/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
