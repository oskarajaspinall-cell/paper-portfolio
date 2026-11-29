# Evaluation: NetEase, Inc. (HKG:9999) — 2026-11-28
## Bear case
Q3 2026 revenue fell year on year and missed, as some self-developed games sold less (https://www.nasdaq.com/articles/netease-inc-reports-third-quarter-2026-unaudited-financial-results) [Certain]. NetEase is hit-driven: margin gains came from lower revenue-sharing costs, which cannot offset a shrinking top line forever [Likely]. The Direction change lines are real: TTM ROIC fell from 144.6% to 33.7% and FCF margin sits 3.3pp below its 2-year high of 45.0% [Certain]. The trend is broken: price is 10.8% below its 200-day average, down 22.1% over 12 months and trailing SPY by 29.3pp, so there are no trend-strength points and momentum sellers may persist [Certain]. Revenue is overwhelmingly mainland China; game regulation is unverified and could cap monetisation [Likely]. P/E of 14.3x is above the peer median of 11.7x, so the discount is not universal [Certain]. Plaintiff-firm solicitations add headline noise [Likely].
## Bull case
Profitability is at a peak, not fading: TTM operating margin 36.6% is a 2-year high, up from 31.6% a year earlier, and gross margin reached 68.2% [Certain]. ROCE rose to 23.2% while ROIC fell, so the ROIC drop reflects a swing in the invested-capital denominator around a huge net cash balance, not weaker returns [Likely]. Cash is exceptional: FCF margin 41.7%, FCF/NI 149.9%, net debt/EBITDA -3.84x [Certain]. Valuation is at an extreme: EV/EBITDA 6.6x, P/FCF 9.5x and P/B 2.6x are below their 5-year minimums, FCF yield 10.56%, and the reverse DCF prices -8.7% year-1 revenue growth, a decline steeper than the Q3 dip [Certain]. Buybacks under the June 2026 mandate and a dividend return cash; insiders own 45.31% [Likely]. Mechanical base fair value is 220.49 HKD [Certain].
## Decision
```json
{
  "ticker": "HKG:9999",
  "decision": "ADD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (144.6% to 33.7% TTM) while ROCE rose to 23.2% and operating margin hit a 2-year high of 36.6% [RA-T, IS-T]: a denominator swing around the net cash balance, not lost returns; FCF margin is flat at 41.7%.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Self-developed game revenue keeps shrinking after the Q3 2026 miss (https://www.nasdaq.com/articles/netease-inc-reports-third-quarter-2026-unaudited-financial-results), or a PRC rule caps monetisation, breaking the margin and cash story.",
    "veto": null
  },
  "thesis": "A net-cash games franchise at a 2-year-high operating margin and a 41.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF, where the price implies a revenue decline steeper than the Q3 dip.",
  "rationale": "The scorecard gives 4 with an add allowed: the Q3 revenue miss did not break margins or cash, and the price discounts a deeper decline, so the fall reads as an overreaction. Same evidence as the 2026-11-23 ADD; top up toward the conviction-4 size as the rules and cash permit.",
  "price_at_decision": 167.60,
  "price_date": "2026-11-27",
  "research_note": "research/HKG-9999/2026-11-28.md",
  "triggers": [
    {"text": "TTM operating margin falls below 30%, reversing most of the expansion from 31.6% a year earlier to 36.6%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM FCF margin falls below 35%, showing cash generation is fading with revenue rather than flat.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 35}},
    {"text": "TTM gross margin falls below the FY2024 level of 62.5%, showing game mix or monetisation is deteriorating.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 62.5}},
    {"text": "A new PRC regulation materially restricts game monetisation, or a VIE-related action forces deconsolidation, as disclosed in a company filing or release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 247.45, "basis": "Revenue stabilises and the multiple re-rates toward its own history, matching the mechanical bull fair value 247.45 HKD [fact sheet Fair value; EV/EBITDA 5y median 10.4x RA]."},
    "base": {"probability": 0.45, "target_price_12m": 205.00, "basis": "Margins hold near 36.6% [IS-T] but revenue stays soft after the Q3 miss, so we set the target below the mechanical base 220.49 HKD and above the EV/Revenue base 187.53 HKD [fact sheet Fair value]."},
    "bear": {"probability": 0.30, "target_price_12m": 148.12, "basis": "Self-developed game sales keep falling and the de-rating persists, at the mechanical bear fair value 148.12 HKD, near the 52-week low of 150.30 [HI]."}
  }
}
```
