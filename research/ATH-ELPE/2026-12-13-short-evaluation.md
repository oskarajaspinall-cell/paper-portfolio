# Short evaluation: HELLENiQ ENERGY Holdings S.A. (ATH:ELPE) — 2026-12-13
## Bear thesis
This is a refiner at a crack-spread peak, not a better business [Certain]: the Q3 2026 release credits "record-high benchmark refining margins" and an energy crisis. TTM operating margin of 15.1% against 3.3% in FY2024 and FY2025, and ROIC of 30.8% against 1.7-5.3%, will mean-revert as crude sourcing normalises [Likely]. On FY2025-type margins the 3.1x P/E is closer to the 5.6x median or above it, and P/B of 1.2x already sits above its 5-year max of 0.9x [Likely]. The price is 4.0% below a 50-day average it fell through after the 19.86 high, and 3-month momentum is -5.2% [Certain]. A €1bn Romania renewables plan locks in capex as cash falls [Likely].

## Bull case against the short
Even on peak numbers the stock is priced as if the peak is already ending: P/E 3.1x, EV/EBITDA 2.7x and a 22.34% FCF yield [Certain]. That cash is real (FCF conversion 68.9%), and it funds a 4.52% fall in the share count, a doubled interim dividend and lower debt (net debt/EBITDA 0.71x) [Certain]. Management guides to a strong Q4, so the Feb 25, 2027 results are more likely to confirm the peak than to show it fading [Likely]. The stock is still 26.6% above its 200-day average with a rising 50-day, and beta is 0.12, so it offers little edge against an Energy sector ETF that rises on the same margins [Likely].

## Decision
```json
{
  "ticker": "ATH:ELPE",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 2,
    "deterioration": 0,
    "capital_need": 1,
    "catalyst": 1,
    "momentum": -1,
    "takeover_appeal": -1,
    "crowding": 0,
    "insider_support": -1
  },
  "thesis": "Record refining margins are cyclical and will fade, but a 3x P/E, a 22% FCF yield and FCF-funded buybacks already price much of the fade.",
  "catalyst": {"text": "Q4 2026 results", "date": "2027-02-25"},
  "falsifiers": [
    {"text": "TTM operating margin stays above 15% after Q4 results", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 15}},
    {"text": "TTM gross margin rises above 22%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 22}},
    {"text": "Close above the 6-month high of 19.86 EUR"},
    {"text": "Management guides 2027 refining margins at or above 2026 levels"}
  ],
  "bull_case": "Cheap even on normalising earnings, with real free cash flow funding buybacks and a doubled dividend, so the fade is largely priced."
}
```
