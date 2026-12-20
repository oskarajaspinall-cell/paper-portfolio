# Evaluation: StoneCo Ltd. (STNE) — 2026-12-20
## Bear case
Management cut FY26 guidance on 2026-11-12 citing high rates, credit costs and retention investment, and withdrew 2027 targets [Certain]. Operating margin fell from 49.9% to 43.8% in twelve months and ROIC sits 7.5pp below its 2-year high of 34.9% [Certain]; the cause is partly cyclical (Selic 13.75%, flat) but merchant churn from product complexity and Pix pricing pressure may be structural [Likely]. Leverage rose from -0.02x to 1.82x net debt/EBITDA as the credit book grows, with Altman Z 1.08 and Piotroski F 4 [Certain]. FCF margin swung from -32.4% (FY2024) to 21.9% TTM, so the 32.20% FCF yield may be working-capital noise in a lending model [Likely]. The price is 32.4% below its 200-day average and fell about a third after the 2026-10-26 election result; the macro overlay sees residual fiscal and regulatory risk [Likely]. There is no mechanical fair value to anchor on [Certain].
## Bull case
Every multiple is below its own 5-year minimum: P/E 2.9x vs a 9.2x low and peers at 12.0x, P/B 0.9x vs peers 2.9x [Certain]. ROIC of 27.4% and ROCE of 35.2% remain high, and ROCE is at its 2-year high [Certain]. Shares outstanding fell 10.21% in a year, so buybacks below book are accretive if the credit book is sound [Likely]. TPV and newer credit cohorts improved on the Q3 call [Likely]. A Copom easing cycle would cut funding cost and cost of risk together and could re-rate the stock toward peers [Guessing]. The election shock looks largely priced, with the price down 49.9% in twelve months [Likely].
## Decision
```json
{
  "ticker": "STNE",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "StoneCo is optically very cheap on high reported returns, but a guidance cut, withdrawn 2027 targets, rising leverage and high-Selic credit costs make the earnings base too uncertain to own.",
  "rationale": "Deep discount to own history and peers is offset by falling margins, a cut outlook, a weak balance-sheet score, no computable fair value and a broken price trend. Brazil rates and credit losses could keep compressing earnings. Good but not compelling: AVOID.",
  "price_at_decision": 7.21,
  "price_date": "2026-12-18",
  "research_note": "research/STNE/2026-12-20.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin fell from 49.9% to 43.8% and ROIC is below its 2-year high; management tied the FY26 guidance cut to high rates, credit costs and retention investment (https://stockanalysis.com/stocks/stne/transcripts/731641-q3-2026/), a rate-cycle and investment reset with ROCE still rising, though churn from product complexity adds a structural element [Likely].",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Credit losses on the SME credit book with the Selic held at 13.75% keep compressing margins and force provisions that undo the buyback math. This is the adverse Brazil country risk (rates and fiscal/political risk per the macro overlay), so country risk is the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 20%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "Operating margin (TTM) falls below 38%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 38}},
    {"text": "Net debt/EBITDA rises above 3.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
    {"text": "FCF margin (TTM) turns negative", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 9.6, "basis": "Copom easing lowers funding and cost of risk and P/B returns to its 5y minimum of 1.2x [RA] (macro overlay macro_bull); fair value is [data unavailable], so this is set from own-history P/B."},
    "base": {"probability": 0.45, "target_price_12m": 7.5, "basis": "P/B holds near 0.9x [RA] while buybacks (shares -10.21% YoY [ST]) add modestly against a reduced FY26 outlook (Q3 transcript)."},
    "bear": {"probability": 0.30, "target_price_12m": 5.0, "basis": "Higher-for-longer Selic and rising credit losses push operating margin further below 43.8% [IS-T] and P/B well below book; probability raised by the macro overlay's small tilt toward bear (research/STNE/2026-12-20-macro.md)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: every multiple is already below its 5y minimum; the obstacle is the cut guidance, withdrawn 2027 targets and credit-cost path, and fair value is [data unavailable]."
}
```
