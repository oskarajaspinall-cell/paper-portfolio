# Evaluation: Byline Bancorp, Inc. (BY) — 2026-12-27
## Bear case
Byline is an average-quality regional bank, not a compounder. ROE of 12.3% TTM is middling and flat over five years [Certain]. P/B of 1.2x sits at the top of its 5-year range and 26% above peers, so the stock already pays for that ROE [Certain]. The 4.33% NIM [company-reported] was lifted by falling deposit costs [Likely]. With fed funds up 0.26pp, the high-yield spread up 0.82pp and the 2y pricing more hikes (macro overlay), NIM could slide toward 4.0% while provisions rise [Likely]. Two acquisitions in three months bring integration risk; the share count still rose 0.32% despite buybacks [Certain]. FCF margin is 2.8pp below its 2-year high and down 17.2pp over three years, mostly loan flows rather than a structural break [Likely]. The price is below its 200-day average, so there is no trend support [Certain]. Fair value is flagged unreliable [Certain].
## Bull case
On earnings the stock is cheap: P/E of 9.8x is at the 13th percentile of its own 5-year range and below the peer median of 10.1x [Certain]. Q3 brought record net income and revenue, a beat and a wider NIM [Likely]. Net margin rose to 35.2% TTM [Certain]. FCF conversion of 120.0% and a 12.38% FCF yield fund a new 3M-share buyback approved on 2026-12-08 [Certain]. Insiders own 28.49%, which aligns management [Certain]. Beta is 0.72 and short interest only 4.46% [Certain]. The best-fit method, P/B plus ROE, gives 38.16, above the 33.56 close [Certain]. Bolt-on deals in its home Chicago market can add deposits and scale [Guessing]. The pullback (RSI 31.9) has absorbed part of the rate move [Likely].
## Decision
```json
{
  "ticker": "BY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (-17.2pp over 3 years [CF-T]). Bank FCF swings with loan and deposit flows, and it is up 9.6pp in the last 12 months. ROE (12.3% TTM vs 11.0% FY2025 [RA]) and net margin (35.2% TTM [IS]) are flat to up, so earnings power is intact.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Net interest margin compression: more Fed hikes (2y 4.85% vs fed funds 4.14%, macro overlay) raise deposit costs faster than loans reprice, and wider credit spreads lift provisions. NIM would slide from 4.33% [company-reported] toward 4.0% and P/B would de-rate from the top of its range. The overlay's country risk is not adverse (US-only, premium 0%), so there is no separate country risk; the US rate path is this key risk.",
    "veto": null
  },
  "thesis": "A fairly run Chicago commercial bank, cheap on P/E but full on P/B, with middling ROE and NIM exposed to a rising rate path.",
  "rationale": "Quality is middling (ROE 12.3%), P/B is at the top of its range, the fair value is unreliable and the price is below its 200-day average, so there is neither a clear discount nor trend strength. Good but not compelling: AVOID. The scorecard gives conviction 3.",
  "price_at_decision": 33.56,
  "price_date": "2026-12-24",
  "research_note": "research/BY/2026-12-27.md",
  "triggers": [
    {"text": "ROE (statistics page) falls below 10% TTM", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net margin (statistics page) falls below 28%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Net interest margin falls below 4.0% in a quarterly 10-Q [company-reported]"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 38.35, "basis": "Steady NIM and buybacks re-rate P/E from 9.8x to its 5y max of 11.2x [RA] on TTM earnings, close to the P/B+ROE bull value of 39.45 (factsheet fair value)."},
    "base": {"probability": 0.45, "target_price_12m": 35.27, "basis": "P/E returns to its 5y median of 10.3x [RA] on flat TTM earnings. This is set below the unreliable blended base of 46.13 because the FCFE leg is inflated by loan-flow cash flows; the P/B+ROE best method gives 38.16."},
    "bear": {"probability": 0.30, "target_price_12m": 28.0, "basis": "NIM compression from further hikes and wider spreads (macro overlay, tilt toward bear, small: bear probability raised) de-rates P/B from 1.2x to its 5y low of 1.0x [RA]."}
  },
  "entry_price": 30.0,
  "entry_basis": "The fair value is unreliable, so the default base x 0.85 is not used. Instead: P/B near its 5y low of 1.0x [RA], where the discount would supply the valuation points the trend no longer gives.",
  "replaces": null,
  "replacement_reason": null
}
```
