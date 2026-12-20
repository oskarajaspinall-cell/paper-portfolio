# Evaluation: Hypera S.A. (HYPE3) — 2026-12-20
## Bear case
Returns have stepped down for structural reasons the TTM rebound may only mask: gross margin fell from 64.0% to 61.2% and operating margin TTM of 28.1% is still below the FY2021 33.0% [Certain], consistent with generic competition and regulated Brazilian drug pricing [Guessing]. The 3-year ROIC and operating-margin direction is still falling, and FCF margin is 5.0pp below its 2-year high [Certain]. Shareholders were diluted 6.48% by the capital increase that cut net debt [Certain]; Altman Z is 1.73 [Certain] with the Selic at 13.75% [Certain], so the balance sheet is not a fortress. EV/EBITDA of 7.7x is above peers [Certain]. The fair value is indicative only: DCF and P/E methods diverge and the bear case is 16.46 BRL [Certain]. The macro overlay could not verify BRL or CMED price-cap news, so a regulatory shock is unpriced rather than ruled out [Likely].
## Bull case
The price implies -10.5% year-1 revenue growth [Certain], yet Q3 revenue grew and sell-out beat the market on Semavy and new launches [Likely] (Q3 2026 transcript, fact sheet [OV]). FY2024-25 looks like a trough, not a broken model: ROIC rebounded from 5.9% to 12.6% and operating margin from 16.6% to 28.1% in a year [Certain], with Piotroski F of 8 [Certain]. Cash generation is exceptional: FCF yield 15.15%, P/FCF 6.6x, FCF/NI 132.8% [Certain]. Net debt/EBITDA halved from 4.03x to 2.12x and capex is guided down [Likely], so FCF can go to deleveraging and returns. P/E of 8.4x sits below its 5y minimum and 32% below peers [Certain]; a partial re-rating toward the 13.4x median is enough for a large gain. Insiders own 26.05% [Certain]. Beta is 0.09 [Certain]: returns are stock-specific.
## Decision
```json
{
 "ticker": "BVMF:HYPE3",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC and operating margin fell over 3 years to an FY2024-25 trough but recovered sharply in the last 12 months (ROIC 5.9% to 12.6%, operating margin 16.6% to 28.1%) [RA-T, IS-T]; the FCF margin dip is from a peak and FCF/NI stays 132.8% [CF-T]. Q1-Q3 2026 transcripts describe inventory reductions, deleveraging and sell-out ahead of the market (/quote/bvmf/HYPE3/transcripts/658689-q3-2026/).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "The margin recovery fails: generic competition or a CMED drug-price adjustment pushes operating margin back toward the FY2025 trough while leverage (Altman Z 1.73, Selic 13.75%) limits flexibility. Brazil country risk is part of this key risk via regulated pricing, but the overlay found no evidenced adverse change (context weight).",
  "veto": null
 },
 "thesis": "A cash-generative Brazilian branded pharma at a trough multiple whose margins and returns are recovering after the FY2024-25 reset.",
 "rationale": "Cheap and cash-generative, with valuation already scoring the maximum, but returns are only mid-level, the 3-year direction is still falling, leverage is moderate and the moat narrow. The scorecard lands at 3, below the buy bar; good but not compelling is an AVOID (owner rule: high conviction only).",
 "price_at_decision": 22.60,
 "price_date": "2026-12-18",
 "research_note": "research/BVMF-HYPE3/2026-12-20.md",
 "triggers": [
  {"text": "Operating margin TTM falls below 22%, back to the FY2025 trough.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
  {"text": "ROIC TTM falls below 9%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 9}},
  {"text": "Net debt / EBITDA rises above 3.0x, reversing the deleveraging.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
  {"text": "FCF margin TTM falls below 20%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 45.88, "basis": "Margins hold at TTM levels and the DCF base of 45.88 BRL [IS,CF,RA] is reached as the market stops pricing the -10.5% growth the reverse DCF implies."},
  "base": {"probability": 0.5, "target_price_12m": 30.0, "basis": "P/E re-rates partly from 8.4x toward its 5y median 13.4x [RA] (about 11x on TTM EPS), below the P/E-method base of 36.09 BRL because dilution and Brazil risk cap the re-rating."},
  "bear": {"probability": 0.25, "target_price_12m": 16.46, "basis": "Margin recovery reverses toward FY2025 levels (operating margin 22.7% [IS]) and the price falls to the mechanical bear fair value of 16.46 BRL."}
 },
 "entry_price": null,
 "entry_basis": "Price is not the obstacle: valuation already earns its maximum points on the scorecard (P/E below its 5y minimum [RA], FCF yield 15.15% [ST]); conviction 4 needs higher sustained ROIC, a stable 3-year direction or lower leverage, so a lower price would not change the decision.",
 "replaces": null,
 "replacement_reason": null
}
```
