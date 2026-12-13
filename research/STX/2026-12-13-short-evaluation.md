# Short evaluation: Seagate Technology Holdings plc (STX) — 2026-12-13

## Bear thesis
Hard-drive economics are cyclical: operating margin was -1.7% in FY2023 and is 40.5% TTM, ROIC 105.7% against -2.5% three years ago [Certain]. On normal margins, 26.7x peak earnings is expensive, and the mechanical base fair value of 229.11 sits 55.0% below the 509.54 close [Certain]; the reverse DCF needs 34.8% revenue growth next year [Certain]. The memory/flash selloff of November and TrendForce's call for falling 2027 flash prices could spill into nearline pricing [Guessing]. The trend has turned: price is 28.3% below a falling 200-day average [Certain]. Q2 results on Jan 26, 2027 could show pricing discipline slipping [Guessing].

## Bull case against the short
The move has largely happened: the stock is down about 55% from its 1,145.00 June high and trades near its November low of 432.04, so bounce risk is high [Certain]. Fundamentals are still accelerating, not fading: every rolling-12-month margin and return is at its 2-year high, FCF conversion is 94.6% and net debt/EBITDA is 0.24x [Certain]. Management cites four quarters of set purchase orders, mid-20% exabyte growth and HAMR adoption, which argue for a partial lasting step-up in a two-player nearline market [Likely]. Beta of 2.23 makes a put a bet on the AI tape more than on Seagate [Likely]. No deterioration signal exists to time the fade [Certain].

## Decision
```json
{
  "ticker": "STX",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 1,
    "deterioration": 0,
    "capital_need": 0,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Peak-cycle HDD margins should fade, but the stock already fell about 55% from its high while margins, FCF and the balance sheet are still improving, so there is no fade to short yet.",
  "catalyst": {"text": "Fiscal Q2 results", "date": "2027-01-26"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 45%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 45}},
    {"text": "TTM gross margin rises above 55%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 55}},
    {"text": "TTM FCF margin rises above 35%", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 35}},
    {"text": "Q2 results guide nearline pricing and exabyte shipments higher again"}
  ],
  "bull_case": "Already down about 55% from its high with margins, FCF and net cash still improving, the stock carries more bounce risk than fade left to capture."
}
```
