"""IQ Option: the last minute of a pair in one-second candles.

    python examples/one_second.py EURUSD-OTC
"""
import sys
from datetime import datetime, timezone

from otcharts import Client

pair = sys.argv[1] if len(sys.argv) > 1 else "EURUSD-OTC"

for b in Client().candles("iq", pair, tf=1, limit=60):
    clock = datetime.fromtimestamp(b.time, timezone.utc).strftime("%H:%M:%S")
    print(clock, b.close, "*" if b.high != b.low else "")
