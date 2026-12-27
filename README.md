# IQ Option API: OTC candles with bid and ask, no password

`pip install iqoptionapi` gives you version 0.5 from **October 2016**. The newer code lives
on GitHub ([Lu-Yi-Hsun/iqoptionapi](https://github.com/Lu-Yi-Hsun/iqoptionapi),
[iqoptionapi/iqoptionapi](https://github.com/iqoptionapi/iqoptionapi)); it signs in with your
email and password, and the second one says not to use it on a real account. If you want
orders from code, that is the road.

If you only want **prices**, you can leave your password at home. The files here read IQ
Option through the [OTCharts API](https://otcharts.com/iq-option-api), with a key. They
cannot open or close a position.

## Try it

```bash
pip install otcharts
export OTCHARTS_API_KEY=otc_live_...      # make one: https://otcharts.com/api-key
python examples/open_only.py
```

An IQ Option candle carries more than the other brokers' do:

```json
{"time":1798402680, "open":1.064495, "high":1.064685, "low":1.063885, "close":1.063885,
 "bid":1.06388, "ask":1.06389, "ticks":227}
```

`bid` and `ask` are the last ones of the candle, `ticks` is the number of price changes in
it. Candles start at **one second** (`tf=1`), and times are UTC.

## Files

| File | What it does |
|---|---|
| [`open_only.py`](examples/open_only.py) | which of the listed instruments are really open |
| [`spread.py`](examples/spread.py) | the distance between bid and ask, candle by candle |
| [`one_second.py`](examples/one_second.py) | the last minute in one-second candles |
| [`curl.sh`](examples/curl.sh) | the plain web calls |

## Two things that go wrong first

**The name.** OTC pairs have a hyphen and capitals: `EURUSD-OTC`. `EURUSD` without the
ending is the real pair, with another price, and shut at the weekend.

**The list.** On Sunday, 27 December 2026, IQ Option listed 286 instruments and 177 of them
were open. Ask for `open` first, or your program waits for prices that never come.

## Older candles and price

One-minute candles start at the end of July 2026, fifteen-minute and longer ones in April
2024. Reading them needs API Build ($49 a month). The current candles and one live pair come
with API Lite, $15 a month. Nothing renews by itself. [Plans](https://otcharts.com/pricing#api).

The code here is MIT. Reference: [otcharts.com/api](https://otcharts.com/api). Other brokers:
[Pocket Option](https://github.com/otcharts/pocket-option-api),
[Quotex](https://github.com/otcharts/quotex-api),
[BinoDex](https://otcharts.com/binodex-api).

We are not a partner of IQ Option, and nothing here is approved by it or meant as advice.
