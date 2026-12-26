# Evaluation: Global Ship Lease, Inc. (GSL) — 2026-12-26
## Bear case
GSL is a containership lessor with no durable moat: ships are fungible and returns last only as long as today's charters [Likely]. Returns are rolling over: ROIC fell from 21.4% to 18.7% over 12 months, ROCE from 16.7% to 14.7% and operating margin from 53.2% to 49.9% (RA-T, IS-T) [Certain]; operating margin has also fallen over 5 years (IS) [Certain]. Cover drops to 74% for 2028 (Q3 release headline) [Likely], so a container downturn reprices the fleet at renewal while newbuilds ordered near the cycle high deliver [Guessing]. The price of 42.05 sits above the base fair value of 38.35 [Certain]; EV/EBITDA at 3.6x is above its 5y median of 3.3x and P/FCF of 6.5x above its 5y max (RA) [Certain]. The valuation points come from trend strength, not discount: if charter rates slip, the multiple de-rates toward the 28.79 bear value [Likely]. Shares rose 3.24% YoY (ST) [Certain].
## Bull case
The balance sheet is transformed: net debt/EBITDA 0.27x versus 4.20x in FY2021 (BS, IS) [Certain]. Revenue is contracted, with 98% cover for 2027, $3.4 billion of contracted revenue and 15 of 17 newbuilds chartered and financed (Q3 transcript headline) [Likely]. A new $1 billion facility at 1.5% over SOFR cuts funding cost (2026-10-12 headline) [Likely]. FCF yield is 15.28% (ST) [Certain] and the dividend was raised to $2.75 annualised (Q3 headline) [Likely]. ROIC of 18.7% remains within its 16.1%-20.7% 5y band, and the 12-month dip reflects depreciation on a growing fleet and normalising rates, not lost business [Likely]. The stock trades 12% below peers on EV/EBITDA, above its 200-day average and up 21.9% over 12 months (RA, ST) [Certain]. Q3 beat on revenue and EPS (headline) [Likely].
## Decision
```json
{
  "ticker": "GSL",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A de-levered containership lessor with contracted cash flows, but a commodity asset base past peak returns and priced above its own-history fair value.",
  "rationale": "Strong balance sheet and contracted revenue, but no moat, returns and margins falling over the last year, and the price above base fair value. Good but not compelling: AVOID; cash is acceptable.",
  "price_at_decision": 42.05,
  "price_date": "2026-12-24",
  "research_note": "research/GSL/2026-12-26.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC, ROCE and operating margin fell over 12 months [RA-T, IS-T] as charter rates normalise and fleet depreciation rises; no lost charters: 98% cover for 2027 and 15 of 17 newbuilds chartered (Q3 2026 release, /news/pr/1596-global-ship-lease-reports-results-for-the-third-quarter-of-2026/), net debt/EBITDA down to 0.27x [BS,IS]. Cyclical with the balance sheet intact, not a broken model.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A container charter-rate downturn that reprices the fleet as 2028+ cover (74%) rolls off, while newbuilds ordered near the cycle high deliver; with the price above base fair value on trend strength, slowing earnings would de-rate EV/EBITDA toward its 5y low. Macro overlay is context only; no adverse country risk (USD, 0% premium).",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM, ratios page) falls below 14%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 14}},
    {"text": "Net debt/EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "Operating margin (TTM) falls below 42%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 42}},
    {"text": "Next-fiscal-year contract cover in the quarterly release on globalshiplease.com drops materially with no replacement charters"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 46.57, "basis": "EV/EBITDA moves toward the 4.0x peer median [RA,P:DAC,P:CMRE,P:ESEA] on contracted EBITDA, retesting the 52-week high of 46.57 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 40.0, "basis": "Contracted 2027 revenue holds EBITDA while EV/EBITDA drifts from 3.6x toward its 5y median 3.3x [RA], between the 38.35 base fair value and today's price [valuation file]."},
    "bear": {"probability": 0.25, "target_price_12m": 28.79, "basis": "Charter-rate downturn and falling ROIC de-rate EV/EBITDA toward its 5y low of 2.6x [RA], the mechanical bear fair value of 28.79 [fact sheet Fair value]."}
  },
  "entry_price": 32.6,
  "entry_basis": "valuation file: base 38.35 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
