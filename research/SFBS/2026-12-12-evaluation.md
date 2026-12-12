# Evaluation: ServisFirst Bancshares, Inc. (SFBS) — 2026-12-12
## Bear case
Credit is turning. Q3 provision was 15.2M USD against 9.5M a year earlier and other real estate owned rose to 14.9M from 2.6M [company-reported], while loan growth is led by non-owner-occupied commercial real estate, up 11.7% [company-reported] [Certain]. The macro overlay shows HY spreads widening 1.06pp in 3 months and the 2y pricing further hikes, squeezing deposit costs and CRE values [Likely]. Part of the earnings rise is a base effect from last year's securities-restructuring losses [Likely]. The price is 11.9% below its 200-day average with RSI 23.2 and no stock-specific news found: the market may know about credit before the 10-Q shows it [Guessing]. FCF margin has fallen over 5 fiscal years and sits 13.9pp below its 2-year high; for a bank this mostly reflects loan and working-capital flows, not a broken model [Likely]. Fair value is flagged unreliable (methods disagree 4.5x) [Certain].

## Bull case
A top-performing regional bank at a trough multiple. ROE is 17.9% TTM, up from 14.9% in FY2024, and net margin 55.6% TTM, up from 52.6% [Certain]. P/E of 11.4x is below its 5y minimum of 14.2x and P/FCF 9.7x below its 11.2x minimum, with a 10.35% FCF yield [Certain]. The reverse DCF implies -3.0% year-1 growth for a lender that grew loans 7.6% in nine months [company-reported] and guides to NIM gains into 2027 [Likely]. The P/B premium to peers (1.9x vs 1.0x) is earned by superior returns [Likely]. An inaugural repurchase programme signals management sees value, and the share count is flat [Certain]. The FCF-margin rebound over the last 12 months (64.2% to 65.4%) confirms the 2023-24 rate-shock dip was temporary [Likely]. Credit worry already looks priced per the overlay [Likely].

## Decision
```json
{
  "ticker": "SFBS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; the 5-year dip from FY2022 (ROE 20.5% -> 14.9%) has reversed: ROE 17.9% TTM [RA], FCF margin up 64.2% -> 65.4% over 12 months [CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "CRE credit deterioration on a fast-growing non-owner-occupied CRE book (provision 15.2M vs 9.5M, OREO 14.9M vs 2.6M [company-reported, 10-Q]) amplified by widening spreads (overlay). Country risk is not adverse: US-only, USD reporter, overlay finds no country-specific risk.",
    "veto": null
  },
  "thesis": "A high-return regional bank trading below its own 5-year multiple range, provided the early rise in CRE credit costs stays contained.",
  "rationale": "Scorecard gives conviction below the buy bar: cheap on own history and peers on P/E, but unreliable fair value, a modest blended discount, a falling price trend and early CRE credit stress leave it short of high conviction. Cash is acceptable; revisit at the entry price or after Q4 results clarify credit.",
  "price_at_decision": 35.62,
  "price_date": "2026-12-11",
  "research_note": "research/SFBS/2026-12-12.md",
  "triggers": [
    {"text": "ROE (statistics) falls below 13% TTM: the return premium that justifies the P/B is gone.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 13}},
    {"text": "Shares change YoY exceeds 3% (dilutive capital raise, e.g. to repair credit).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Next 10-Q shows other real estate owned above 40M USD or allowance for credit losses above 1.6% of loans."},
    {"text": "Net margin (income statement) falls below 48% TTM."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 48.41, "basis": "Spreads retrace and NIM expands as guided; price reaches the mechanical bull fair value 48.41 [valuation], still below the 5y median P/E of 17.5x [RA]; probability trimmed by the overlay's small bear tilt (research/SFBS/2026-12-12-macro.md)."},
    "base": {"probability": 0.5, "target_price_12m": 39.63, "basis": "ROE holds near 17.9% TTM [RA] with contained credit; price converges on the blended base fair value 39.63 (P/B+ROE 34.98, FCFE 48.92) [valuation]."},
    "bear": {"probability": 0.3, "target_price_12m": 31.0, "basis": "CRE provisions keep rising (Q3 15.2M vs 9.5M [company-reported]) as HY spreads widen toward 5% (overlay small bear tilt, research/SFBS/2026-12-12-macro.md); P/B de-rates below the P/B+ROE bear value 32.15 [valuation]."}
  },
  "entry_price": 33.69,
  "entry_basis": "valuation file: base 39.63 x 0.85; the entry watch re-scores the actual level.",
  "replaces": null,
  "replacement_reason": null
}
```
