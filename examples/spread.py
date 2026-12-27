"""IQ Option: the distance between bid and ask in the last candles.

    python examples/spread.py EURUSD-OTC

Uses plain web calls, because bid and ask are in the JSON and not in the client's candles.
"""
import json
import os
import sys
import urllib.parse
import urllib.request

pair = sys.argv[1] if len(sys.argv) > 1 else "EURUSD-OTC"
query = urllib.parse.urlencode({"venue": "iq", "symbol": pair, "tf": 60, "limit": 10})
ask = urllib.request.Request(
    "https://otcharts.com/v1/candles?" + query,
    headers={"Authorization": "Bearer " + os.environ["OTCHARTS_API_KEY"],
             "User-Agent": "iq-option-api example"})      # the default one is refused
candles = json.load(urllib.request.urlopen(ask, timeout=30))["candles"]

for c in candles:
    if c.get("bid") and c.get("ask"):
        print(c["time"], f"bid {c['bid']}  ask {c['ask']}  spread {c['ask'] - c['bid']:.6f}  {c['ticks']} price changes")
