# Evaluation: Giant Biogene Holding Co., Ltd. (HKG:2367) — 2026-12-13
## Bear case
Profitability is eroding, not resetting [Certain]: operating margin fell from 42.1% to 31.7% in 12 months and from 58.7% in FY2021; gross margin slid every year from 87.2% to 79.1%; ROCE fell from 27.8% to 17.8% and ROIC from 27.7% to 25.1% [Certain]. No guided reset or one-off is on record to explain it, and the rival false-advertising dispute suggests the collagen brand moat is contested [Likely]. The price, down 48.7% over 12 months and 29.2% below its 200-day average, is in a downtrend with no turn [Certain]. Multiples below their 5-year minimum may be a value trap: the mechanical fair value is flagged unreliable because it extrapolates margins the business no longer earns [Likely]. Shares rose 4.18% YoY (dilution) [Certain]. China country risk (regulation, consumer demand) is unverified but real [Guessing].
## Bull case
Still a high-return, net-cash business: ROIC 25.1%, net debt/EBITDA -4.18x, Altman Z 28.96 [Certain]. FCF margin rose to 30.8% from 24.1% with FCF conversion 98.0%, giving a 9.59% FCF yield [Certain]. P/E 10.2x and EV/EBITDA 5.4x sit below their 5-year minimums and far below the peer median [Certain]. The reverse DCF already prices revenue falling 7.4% in year 1, so stabilising margins alone could re-rate the shares toward the 5-year minimum P/E of 16.6x [Likely]. Insiders own 55.28%, aligning interests [Certain]. The yuan is stable, so no translation drag (macro overlay) [Certain].
## Decision
```json
{
  "ticker": "HKG:2367",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "Operating margin -10.4pp and ROCE -10.0pp in 12 months [IS-T, RA-T], gross margin down every fiscal year 87.2% -> 79.1% [IS], alongside a rival false-advertising dispute (fact-sheet headline 2025-06-12); no guided reset or one-off is documented, so the evidence points to competitive pressure on the brand rather than a temporary dip.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Continued competitive margin erosion in China skincare (operating margin already down 10.4pp in a year) turns a cheap multiple into a value trap; likely while no stabilisation is shown. China country risk is not the key risk: the overlay finds the yuan stable and no verified policy or regulatory event, so it stays background.",
    "veto": null
  },
  "thesis": "A net-cash, high-return collagen skincare franchise priced below its 5-year minimum multiples, but with margins falling for structural, competitive reasons.",
  "rationale": "Cheap on every multiple with strong FCF and net cash, but the 12-month collapse in operating margin and ROCE has no documented temporary cause, the brand looks contested and the price is in a downtrend. Good but not compelling: AVOID until margins stabilise.",
  "price_at_decision": 18.58,
  "price_date": "2026-12-11",
  "research_note": "research/HKG-2367/2026-12-13.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "Gross margin (TTM) falls below 75%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 75}},
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Next results (est. 2027-03-19) show operating margin stabilising or rising year on year: would argue the decline was temporary and could lift conviction"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 30, "basis": "Margins stabilise at the next results and P/E re-rates to its 5-year minimum 16.6x [RA] on TTM earnings; below the unreliable mechanical bear fair value 28.62 is not used as it assumes historical margins."},
    "base": {"probability": 0.45, "target_price_12m": 20, "basis": "P/E stays near 10.2x [RA] as erosion slows but does not reverse, with the 9.59% FCF yield [ST] supporting the price; well below the mechanical base 38.07, which the fact sheet flags unreliable."},
    "bear": {"probability": 0.35, "target_price_12m": 14, "basis": "Operating margin keeps falling as in the last 12 months (42.1% -> 31.7% [IS-T]) and earnings shrink at an unchanged multiple, in line with the reverse DCF's -7.4% revenue path."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades below its 5-year minimum multiples; the block is structural margin erosion, so a lower price would not change the decision until results show margins stabilising.",
  "replaces": null,
  "replacement_reason": null
}
```
