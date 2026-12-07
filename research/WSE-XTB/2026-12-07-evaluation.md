# Evaluation: XTB S.A. (WSE:XTB) — 2026-12-07
## Bear case
TTM returns are a high-activity peak, not a run-rate: ROIC is 52.8% TTM against 30.4% in FY2025, and the five-year fiscal trend in operating margin (-5.0pp) and net margin (-7.7pp) is down [Certain]. The last-12-month rebound (operating margin 40.3% to 50.2%) reflects retail trading activity, which reverses with volatility [Likely]. The low P/E of 9.4x is on near-peak earnings, while P/B of 4.8x sits above its 5y maximum of 4.2x [Certain]. The fair value is flagged unreliable (methods disagree 5.1x; P/E base 46.46) [Certain]. The price is below its 200-day average with 3-month momentum of -28.0% [Certain], and the cause of the November low of 103.24 is unidentified [Guessing]. Retail brokers compete on price and face leveraged-product regulation; the Polish regulator, PLN and policy-rate checks remain unverified per the macro overlay [Likely].

## Bull case
XTB converts profit to cash: FCF conversion 124.8% TTM and 92.0% in FY2025, FCF yield 13.29% [Certain]. Even FY2025's trough-like ROIC of 30.4% is excellent, and every rolling-12-month metric is rising (FCF margin 31.8% to 53.8%) [Certain]. On P/E 9.4x and P/FCF 7.6x it trades below peers (13.1x and 9.6x) [Certain]. The reverse DCF implies -4.9% year-1 revenue growth, so the market already prices normalisation [Likely]. Insiders own 27.92%, aligning management [Likely]. Beta of 0.08 diversifies the portfolio [Certain]. If activity holds, the stock can re-test its 52-week high of 186.70 [Guessing].

## Decision
```json
{
  "ticker": "WSE:XTB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC, operating margin and FCF margin all rose over the last 12 months [RA-T, IS-T, CF-T]; the 5-year fiscal declines reflect the FY2025 activity trough, which the rebound has since reversed.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Earnings normalise as retail trading activity falls from a peak: TTM ROIC 52.8% vs FY2025 30.4% [RA]; the 3-month price fall of -28.0% suggests the market already expects it. Polish country/regulatory risk is unverified rather than adverse per the macro overlay, so it is not the key risk.",
    "veto": null
  },
  "thesis": "A highly cash-generative retail broker on a low earnings multiple, but those earnings sit near a cyclical activity peak and the fair value is unreliable.",
  "rationale": "Quality and cash conversion are excellent, but the cheap multiples sit on peak-activity earnings, the price is below its 200-day average and the fair value is unreliable. The scorecard gives 3, below the buy bar; cash is an acceptable outcome.",
  "price_at_decision": 113.50,
  "price_date": "2026-12-04",
  "research_note": "research/WSE-XTB/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 40%, back below the FY2025 trough, showing structural margin erosion.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 40}},
    {"text": "ROE (TTM) falls below 30%, below the FY2025 level of 32.2%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 30}},
    {"text": "FCF conversion (FCF/net income, fiscal year) falls below 60%."},
    {"text": "A Polish or EU regulator imposes new leverage or product restrictions on retail brokerage clients."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 186.70, "basis": "Activity holds near TTM levels and the stock re-tests its 52-week high of 186.70 [HI], still below the mechanical base fair value of 238.06, which is flagged unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 125.00, "basis": "Earnings ease from the TTM peak and P/E stays near its 5y median 8.3x [RA], close to the mechanical bear fair value 119.66 and the 200-day average 124.47 [HI]."},
    "bear": {"probability": 0.30, "target_price_12m": 80.00, "basis": "Activity reverts toward FY2025 returns (ROIC 30.4% [RA]) and the multiple compresses toward its 5y low of 4.8x [RA]; the P/E-method base of 46.46 shows how far downside could run."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the high key risk (earnings at a cyclical activity peak) keeps the scorecard below conviction 4 even at full valuation points, and the base fair value is flagged unreliable, so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
