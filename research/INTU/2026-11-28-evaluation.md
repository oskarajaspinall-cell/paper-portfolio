# Evaluation: Intuit Inc. (INTU) — 2026-11-28
## Bear case
The market is pricing a structural break: the reverse DCF implies -6.3% revenue growth in year 1 and the stock is down 56.8% over 12 months, 21.0% below its 200-day average [Certain]. The 10-Q adds risk language on free and low-cost offerings, government-provided filing and customer retention, which is where AI agents would bite TurboTax first [Certain]. A headline reports a lowered revenue forecast and the Mailchimp sale; the cut is unverified against a primary source [Guessing]. Senior departures, including TurboTax's chief product officer and QuickBooks' general manager, weaken execution just as the playbook needs changing [Likely]. Trailing margins look backward: if unit volumes erode, high-margin consumer revenue can fall faster than costs [Guessing]. The fair value is flagged unreliable and its bear case sits just below the price, so it offers little floor [Certain]. Nothing in the trailing data is falling, so there is no Direction change [Certain].

## Bull case
The business is getting better, not worse: TTM ROIC 22.7%, operating margin 29.8% and FCF margin 41.3%, all at 2-year highs and up year on year [Certain]. Net debt/EBITDA is 0.33x and buybacks cut the share count 3.10% YoY [Certain]. At 15.5x P/E and 7.9x P/FCF the stock sits below its own 5-year minimum on every multiple and well below the peer median 23.3x P/E, a 12.63% FCF yield [Certain]. The Mailchimp sale brings about $3.31 billion of cash [company-reported] and focuses the group on tax and small-business accounting, where tax and ledger data plus switching costs form a real moat [Likely]. Macro is context only per the overlay [Certain]. If revenue merely holds flat rather than shrinking, the multiple has ample room to recover toward its own history [Likely].

## Decision
```json
{
  "ticker": "INTU",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no falling ROIC, operating margin or FCF margin: all four rolling-12-month metrics are rising and at 2-year highs [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "AI agents and free/government tax filing erode TurboTax and QuickBooks unit volumes, confirmed by a revenue decline in reported results; the 10-Q added this risk language and a headline reports a lowered revenue forecast (unverified).",
    "veto": null
  },
  "thesis": "A low-debt financial-software franchise with ROIC, operating and FCF margins at 2-year highs trades below its own 5-year minimum multiples at a 12.63% FCF yield, pricing a revenue decline its results do not yet show.",
  "rationale": "Fundamentals are still improving and the price sits below every own-history multiple, but AI disruption, executive departures and a reported guidance cut make the revenue path uncertain. The same evidence as the 2026-11-23 HOLD; no new results since. Keep the position at its size; no ADD while the revenue question is open.",
  "price_at_decision": 271.94,
  "price_date": "2026-11-27",
  "research_note": "research/INTU/2026-11-28.md",
  "triggers": [
    {"text": "TTM ROIC falls below 16%, giving up most of the rise from 18.7% a year earlier to 22.7%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 16}},
    {"text": "TTM FCF margin falls below 35%, showing the cash engine weakening.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 35}},
    {"text": "TTM operating margin falls below 25%, showing pricing or volume pressure in tax and accounting.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "A company filing or release reports a year-on-year decline in Consumer (TurboTax) revenue or guides full-year revenue below the prior year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 410, "basis": "Revenue holds and P/E re-rates toward the peer median 23.3x [RA, P:ADBE, P:CRM, P:ADP, P:NOW] on TTM earnings, still far below the 5y median 60.1x and below the unreliable base fair value 614.32."},
    "base": {"probability": 0.45, "target_price_12m": 330, "basis": "Results stay solid but the AI debate persists; P/E returns only to its 5y minimum 18.9x [RA] on TTM earnings, a level the fact sheet's flagged-unreliable base fair value far exceeds."},
    "bear": {"probability": 0.30, "target_price_12m": 236, "basis": "The reported revenue-forecast cut and new 10-Q competition language prove the start of volume erosion; price settles near the DCF bear 236.03 [IS, CF, RA]."}
  },
  "entry_price": null,
  "entry_basis": "Already a conviction-4 holding; the base fair value less 15% sits above the price, and the obstacle to an ADD is the unresolved revenue/AI question, not price."
}
```
