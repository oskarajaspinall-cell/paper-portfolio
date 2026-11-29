# Evaluation: Tata Motors Limited (NSE:TMCV) — 2026-11-29
## Bear case
This is a cyclical truck maker reporting what look like peak returns. TTM ROIC of 87.6% is already 12.1pp below its 2-year high of 99.7%, and the note judges it a small-capital, working-capital-float artefact rather than a run-rate [Likely]. FCF/NI of 261.7% probably reflects payables and advances that reverse in a freight downturn, so the P/FCF of 9.5x overstates cheapness. On EBITDA, the cleaner read, the stock trades at 15.4x, above the 11.3x peer median, and P/B of 10.3x is also above peers [Certain]. Management flagged further commodity inflation pressure on margins in Q2 [Likely]. With no own-history multiples and no computable fair value, there is no valuation anchor [Certain]. The price sits just below its 200-day average with 3-month momentum of -9.8%, so trend support is absent [Certain]. Iveco/Europe exposure is unquantified [Certain].
## Bull case
The business is working: Q2 wholesales grew strongly with market-share gains and strong cash generation per the call summary [Likely]. Operating margin rose to 8.6% TTM from 6.8% in FY2025, FCF margin to 17.6%, and the balance sheet moved to net cash (-0.91x net debt/EBITDA) [Certain]. P/E of 24.9x is below the 30.9x peer median and the FCF yield is 10.52% [Certain]. The 12-month change of +31.7% beats SPY by 24.6pp [Certain]. Electrification, international growth and the Iveco combination could lift through-cycle margins and make today's returns more durable than a pure cycle peak [Guessing]. A stronger rupee is a USD-translation tailwind (macro overlay, context only) [Certain].
## Decision
```json
{
  "ticker": "NSE:TMCV",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "TTM ROIC, operating margin and FCF margin all rose over the last year [RA-T, IS-T, CF-T]; ROIC is below its 2-year high from a peak-like level, which the bear case addresses.", "moat": "narrow", "key_risk": "medium", "key_risk_text": "A commercial-vehicle downcycle or commodity inflation reverses the working-capital float and compresses margins from peak-like returns.", "veto": null},
  "thesis": "A cash-rich Indian truck leader at strong returns, but on likely peak-cycle economics with no valuation anchor and no trend support.",
  "rationale": "Quality and balance sheet are strong, but returns look cyclical-peak, EV/EBITDA and P/B sit above peers, no fair value or own-history multiples exist, and the price is below its 200-day average. Good but not compelling: AVOID.",
  "price_at_decision": 426.80,
  "price_date": "2026-11-27",
  "research_note": "research/NSE-TMCV/2026-11-29.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 6.5%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 6.5}},
    {"text": "FCF margin (TTM) falls below 8%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA rises above 1.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}},
    {"text": "ROCE (TTM, ratios page) falls below 22%"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 529, "basis": "P/E re-rates toward the 30.9x peer median on TTM earnings as share gains and cash generation persist [RA, P:NSE:ASHOKLEY, P:NSE:EICHERMOT]."},
    "base": {"probability": 0.45, "target_price_12m": 427, "basis": "Margins hold near the 8.6% TTM level against commodity pressure flagged on the Q2 call, and the 24.9x P/E holds [IS, OV transcript]."},
    "bear": {"probability": 0.30, "target_price_12m": 322, "basis": "A freight downturn reverses working-capital FCF and EV/EBITDA de-rates toward the 11.3x peer median, back to the 52-week low [RA, HI]."}
  },
  "entry_price": null,
  "entry_basis": "No fair value is computable and no own-history multiples exist; the obstacle is peak-cycle return quality and no valuation anchor, so a lower price alone would not establish conviction 4."
}
```
