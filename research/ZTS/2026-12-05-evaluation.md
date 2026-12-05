# Evaluation: Zoetis Inc. (ZTS) — 2026-12-05
## Bear case
Companion animal, about 67.3% of nine-month revenue [company-reported], is losing ground: the 10-Q cites heightened dermatology competition and price sensitivity, generics on Convenia and Cerenia and lower Librela and vaccine sales, with nine-month revenue relatively flat [Certain]. Management's conference remarks plan for persistent pressure on visits and competition [Likely]. The Direction change lines stand: ROIC is 2.4pp and ROCE 2.9pp below their 2-year highs, and rolling FCF margin is -0.7pp [Certain]; if competition drives it, the decline becomes structural [Guessing]. Buybacks and dividends outran FCF, so net debt/EBITDA rose from 1.26x to 1.92x [Likely]. The blended fair value is flagged unreliable and the DCF base of 87.98 sits only modestly above the 81.50 close [Certain]. The price is 7.7% below its 200-day average, with the 50-day 10.9% below the 200-day: no trend support [Certain].
## Bull case
Returns remain elite: ROIC 26.6%, operating margin 37.9% (flat on the year), gross margin 71.6%, FCF margin 23.5% [Certain]. ROCE is up 2.5pp on a year earlier and ROIC is flat over 3 years; the recast fiscal calendar, restructuring and the PetMedix impairment muddy comparisons rather than show erosion [Likely]. Cytopoint Plus (USDA-licensed, 75 days of itch relief), the Vetscan OmniMax launch and new poultry and equine vaccine licences show the pipeline is active, and management said U.S. Apoquel share loss narrowed in Q3 [Likely]. Every multiple sits below its own 5-year minimum: P/E 13.8x, EV/EBITDA 10.1x, a 6.75% FCF yield, and the reverse DCF implies only 2.4% year-1 revenue growth [Certain]. Shares fell 5.45% in a year; Altman Z 5.43 and beta 0.66 [Certain]. Macro is context only (research/ZTS/2026-12-05-macro.md) [Likely].
## Decision
```json
{
  "ticker": "ZTS",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 3,
  "new_evidence": {"type": "new_information", "text": "Since the 2026-11-23 review: at the Piper Sandler conference on 2026-12-01 management said its plans combine prudent near-term demand assumptions with cost discipline (https://stockanalysis.com/stocks/zts/transcripts/809560-piper-sandler-38th-annual-healthcare-conference/), and the refreshed fact sheet lowers the DCF base to 87.98 while the close rose to 81.50, so the expected-value upside falls below the scorecard's hold band."},
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Rolling ROIC is -0.4pp and FCF margin -0.7pp on the year, both marked flat; operating margin 37.9% vs 37.6% a year earlier [IS-T]; ROCE +2.5pp on the year [RA-T]. ROIC and ROCE sit below 2-year highs but are flat to up over 3 years.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Companion-animal share loss (dermatology competition, Librela, Convenia/Cerenia generics) turns into falling total revenue and margins in 2027, as management's cautious planning suggests.",
    "veto": null
  },
  "thesis": "A high-return animal-health franchise with intact margins trades below its own 5-year minimum multiples, pricing near-stagnation, but companion-animal competition keeps the upside uncertain.",
  "rationale": "Quality and cash returns are intact and every own-history multiple sits below its 5-year floor, but companion-animal competition is real, the fair value is unreliable and there is no trend support; the scorecard gives 3. HOLD at the conviction-3 size (the downgrade rule trims mechanically if above it); no ADD.",
  "price_at_decision": 81.50,
  "price_date": "2026-12-04",
  "research_note": "research/ZTS/2026-12-05.md",
  "triggers": [
    {"text": "TTM operating margin falls below the FY2023 5-year low of 35.9%, showing competition is eroding profitability, not just growth.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 35.9}},
    {"text": "TTM gross margin falls below the FY2022 5-year low of 69.7%, signalling structural loss of pricing power.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 69.7}},
    {"text": "TTM ROIC falls below 22%, a clear break below the five-year range, showing the moat's returns are eroding.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 22}},
    {"text": "Trailing revenue declines year on year for two consecutive quarters with dermatology cited in the 10-Q MD&A, or 2027 guidance implies a total revenue decline."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 122.47, "basis": "Cytopoint Plus stabilises dermatology and growth beats the 2.4% the reverse DCF implies, so the price reaches the blended base fair value of 122.47 [fact sheet Fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 87.98, "basis": "Margins hold near 37.9% [IS-T] with flat sales and buybacks shrink the share count; the price moves to the DCF base of 87.98 [fact sheet Fair value], weighting the DCF because the blend is flagged unreliable."},
    "bear": {"probability": 0.25, "target_price_12m": 68.77, "basis": "Companion-animal erosion deepens into falling 2027 revenue (10-Q, research/ZTS/2026-12-05.md) and the price retests the 52-week low of 68.77 [HI], below the bear fair value of 73.86."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle to an ADD: every multiple already sits below its 5-year floor; the gap is companion-animal competition risk, an unreliable fair value and no trend support, so a lower price alone would not change the decision. Re-check on 2027 guidance.",
  "replaces": null,
  "replacement_reason": null
}
```
