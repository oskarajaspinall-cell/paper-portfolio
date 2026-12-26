# Evaluation: Cathay General Bancorp (CATY) — 2026-12-26
## Bear case
Commercial real estate is 37% of loans [company-reported] (https://www.sec.gov/Archives/edgar/data/861842/000143774926035607/caty20260930_10q.htm), and the Q3 call cited elevated charge-offs in three credits [Certain]. The macro overlay tilts toward bear: the HY spread widened +0.82pp over ~3m and real yields rose, the chain that feeds CRE stress into provisions [Certain]. ROE of 12.2% TTM sits below the 14.7% FY2022 peak and the 5y trend is falling [Certain]. The stock is 7.8% below its 200-day average and 10.6% below its 50-day, with no headline explaining the fall, so the market may know about credit before we do [Guessing]. FCF margin is 11.8pp below its 2-year high; for a bank this is working-capital noise in loans and securities flows, not a structural break, but it removes FCF as a support [Likely]. The fair value is flagged unreliable (methods disagree 3.4x) [Certain]. P/E at 10.0x is level with peers, so there is no clear discount [Certain].
## Bull case
P/B of 1.2x sits at 23% of its 5y range and in line with peers while ROE has recovered from 10.2% in FY2024 to 12.2% TTM [Certain]. The Q3 call reported record net interest income, NIM expansion and raised loan and deposit growth guidance [Certain]. A Q3 efficiency ratio of 40.60% [company-reported] (https://www.sec.gov/Archives/edgar/data/861842/000143774926035607/caty20260930_10q.htm) is a genuine cost edge in a niche Chinese-American franchise [Likely]. Shares are down 4.25% YoY and the buyback was raised after regulatory approval in November, which at roughly book value is accretive [Certain]. FCF yield is 12.94% and the reverse DCF implies -6.0% revenue growth, an undemanding bar [Certain]. If charge-offs stay confined to the three credits, P/B can drift back toward its 5y high of 1.4x [Likely].
## Decision
```json
{
  "ticker": "CATY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A cost-efficient niche regional bank at about book value with recovering ROE and active buybacks, but CRE credit risk and a falling share price leave no clear edge over peers.",
  "rationale": "Quality is adequate (ROE 12.2%) and capital return is real, but valuation sits in line with peers on P/E and P/B, the stock is below its 200-day average, and CRE charge-offs plus wider spreads tilt risk to the downside. Good but not compelling: AVOID.",
  "price_at_decision": 54.51,
  "price_date": "2026-12-24",
  "research_note": "research/CATY/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1y or 3y; ROE has recovered from 10.2% in FY2024 to 12.2% TTM [RA], and the Q3 2026 call reported record net interest income and NIM expansion (https://stockanalysis.com/stocks/caty/transcripts/712910-q3-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "CRE credit: charge-offs spreading beyond the three identified credits in a 37% CRE book [company-reported] would push provisions up and ROE toward 10%, de-rating P/B below 1.1x. Plausible given wider HY spreads and higher real yields (macro overlay), not yet evidenced. No adverse country risk: USD home market, no material foreign revenue.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (statistics page) falls below 10% TTM", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Shares outstanding stop shrinking (buyback halted): shares change YoY above 0%", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}},
    {"text": "Allowance for loan losses (10-Q) rises above 1.30% of loans, or CRE charge-offs spread beyond the three credits identified on the Q3 2026 call"},
    {"text": "Efficiency ratio (earnings release) rises above 48% for two consecutive quarters"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 63.6, "basis": "Charge-offs stay confined to three credits and P/B re-rates from 1.2x to its 5y high of 1.4x [RA], the macro overlay's bull path; set from P/B, not the unreliable blend."},
    "base": {"probability": 0.5, "target_price_12m": 56.7, "basis": "P/E returns to its 5y median of 10.4x [RA] on flat TTM earnings with ROE near 12.2% [RA]; below the P/B + ROE base of 63.13 because the fair value is flagged unreliable and the overlay tilts small toward bear."},
    "bear": {"probability": 0.3, "target_price_12m": 49.97, "basis": "CRE stress broadens with spreads (macro overlay bear) and P/B falls to its 5y low of 1.1x [RA]; bear probability raised for the overlay's small bear tilt."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
