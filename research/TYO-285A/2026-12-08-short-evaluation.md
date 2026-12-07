# Short evaluation: Kioxia Holdings Corporation (TYO:285A) — 2026-12-08
## Bear thesis
NAND is a commodity, and Kioxia's returns are a textbook peak: TTM ROIC 130.0% against -15.7% in FY2024, and an operating margin of 69.1% against a 5-year range that includes -23.5% [Certain]. AI and data-centre SSD demand pulled pricing far above the cycle's normal level. Supply responds with a lag, and the soft guidance at the October results already pointed to slower growth [Likely]. On through-cycle earnings the stock is not cheap. The through-cycle DCF base is 6,816.74 JPY against a 10,140.00 close, and P/B of 5.5x sits above its 5-year median of 4.6x [Certain]. A beta of 4.46 means any AI-capex wobble hits the stock hard [Certain]. The Feb 10, 2027 results could confirm that pricing has peaked [Guessing].
## Bull case against the short
Most of the fade is already in the price. The stock is down from 37,566.67 to 10,140.00, more than 70%, with 6-month momentum at -57.7% [Certain]. The price is 6.2x P/E and 6.4x P/FCF, with a 15.72% FCF yield and net cash (net debt/EBITDA -0.14x) [Certain]. Management has a policy of returning excess cash, and FCF conversion was 94.6% TTM, so the cash is real [Likely]. Margins are still rising, not yet falling [Certain]. A planned US listing could bring new buyers [Guessing]. With a 9.7% daily ATR and the November low of 6,753.00 already bounced from, a put would pay for a fade the market has largely priced [Likely].
## Decision
```json
{
  "ticker": "TYO:285A",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 2,
    "deterioration": 0,
    "capital_need": 0,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": -1,
    "crowding": 0,
    "insider_support": -1
  },
  "thesis": "NAND returns are at a clear cyclical peak, but the stock has already fallen more than 70% from its high and trades on a 15.72% FCF yield with net cash, so little of the fade is left to earn.",
  "catalyst": {"text": "Q3 FY2027 results", "date": "2027-02-10"},
  "falsifiers": [
    {"text": "TTM operating margin falls below 40% (the fade is confirmed and over)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 40}},
    {"text": "TTM ROIC rises above 150% (the peak keeps extending)", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 150}},
    {"text": "TTM FCF margin falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}}
  ],
  "bull_case": "The stock has already fallen more than 70% from its high, and on a 6.4x P/FCF with net cash and excess-cash returns it has more bounce risk than downside left."
}
```
