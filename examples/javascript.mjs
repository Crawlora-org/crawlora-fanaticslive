import { FanaticsLiveClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FanaticsLiveClient({ apiKey });

  const leagues = await client.leagues({  });
  console.log("leagues", leagues);
  const browse = await client.browse({ league: "POKEMON" });
  console.log("browse", browse);
