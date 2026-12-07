# Evaluation: PagSeguro Digital Ltd. (PAGS) — 2026-12-07
## Bear case
PagBank is now mostly a Brazilian bank, but the screen reads it as a software company. ROIC of 41.1% and net debt/EBITDA of -0.09x are distorted by deposit funding. ROE of 14.5% is the honest gauge, and it is mediocre against a Selic of 13.75% [Likely]. Net margin has been flat for five years [Certain]. FCF swung from -24.8% to 33.0% of revenue on credit-book timing, so the FCF yield of 41.40% is not a cash yield the company can rely on [Likely]. Q3 cut gross profit growth guidance on elevated rates [Likely]. ROCE fell to 22.0% from 25.4% a year earlier, and FCF margin is 7.0pp below its 2-year high. Both are consistent with funding costs eating the spread rather than a one-off [Likely]. The real slid sharply in a month, which cuts USD value (macro overlay) [Certain]. The fair value is flagged unreliable [Certain]. Short interest rose 29.8% [Certain].

## Bull case
The price assumes decline, yet the business keeps compounding [Likely]. P/E is 5.3x, below its 5y minimum of 5.7x and well under the peer median of 11.4x. P/B is 0.7x against a peer median of 2.8x [Certain]. Operating margin of 37.6% and ROIC are both up over the last year and over three years [Certain]. Buybacks cut the share count by 6.89% in a year, and a dividend was added [Certain]. Q3 net income still grew, and EPS and credit growth targets were unchanged [Likely]. Selic is edging down. Faster cuts would lower funding costs and compress the Brazil discount, re-rating a multiple that sits at the bottom of its own history [Guessing]. Even a return to the 5y minimum P/E gives a gain without any growth [Likely].

## Decision
```json
{
  "ticker": "PAGS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin are all up over 1y and 3y on the rolling table [RA-T, IS-T, CF-T]. ROCE is falling, and FCF margin is 7.0pp below its 2-year high. Guidance was cut on elevated rates (Q3 transcript).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brazil country risk is the key risk. The Selic is still 13.75% and the real slid sharply in a month (macro overlay). That raises the funding cost of a deposit-funded credit book, which already drove the Q3 gross profit guidance cut, and it cuts the USD value of BRL earnings.",
    "veto": {"code": "data_conflict", "reason": "The scorecard reads PAGS as Software-Infrastructure. Its ROIC (41.1%), net debt/EBITDA and FCF (-24.8% to 33.0% margin swings) are distorted by a bank balance sheet, and ROE of 14.5% is the honest return. The fact sheet flags the mechanical fair value unreliable (methods disagree 5.2x), so the quality and valuation points overstate the case."}
  },
  "thesis": "A cheap Brazilian digital bank whose real return (ROE 14.5%) only modestly exceeds a 13.75% Selic, with funding-cost pressure already cutting guidance.",
  "rationale": "The multiples are at the bottom of their history, but the scorecard's quality and fair-value inputs are distorted by bank accounting and an unreliable fair value. Brazil rates and the real are actively adverse. The cheapness is largely deserved until funding costs ease, so this is good but not compelling: AVOID.",
  "price_at_decision": 7.86,
  "price_date": "2026-12-04",
  "research_note": "research/PAGS/2026-12-07.md",
  "triggers": [
    {"text": "TTM ROE falls below 10%: funding costs are consuming the franchise", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "TTM operating margin falls below 30%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM gross margin falls below 45%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 45}},
    {"text": "Management cuts EPS or credit growth targets, not just gross profit guidance (text: next results release)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 12.55, "basis": "Faster Selic cuts lift gross profit back to guidance, and the price reaches the EV/Revenue base fair value of 12.55 [fact sheet fair value table], in line with the macro overlay's bull path."},
    "base": {"probability": 0.45, "target_price_12m": 8.45, "basis": "Earnings hold and P/E recovers only to its 5y minimum of 5.7x on TTM EPS [RA]; the unreliable DCF fair value is given no weight."},
    "bear": {"probability": 0.30, "target_price_12m": 6.0, "basis": "Funding costs keep squeezing gross profit (Q3 guidance cut, transcript) and the real weakens further. The bear probability is tilted up by a small amount per the macro overlay's macro_tilt (research/PAGS/2026-12-07-macro.md)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades below its 5y minimum multiples. What would change the decision is evidence that funding costs are easing (Selic cuts flowing through to gross profit) and a return gauge fit for a bank. A lower price alone would not.",
  "replaces": null,
  "replacement_reason": null
}
```
