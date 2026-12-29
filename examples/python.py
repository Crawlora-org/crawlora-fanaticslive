import os

from crawlora_fanaticslive import FanaticsLiveClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FanaticsLiveClient(api_key=api_key) as client:
    leagues = client.leagues()
    print('leagues', leagues)
    browse = client.browse(league='POKEMON')
    print('browse', browse)
