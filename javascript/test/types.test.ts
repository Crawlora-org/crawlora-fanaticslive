import { FanaticsLiveClient } from "../src/index.js";

const client = new FanaticsLiveClient({ apiKey: "test-key" });
void client.break({"id": "sample"});
void client.request("fanaticslive-break", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("fanaticslive-break", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("fanaticslive-break", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.break({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("fanaticslive-break", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("fanaticslive-break", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.leagues();
void client.request("fanaticslive-leagues");
// @ts-expect-error The selected operation requires its documented params.
void client.break();
