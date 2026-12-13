# Short evaluation: DHT Holdings, Inc. (DHT) — 2026-12-13
## Bear thesis
VLCC earnings look like a war-driven spike, not a better business. TTM operating margin is 68.3% against 32.0-40.6% in FY2023-25, and ROIC is 46.8% against a 5-year history that never passed 15.6% [Certain]. The Reuters piece dated 2026-12-09 ties tanker profits to the Iran war [Likely]. Owners are spending the windfall on new tonnage, and DHT itself has just bought 10 VLCC newbuild resales [Certain]. That adds supply into a peak and ties DHT to capex it cannot cut [Likely]. FCF conversion has fallen to 12.8% and P/B of 2.5x sits above its 5-year max of 1.7x [Certain]. The price is below its 50-day average and 20% off its October high [Certain]. Any de-escalation would cut spot rates quickly [Guessing].

## Bull case against the short
Management expects strong Q4 bookings to deliver another record quarter (Q3 transcript, 2026-11-10) [Likely], so the next print helps the longs rather than revealing a fade. On current earnings the shares trade at 5.0x P/E and 4.7x EV/EBITDA, both below their 5-year lows, which suggests the market already prices a fade [Certain]. The price is still 9.3% above a rising 200-day average [Certain]. A short must also pay DHT's large variable dividend [Likely]. Geopolitical disruption to shipping can last longer than expected [Guessing]. The low FCF reflects fleet investment, not accruals, and net debt is only 0.43x EBITDA [Certain].

## Decision
```json
{
  "ticker": "DHT",
  "decision": "NO",
  "conviction": 3,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 2,
    "deterioration": 1,
    "capital_need": 2,
    "catalyst": 1,
    "momentum": -1,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "War-driven VLCC rates have lifted margins to roughly double DHT's own history while the company commits to 10 newbuilds at the top of the cycle, so earnings and the multiple on book should fade.",
  "catalyst": {"text": "Q4 2026 results and Q1 2027 bookings update", "date": "2027-02-08"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 75%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 75}},
    {"text": "TTM ROIC rises above 55%", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 55}},
    {"text": "Close above the 52-week high of 26.91", "check": {"source": "statistics", "field": "price", "op": ">", "value": 26.91}},
    {"text": "The company reports a durable ceasefire-independent rise in long-term time-charter cover"}
  ],
  "bull_case": "Q4 bookings point to another record quarter, the stock is already at 5x peak earnings, and a short pays a large variable dividend."
}
```
