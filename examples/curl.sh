#!/usr/bin/env bash
# IQ Option over plain HTTP. Needs OTCHARTS_API_KEY in the environment.
set -euo pipefail
H="Authorization: Bearer ${OTCHARTS_API_KEY:?set OTCHARTS_API_KEY first}"

# What is listed; look at "open" before you ask for a price
curl -sS -H "$H" "https://otcharts.com/v1/symbols?venue=iq"
echo
curl -sS -H "$H" "https://otcharts.com/v1/candles?venue=iq&symbol=EURUSD-OTC&tf=60&limit=3"
echo
