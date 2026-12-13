# Evaluation: AJ Bell plc (LON:AJB) — 2026-12-13
## Bear case
The price already pays for growth: the reverse DCF implies 10.0% year-1 revenue growth, and the base fair value of 600.07 GBX sits below the 619.50 close [Certain]. P/E 18.7x is +20% above the peer median and P/B 10.2x is above its 5y maximum [Certain]. Valuation support comes from trend strength (+9.2% above the 200-day, 12-month +28.6%, RSI 67.6), so a slowdown in flows would bring a de-rating, not just slower earnings [Likely]. FY2027 guidance funds around £15m of extra investment with an underlying PBT margin of 41%-42%, below FY2026's 43.1%, and the pension fee cut shows price competition in UK platforms [Likely]. The Direction change line: FCF margin is 3.4pp below its 2024 high of 35.3%; that looks like working-capital timing rather than structural erosion, since it rose +5.0pp year on year [Likely]. Earnings are geared to UK markets and cash rates [Likely].
## Bull case
A capital-light compounder: ROIC 49.1% (from 31.7% in FY2022), ROE 58.1%, operating margin 41.7%, up 6.0pp over five years [Certain]. FY2026 was a record: revenue up 20%, underlying PBT up 18%, D2C customer additions 140,000 (transcript) [Likely]. Switching costs and brand on an adviser and D2C platform make the returns durable [Likely]. The share count fell 2.46% YoY and the dividend rose; FCF yield is 5.01% [Certain]. P/E sits at 31% of its own 5y range, below its 20.8x median, despite returns at a 5y high [Certain]. Guidance keeps margins broadly intact while investing for growth [Likely]. The DCF (best method) gives 678.07 GBX [Certain].
## Decision
```json
{
  "ticker": "LON:AJB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC rose +3.9pp, operating margin flat and FCF margin +5.0pp over the last year [RA-T, IS-T, CF-T]; FCF margin is below its 2024 high on working-capital timing, not a fall in the last year.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A slowdown in UK platform flows or fee competition (pension fee cut) while the stock trades above base fair value on trend strength would de-rate the P/E; FY2027 investment of around £15m keeps the margin guide at 41%-42%. Macro overlay is context only (UK home market, SONIA stable), so country risk is not the key risk.",
    "veto": null
  },
  "thesis": "A high-return, capital-light UK investment platform growing customers at a record pace, but priced at roughly its base fair value with growth already implied.",
  "rationale": "Excellent and improving quality, but the price sits above the base fair value and the reverse DCF already implies 10.0% growth; the scorecard lands below the buy bar. Good but not compelling: AVOID, watch the entry price.",
  "price_at_decision": 619.50,
  "price_date": "2026-12-11",
  "research_note": "research/LON-AJB/2026-12-13.md",
  "triggers": [
    {"text": "ROIC TTM falls below 35% (ratios page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 35}},
    {"text": "Operating margin TTM falls below 37% (income statement).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 37}},
    {"text": "FCF margin TTM falls below 25% (cash-flow statement).", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Share count rises year on year (shares change YoY above 0%).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 943.26, "basis": "Record customer growth continues and the margin holds near 43.1%, reaching the mechanical bull fair value of 943.26 [IS,RA,ST]."},
    "base": {"probability": 0.5, "target_price_12m": 678.07, "basis": "FY2027 guidance (41%-42% PBT margin, transcript) is met and the price tracks the DCF best-method value of 678.07; above the 600.07 blend because the P/E leg uses own-history multiples below today's returns [IS,RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 438.47, "basis": "Flows slow and fee competition (pension fee cut, MoneyWeek headline [OV]) de-rates the P/E toward its 5y low of 16.6x, near the mechanical bear fair value of 438.47 [RA]."}
  },
  "entry_price": 510.06,
  "entry_basis": "valuation file: base 600.07 x 0.85.",
  "replaces": null,
  "replacement_reason": null
}
```
