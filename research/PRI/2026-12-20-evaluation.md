# Evaluation: Primerica, Inc. (PRI) — 2026-12-20
## Bear case
The fall has a business cause, not just a market one. The Q3 10-Q says new recruits, newly licensed representatives and the licensed sales force all fell, lapses stayed above long-term levels and new term policies issued fell [Certain]; the call guided Q4 trends to moderate [Certain]. Recruiting is the engine: fewer agents today means less term-life premium in later years, so today's 31.2% ROE is a lagging figure [Likely]. ROIC is flat over the last year and below its 2-year high of 19.9% [Certain]. The cheap P/E of 10.3x, below its 5y minimum, may simply price a stalled growth engine, and the mechanical fair value base of 266.38 sits only slightly above the close [Certain]. The stock is below both its 50- and 200-day averages with no sign of the decline turning [Certain]. No company event explains the latest leg, so there is no catalyst to reverse it [Likely].
## Bull case
Returns are excellent and intact: ROIC 19.4% TTM, up from 15.6% in FY2021, ROE 31.2%, Piotroski F 7 [Certain]. Cash generation is strong (FCF conversion 116.8% of net income, FCF yield 11.81%) and goes back to owners: shares fell 4.86% YoY and a new buyback for 2027 is authorised [Certain]. Leverage keeps falling, 0.85x net debt/EBITDA on the site definition [Certain]. Q3 adjusted EPS beat, with record investment sales [Certain]. P/E 10.3x and EV/EBITDA 7.9x are below their 5y minimums and well below peers [Certain]. If recruiting stabilises, the multiple can return toward its 5y median of 12.6x while buybacks lift per-share earnings [Likely]. Macro is context only (overlay: rates and spreads show no sharp change) [Likely].
## Decision
```json
{
  "ticker": "PRI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "Python lists no falling quality metric beyond what it computes; ROIC is flat over the last year (+0.5pp) and rising over 3 years.", "moat": "narrow", "key_risk": "medium", "key_risk_text": "The recruiting and licensed-sales-force decline in the Q3 10-Q persists, shrinking future term-life sales so returns fade and the low multiple is justified. Country risk (Canada) is unquantified and not adverse per the overlay, so it is not the key risk.", "veto": null},
  "thesis": "A high-return, cash-generative distributor priced below its own 5y multiple range, but its recruiting engine is shrinking and the price sits close to fair value.",
  "rationale": "Quality and capital returns are strong, but the dip follows a real deterioration in recruiting and term-life production, and the value blend gives too little discount for conviction 4. Cash is acceptable; re-examine at a deeper discount or once recruiting stabilises.",
  "price_at_decision": 260.13,
  "price_date": "2026-12-18",
  "research_note": "research/PRI/2026-12-20.md",
  "triggers": [
    {"text": "ROE (statistics page) falls below 25%, showing returns fading", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 25}},
    {"text": "ROIC (statistics page) falls below 16%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 16}},
    {"text": "Share count change YoY turns positive (buybacks stop)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}},
    {"text": "The next 10-Q shows the life-licensed representative count stabilising or rising versus a year earlier (company-reported, sec.gov): would remove the main obstacle"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 318, "basis": "Recruiting stabilises and P/E returns to its 5y median 12.6x [RA] from 10.3x, near the fair-value bull 309.43 plus buyback accretion (shares -4.86% YoY [ST])."},
    "base": {"probability": 0.5, "target_price_12m": 275, "basis": "Returns hold (ROE 31.2% [RA]) while recruiting stays soft; P/E edges back toward its 5y minimum 11.0x [RA], slightly above the fair-value base 266.38."},
    "bear": {"probability": 0.25, "target_price_12m": 230, "basis": "The 10-Q recruiting and sales-force decline continues and the multiple stays compressed, back to the 52-week low 230.09 [HI], below the fair-value bear 251.74 because the model does not see the shrinking agent base."}
  },
  "entry_price": 226.42,
  "entry_basis": "valuation file: base 266.38 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
