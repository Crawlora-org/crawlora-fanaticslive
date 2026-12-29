import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FanaticsLiveClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-fanaticslive-js/0.1.0" });
    this["break"] = (...args) => this.request("fanaticslive-break", ...args);
    this["browse"] = (...args) => this.request("fanaticslive-browse", ...args);
    this["channel"] = (...args) => this.request("fanaticslive-channel", ...args);
    this["leagues"] = (...args) => this.request("fanaticslive-leagues", ...args);
    this["shop"] = (...args) => this.request("fanaticslive-shop", ...args);
    this["shopShows"] = (...args) => this.request("fanaticslive-shop-shows", ...args);
    this["shops"] = (...args) => this.request("fanaticslive-shops", ...args);
    this["show"] = (...args) => this.request("fanaticslive-show", ...args);
    this["instantRips"] = (...args) => this.request("fanaticslive-instant-rips", ...args);
    this["showSpots"] = (...args) => this.request("fanaticslive-show-spots", ...args);
    this["spotSearch"] = (...args) => this.request("fanaticslive-spot-search", ...args);
  }
}

export { FanaticsLiveClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default FanaticsLiveClient;
