# Evaluation: Commerce Bancshares, Inc. (CBSH) — 2026-12-20
## Bear case
The fall is unexplained: 3-month momentum is -17.0% against SPY at -4.5%, with no earnings reaction and no company-specific headline, so something the market sees may not yet be in the filings [Guessing]. ROE has slid from 17.8% (FY2023) to 15.1% TTM and net margin to 31.4% from 33.1%, while bolt-on M&A (FineMark, Nolan) adds integration and credit risk and lifted shares 2.07% YoY [Certain]. Short interest rose 15.8% on the month [Certain]. The fair value is flagged unreliable (methods disagree 3.8x), so the apparent discount is soft [Certain]. The FCF margin jump to 67.3% TTM (the Direction change) is bank cash-flow timing, not an operating gain, and should not be read as improvement [Likely]. On P/B (1.6x) and P/E (11.4x) it still trades above the peer medians of 1.2x and 10.0x [Certain]. The price sits 12.7% below its 200-day average, so there is no trend support [Certain].
## Bull case
A high-return franchise (ROE 15.1% TTM, flat over five years) now trades at 11.4x earnings, below its own 5y minimum of 13.0x, and 1.6x book versus a 5y minimum of 1.9x [Certain]. Q3 EPS rose to $1.08 from $1.01 a year earlier, in line with consensus, and the 10-Q flags no material risk-factor changes, so the business case is intact [Certain]. The board reauthorised the buyback and pays a stock-plus-cash dividend; FCF conversion was 104.6% in FY2025 [Certain]. Beta is 0.60 and the stock's specific fall coincides with wider credit pressure (HY spread +1.01 over 3m), which looks like an overreaction [Likely]. P/B + ROE and FCFE both value it around the low 60s [Certain]. RSI at 20.2 marks a washed-out price [Certain].
## Decision
```json
{
  "ticker": "CBSH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE Midwest deposit franchise de-rated below its own 5-year multiples, but the fall is unexplained and the fair value unreliable.",
  "rationale": "Cheap against its own history with intact Q3 results, but M&A adds credit risk, the fall lacks a verified cause and the fair value is unreliable; the scorecard keeps it below the buy bar, so no position.",
  "price_at_decision": 45.15,
  "price_date": "2026-12-18",
  "research_note": "research/CBSH/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; the gentle ROE slide from the FY2023 peak follows the FineMark acquisition enlarging equity while Q3 EPS rose y/y (https://www.sec.gov/Archives/edgar/data/22356/000002235626000213/cbsh-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit deterioration or integration slippage in the acquired FineMark book eroding ROE toward 12%; the unexplained price fall may be an early market signal of it.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (statistics page) falls below 12% TTM", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Profit margin (statistics page) falls below 27% TTM", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 27}},
    {"text": "Shares change YoY above 4% without matching acquisitions", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 4}},
    {"text": "10-Q provision for credit losses rises for two consecutive quarters, led by the FineMark book"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 62.05, "basis": "P/B + ROE method base value [IS,BS,RA] as ROE holds near 15.1% and the multiple recovers toward its 5y range [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 51.5, "basis": "P/E re-rates to its 5y minimum of 13.0x [RA] on TTM earnings, results steady per the Q3 release."},
    "bear": {"probability": 0.25, "target_price_12m": 39.6, "basis": "P/E compresses to the peer median 10.0x [RA,P:UMBF,P:BOKF,P:WTFC,P:CFR] if credit costs in the acquired book rise."}
  },
  "entry_price": 40.0,
  "entry_basis": "P/E near the peer median of 10.0x [RA] (fair value is flagged unreliable, so not base x 0.85); Python re-scores the highest price at which the scorecard gives 4.",
  "replaces": null,
  "replacement_reason": null
}
```
