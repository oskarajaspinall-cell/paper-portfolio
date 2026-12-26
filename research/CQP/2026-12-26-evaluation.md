# Evaluation: Cheniere Energy Partners, L.P. (CQP) — 2026-12-26
## Bear case
Margins are still normalising down from the 2023 peak: on the rolling view operating margin is 5.8pp below its 2-year high of 40.0% and FCF margin 7.6pp below its 32.3% high, and all three tracked returns are falling over three years [Certain]. If the marketing margin on uncontracted volumes keeps compressing as global LNG supply grows, the TTM recovery reverses [Guessing]. The Phase 1 SPL expansion FID (2026-11-30) commits heavy lump-sum construction spend funded partly by debt, so leverage of 2.96x may climb back towards the 3.79x of FY2024 and FCF conversion (88.2%, down from 112.1%) may weaken further [Likely]. Q3 2026 EPS missed per a headline [Guessing]. CQP is controlled by Cheniere, which holds the GP, IDRs and related-party marketing terms, so minority unitholders depend on affiliate decisions [Likely]. The price sits 2.5% below its 200-day average, so there is no trend support [Certain].

## Bull case
Sabine Pass is irreplaceable, permitted Gulf Coast liquefaction capacity earning mostly fixed take-or-pay fees on long-term contracts [Likely], so the post-2023 margin decline is a normalisation of spot marketing upside rather than lost share [Likely]. TTM ROCE of 24.2% is up from 20.1% a year earlier and operating margin rose 4.6pp on the year [Certain]. Leverage has fallen to 2.96x from 5.27x in FY2021 [Certain]. At 10.8x P/E and 9.4x EV/EBITDA the units trade below their 5-year medians and at large discounts to midstream peers, with a 9.63% FCF yield [Certain]. The reverse DCF implies -8.8% year-1 revenue growth while the Phase 1 FID adds capacity, so the market prices decline against growth [Likely]. Mechanical base fair value is 86.40 [Certain]. Macro is context only: fixed-fee USD revenue on a US asset (macro overlay) [Likely].

## Decision
```json
{
  "ticker": "CQP",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "Irreplaceable fixed-fee LNG export capacity at a discount to peers and its own history, with margins normalising from a 2023 peak and an expansion just sanctioned.",
  "rationale": "Scorecard conviction 3: strong returns and a sound balance sheet, but margins are still normalising from the 2023 peak, leverage is only moderate and the Phase 1 build adds execution and funding risk. The discount to fair value is real but not wide, so no position.",
  "price_at_decision": 61.98,
  "price_date": "2026-12-24",
  "research_note": "research/CQP/2026-12-26.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year falls in ROCE, operating and FCF margin run from the 2023 peak (operating margin 52.1% in FY2023 [IS]) when marketing margins on spot LNG were exceptional; the last 12 months are rising (ROCE +4.1pp, operating margin +4.6pp [RA-T, IS-T]) and leverage fell to 2.96x [BS], so this is a cyclical normalisation with the balance sheet intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Execution and funding of the Phase 1 SPL expansion (FID 2026-11-30, lump-sum Bechtel EPC) lifting leverage and cutting FCF conversion while marketing margins keep normalising; moderately likely. Country risk is not adverse (macro overlay: context, USD fixed-fee asset).",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin TTM falls below 28% (contracted fee economics eroding beyond normalisation).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "FCF margin TTM falls below 18% (expansion capex or margin loss breaking cash generation).", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}},
    {"text": "Net debt/EBITDA rises above 4.0x as Phase 1 is funded.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 4.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 86.4, "basis": "Margins hold near TTM and the market credits the Phase 1 capacity, so the units reach the blended base fair value 86.40 [valuation], with P/E closing part of the gap to the 21.5x peer median [RA,P]."},
    "base": {"probability": 0.5, "target_price_12m": 66.04, "basis": "EV/EBITDA drifts to around its 9.8x 5-year median [RA] on TTM EBITDA, matching the EV/EBITDA base value 66.04 [valuation]; the DCF-driven 86.40 base is set aside as it assumes growth the margin normalisation does not yet show."},
    "bear": {"probability": 0.25, "target_price_12m": 45.23, "basis": "Marketing margins compress further and expansion capex lifts leverage towards FY2024's 3.79x [BS,IS], so the units fall to the DCF bear value 45.23 [valuation]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: even full valuation points leave the scorecard short of conviction 4, because the gap is moderate leverage, falling multi-year margins and expansion execution risk; a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
