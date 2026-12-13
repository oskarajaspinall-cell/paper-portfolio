# Short evaluation: Okeanis Eco Tankers Corp. (OSL:OET) — 2026-12-13

## Bear thesis
TTM operating margin of 63.7% and ROE of 96.7% sit far above the FY2021-25 range (operating margin 18.9-48.7%) [Certain]. That is the tanker charter rate, not a better business: a spot-exposed fleet has no structural margin step-up [Likely]. The Q3 call flagged falling freight rates and a rising tanker orderbook [Likely]. On mid-cycle earnings the 4.6x P/E is not cheap, and P/B of 3.4x is far above its 5-year max of 2.1x [Certain]. Cash lags profit: FCF margin fell from 31.3% to 15.5% and FCF covers only 25.5% of net income [Certain]. Shares are up 16.47% YoY [Certain]. The price is 4.2% below a turning 50-day average and well off the 966 NOK high [Certain].

## Bull case against the short
Q4 is 71% booked at very high rates, so the next print (Mar 19, 2027) will probably be another record and fund a large dividend [Likely]. That is a strong yield prop that short sellers pay [Likely]. Tanker rates are driven by geopolitics and sanctions, and with a 5y beta of -0.11 a new disruption could lift rates again with no warning [Guessing]. The stock is still 29.6% above a 200-day average that is rising, with the 50-day 35.2% above it, so the longer trend has not broken [Certain]. Insiders own 46.61%, so a takeover or go-private is possible [Guessing]. Net debt/EBITDA is 0.79x, so the balance sheet is not a forced-seller risk [Certain].

## Decision
```json
{
  "ticker": "OSL:OET",
  "decision": "NO",
  "conviction": 3,
  "parts": {
    "overvaluation": 2,
    "peak_cycle": 2,
    "deterioration": 1,
    "capital_need": 1,
    "catalyst": 1,
    "momentum": -1,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Peak tanker rates have doubled margins against the 5-year record and P/B sits above its 5-year max, but the next print is already booked at high rates, so the fade is unlikely to show within 6 months.",
  "catalyst": {"text": "Q4 2026 results and Q1 2027 rate coverage", "date": "2027-03-19"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 70%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 70}},
    {"text": "TTM gross margin rises above 75%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 75}},
    {"text": "Price closes above the 966 NOK 52-week high", "check": {"source": "statistics", "field": "price", "op": ">", "value": 966}},
    {"text": "Q4 release shows forward coverage at rates at or above the Q4 level"}
  ],
  "bull_case": "Q4 is mostly booked at record rates and geopolitics can extend the tanker upcycle, so the dividend and next print can support the stock through the 6-month window."
}
```
