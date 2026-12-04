# Evaluation: Commerce Bancshares (CBSH) — 2026-12-04
## Bear case
The dip has no identified cause: no earnings reaction, no filing, only a buyback, a dividend and an investor meeting [Certain]; an unexplained fall is not an overreaction we can underwrite [Likely]. Returns are drifting: ROE 15.1% TTM vs 16.0% in FY2025 and 17.8% at the FY2023 peak, net margin 31.4% vs 33.1% [Certain]. Net interest income growth is acquisition-driven (FineMark), not organic, and shares are up 2.07% YoY despite the buyback [Certain]. The stock is cheap only against its own history; on P/E and P/B it is dearer than regional-bank peers [Certain]. The fair value is flagged unreliable (methods disagree 3.8x) [Certain]. The Direction change line (FCF margin 11.2% to 67.3%) is bank cash-flow timing noise, so it neither helps nor threatens the thesis, and the 17.78% FCF yield is not real evidence [Likely]. The price sits below its 200-day average, so there is no trend support [Certain].
## Bull case
A high-quality, conservative regional bank: ROE still 15.1% TTM and above 15% in each of the last five fiscal years [Certain], credit quality described as excellent with no new risk factors in the 10-Q [Certain], beta 0.60 [Certain]. The P/E of 12.3x and P/B of 1.7x sit below their own 5-year minimums [Certain], and the reverse DCF implies -3.4% year-1 revenue growth, undemanding if ROE holds near 15% [Likely]. The board reauthorised the buyback on 2026-11-03 [Certain]. The P/B + ROE and FCFE methods (61.30 and 64.53) agree well above the price [Certain]; only the dividend model is the outlier [Likely]. Q3 EPS rose year on year [Certain]. RSI of 26.7 suggests technical selling rather than news [Guessing].
## Decision
```json
{
  "ticker": "CBSH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds none of ROE, operating margin or FCF margin falling over 1 or 3 years. The ROE and net margin drift from the FY2023 peak comes with credit quality described as excellent and unchanged risk factors in the Q3 10-Q (https://www.sec.gov/Archives/edgar/data/22356/000002235626000213/cbsh-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Returns keep drifting lower: organic net interest income is flat (growth is acquisition-driven per the 10-Q) and acquisition share issuance outpaces the buyback, so ROE slides toward the low teens and the own-history discount is a de-rating rather than an opportunity. Macro is context only (domestic USD bank, no adverse country risk).",
    "veto": null
  },
  "thesis": "A high-ROE, conservatively run regional bank trading below its own 5-year multiple range, but with drifting returns, an unexplained fall and no discount to peers.",
  "rationale": "The fall has no company-specific cause we can find, so it is neither confirmed overreaction nor a removed obstacle. Quality is good but drifting, the stock is not cheap versus peers, fair value is flagged unreliable and the price is below its 200-day average. The scorecard gives 3; good but not compelling is an AVOID.",
  "price_at_decision": 48.48,
  "price_date": "2026-12-03",
  "research_note": "research/CBSH/2026-12-04.md",
  "triggers": [
    {"text": "ROE (TTM, statistics page) falls below 12%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net (profit) margin TTM falls below 26%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 26}},
    {"text": "Shares outstanding growth stays above 4% YoY without a new acquisition", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 4}},
    {"text": "Annualised net charge-offs in a quarterly release exceed 0.60% of average loans, or nonaccrual loans more than double in two consecutive quarters"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 62.37, "basis": "ROE holds near 15% and P/B recovers toward its 5y minimum of 1.9x [RA], reaching the fact sheet's base fair value (P/B + ROE 61.30, FCFE 64.53)."},
    "base": {"probability": 0.5, "target_price_12m": 55.0, "basis": "ROE stays around 15.1% TTM [RA] and the P/E partly re-rates toward its 5y minimum of 13.0x [RA], in line with the FCFE bear value of 55.00; below the unreliable base fair value because peers trade at 1.3x book [P]."},
    "bear": {"probability": 0.25, "target_price_12m": 44.75, "basis": "ROE keeps drifting from 15.1% [RA] with acquisition-driven NII (10-Q) and the stock converges toward peer P/B of 1.3x [P], back to its 52-week low of 44.75 [HI]."}
  },
  "entry_price": 44.75,
  "entry_basis": "Base fair value less 15% (62.37 x 0.85) is already above the price and the fair value is flagged unreliable, so price alone is not the main obstacle; a return to the 52-week low of 44.75 [HI] is the level at which the same evidence would be re-examined.",
  "replaces": null,
  "replacement_reason": null
}
```
