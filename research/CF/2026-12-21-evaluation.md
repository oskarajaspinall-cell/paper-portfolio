# Evaluation: CF Industries Holdings (CF) — 2026-12-21
## Bear case
TTM earnings sit near a cyclical top: ROIC 26.4% and operating margin 38.5% are the 2-year highs, against a FY2024 trough of 15.4% and 29.1% [Certain]. The low P/E (7.7x) and EV/EBITDA (4.2x) are what a peak looks like, and the reverse DCF already prices a -16.8% revenue year, which a nitrogen price fall or a gas cost spike could deliver [Likely]. The FCF margin is 4.2pp below its 2-year high and down 10.6pp over five years, with FCF conversion at 95.4% from 257.3%: capex on Blue Point and the Faustina purchase absorb cash before they earn [Likely]. P/B 2.8x is above its 5y max, so there is no asset floor [Certain]. The price is 9.2% below its 200-day average with 3-month momentum of -14.7%, so the market is already leaning toward the down-cycle [Certain]. Macro is context only and no country risk applies (overlay) [Certain].
## Bull case
CF is the low-cost North American ammonia producer, nearly unlevered (net debt/EBITDA 0.21x), Piotroski 7 [Certain]. The last 12 months reverse the five-year ROCE fall (16.6% to 20.8%), so the fiscal-year decline reflects the FY2022 spike unwinding, not erosion [Likely]. The FCF margin dip is investment (Blue Point One construction from August 2026), not lost pricing [Likely]. At a 13.06% FCF yield, with shares down 7.59% YoY from buybacks, holders are paid to wait out the cycle [Certain]. Q3 2026 ran ammonia utilisation at 97% and management sees constructive nitrogen markets into 2027 (Q3 transcript headline) [Likely]. Even the mechanical bear fair value (113.45) sits above the price, and the base (191.01) is far above it [Certain]. P/E and EV/EBITDA trade low in their 5y ranges and below peers (14.6x, 7.1x) [Certain].
## Decision
```json
{
  "ticker": "CF",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "The lowest-cost North American ammonia producer, nearly unlevered with a 13.06% FCF yield, trades low in its own multiple ranges and below peers while the price implies a revenue fall that Q3 results do not show.",
  "rationale": "Same evidence as the 2026-12-12 BUY: cost-curve moat, net cash-like balance sheet, deep earnings discount; the risk is a cyclical earnings reversion the price already partly discounts. The position was bought on 2026-12-14 at its 7% target, so no ADD is needed; HOLD.",
  "price_at_decision": 108.95,
  "price_date": "2026-12-18",
  "research_note": "research/CF/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only the 3-year changes fall (ROIC -3.7pp, operating margin -1.2pp, FCF margin -5.3pp [RA-T, IS-T, CF-T]), measured from the post-2022 cyclical high; the last 12 months rose (ROIC +7.3pp, operating margin +6.6pp) and the FCF margin gap is Blue Point capex (note section 5, sec.gov 10-Q), with net debt/EBITDA at 0.21x.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A nitrogen price fall or US gas cost spike drives earnings back toward the FY2024 trough (ROIC 15.4%, operating margin 29.1%) while Blue Point and Faustina capex hold FCF down. The reverse DCF already prices a -16.8% revenue year, which limits the damage. No country risk applies (overlay: USD reporter).",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 15%, under the FY2024 trough, showing the cost advantage is eroding.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM operating margin falls below 29%, the FY2024 trough.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 29}},
    {"text": "TTM FCF margin falls below 20% as capex outruns cash generation.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}},
    {"text": "Net debt/EBITDA (ratios page) rises above 1.5x as capex or M&A is debt-funded."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 191.01, "basis": "Nitrogen stays constructive into 2027 (Q3 transcript headline) and the through-cycle DCF's view of mid-cycle cash is accepted: the base blended fair value [IS,BS,CF,RA]."},
    "base": {"probability": 0.45, "target_price_12m": 140.42, "basis": "Earnings ease from the 2-year high but EV/EBITDA moves back toward its 5y median 5.7x [RA]: the EV/EBITDA base fair value."},
    "bear": {"probability": 0.30, "target_price_12m": 76.39, "basis": "Earnings revert to the FY2024 trough (operating margin 29.1% [IS]) and the multiple stays low: the EV/EBITDA bear fair value."}
  },
  "entry_price": null,
  "entry_basis": "Not applicable: the holding is already at conviction 4 at today's price, so no lower entry level is needed; price is not the obstacle.",
  "replaces": null,
  "replacement_reason": null
}
```
