# Evaluation: Henan Lingrui Pharmaceutical (SHA:600285) — 2026-12-20
## Bear case
The price has run ahead of value: the close of 26.57 sits above the base fair value of 23.58 and near the bull 27.34, after a 39.0% three-month rise to 22.5% above the 200-day average with RSI 68.6 [Certain]. That is trend strength, not a discount; if growth slows the stock can de-rate quickly, and the reverse DCF already asks for 10.0% year-1 revenue growth [Certain]. P/B 4.4x and EV/Sales 3.5x are above their 5y maximum [Certain]. ROIC is 6.6pp below its 41.0% FY2024 high, and FY2025 FCF conversion fell to 65.4% [Certain]; if that was a channel stuffing or receivables build rather than timing, quality is overstated [Guessing]. The key business risk is China drug policy (volume-based procurement, reimbursement lists, price cuts), which the overlay could not verify either way [Likely]. Product mix, region and pipeline are unverified [Certain], so the moat rests on margins alone.
## Bull case
A high-return, net-cash business that is working: ROIC 34.4% TTM, operating margin up 7.4pp over five years to 22.5%, gross margin 78.4% [Certain]. The recent direction is good: ROIC +2.4pp and FCF margin +2.2pp over the last 12 months, so the ROIC gap to its FY2024 high and the five-year FCF-margin fall look like a FY2025 working-capital dip that has since reversed (TTM FCF conversion 123.9%) [Likely]. Earnings are not expensive: P/E 18.2x is at 31% of its 5y range and 36% below the peer median 28.7x, FCF yield 6.80% [Certain]. Net debt/EBITDA -1.47x, Altman Z 4.52, shares down 0.53% YoY [Certain]. Branded pricing power is plausible from an ~80% gross margin [Likely].
## Decision
```json
{
  "ticker": "SHA:600285",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROIC, net-cash Chinese specialty pharma with rising margins, but the price already sits above its base fair value after a sharp run, and China drug-pricing policy is unverified.",
  "rationale": "Quality and balance sheet are strong and earnings multiples modest, but the price is above base fair value with the trend extended, and moat and policy exposure are unverified. Good but not compelling.",
  "price_at_decision": 26.57,
  "price_date": "2026-12-18",
  "research_note": "research/SHA-600285/2026-12-20.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags ROIC 6.6pp below its FY2024 high and a 5y FCF-margin fall; both reflect FY2025 (FCF conversion 65.4%), and the last 12 months reversed it: ROIC +2.4pp, FCF margin 23.7% -> 25.9%, TTM conversion 123.9% [RA-T, CF-T]. Balance sheet intact (net cash).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "China drug policy (volume-based procurement, reimbursement-list or price cuts) compressing the ~78% gross margin, combined with a de-rating from an extended price if growth slows. The overlay's country risk is unverified rather than adverse; it is this key risk, not a separate one.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 25%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "Operating margin (TTM) falls below 18%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 18}},
    {"text": "Gross margin (TTM) falls below 72%, signalling price cuts from procurement or reimbursement policy.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 72}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 31.0, "basis": "Margins keep rising (operating margin a 2-year high of 22.5% [IS-T]) and P/E moves from 18.2x toward the upper part of its 15.4x-24.7x range [RA]; above the mechanical bull 27.34 because the DCF uses a high country-risk discount."},
    "base": {"probability": 0.5, "target_price_12m": 26.0, "basis": "P/E stays near its 5y median 17.0x [RA] on modest earnings growth, landing between the base DCF 22.98 and P/E value 24.78 and the current price after the 39.0% run [HI]."},
    "bear": {"probability": 0.25, "target_price_12m": 18.0, "basis": "A procurement or price-cut shock plus de-rating from the extended trend (22.5% above the 200-day [ST]) takes P/E toward its 5y low 15.4x [RA], above the mechanical bear 14.87 given net cash."}
  },
  "entry_price": 20.04,
  "entry_basis": "valuation file: base 23.58 x 0.85"
}
```
