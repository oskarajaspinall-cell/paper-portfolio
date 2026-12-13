# Short evaluation: Yangtze Optical Fibre And Cable Joint Stock Limited Company (HKG:6869) — 2026-12-13
## Bear thesis
TTM operating margin of 35.2% and ROIC of 32.0% compare with FY2021-FY2025 operating margins of 3.8%-9.7% and ROIC of 3.6%-7.8%: a fibre/cable maker earning that is a cyclical price spike, not a new business [Likely]. On normal earnings the stock is dear: P/B 6.9x vs a 5y median of 1.2x, EV/Sales 5.7x above its 5y max, and the mechanical base fair value is 36.64 HKD vs 78.30 [Certain]. FCF conversion is 69.1%, so earnings run ahead of cash [Certain], and shares rose 6.17% YoY [Certain]. FY2026 results (Mar 25, 2027) could show the H2 margin fade [Guessing].

## Bull case against the short
The move has largely happened: the price fell from the 305.00 high to 78.30, is -57.3% over 3 months and -52.5% below its 200-day average [Certain]; bounce risk is high and RSI is 41.0. On TTM earnings the P/E is 8.4x, below its 5y minimum, with net cash (-0.09x net debt/EBITDA) and FCF margin 19.4% [Certain]. If AI data-centre fibre demand is a lasting step-up, earnings hold and the de-rating is already overdone [Guessing]. ATR of 9.6% makes a put expensive [Certain].

## Decision
```json
{
  "ticker": "HKG:6869",
  "decision": "NO",
  "conviction": 2,
  "parts": {
    "overvaluation": 2,
    "peak_cycle": 2,
    "deterioration": 1,
    "capital_need": 0,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Peak fibre-cycle margins far above the company's own history should fade, but the stock already fell from 305.00 to 78.30 HKD, so most of the move has happened.",
  "catalyst": {"text": "FY2026 results", "date": "2027-03-25"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 40%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 40}},
    {"text": "TTM gross margin rises above 55%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 55}},
    {"text": "TTM FCF margin rises above 25%", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 25}}
  ],
  "bull_case": "The stock has already fallen far below its 200-day average and trades at 8.4x TTM earnings with net cash, so a lasting AI-fibre step-up or a simple bounce would beat the short."
}
```
