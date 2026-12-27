"""IQ Option: which instruments are listed, and which are really open.

    python examples/open_only.py
"""
from otcharts import Client

book = Client().symbols("iq")
open_now = [s for s in book if s.open]
otc = [s for s in open_now if s.symbol.endswith("-OTC")]

print(f"listed {len(book)}, open {len(open_now)}, of those OTC {len(otc)}\n")
for s in sorted(otc, key=lambda s: (-(s.payout or 0), s.symbol))[:25]:
    print(f"{s.symbol:18} {s.payout or 0:3.0f}%")
