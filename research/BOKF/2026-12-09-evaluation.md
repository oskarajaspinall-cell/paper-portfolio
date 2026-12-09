# Evaluation: BOK Financial Corporation (BOKF) — 2026-12-09
## Bear case
Returns are only middling: ROE is 11.2% TTM against 11.6% in FY2021 and net margin 29.2% against 31.3%, both falling over five years [Certain]. The fall has no company-specific trigger: the 10-Q shows no substantive risk-factor change and no negative headline is listed [Certain], so the likelier drivers are macro and positioning, which do not reverse on demand [Likely]. The overlay shows the HY spread up 0.95pp and the 10y real yield up 0.46pp in about three months, tilting toward a credit-cost and risk-premium de-rating toward the 1.1x P/B 5y low [Likely]. Short interest is 16.06% of float and rising [Certain]; someone may know something about credit [Guessing]. The fair value is flagged unreliable (methods disagree 4.3x) and the best method, P/B + ROE, puts base at 112.18, below the close [Certain]. FCF margin fell from 64.8% to 31.4% in a year, though for a bank that is working-capital noise [Likely].
## Bull case
Q3 was a beat per the transcript headline: EPS $2.64 with loan growth of 11.5% year on year and NIM up 9 bps, and guidance kept mid-single-digit revenue growth with provision expense below $10M [Likely]. The board then raised the dividend 24% and the share count is down 4.73% a year [Certain], which is not what a management seeing credit trouble does [Likely]. ROE has recovered from 9.8% in FY2024 to 11.2% TTM [Certain]. The price now sits at 10.4x P/E, below its 5y minimum of 10.7x and under the 12.5x peer median, with RSI at 19.6 [Certain]. A stock-specific fall of this size without new bad news looks like an overreaction to sector sentiment [Guessing]; if spreads stabilise, P/B can recover toward its 1.3x median [Likely].
## Decision
```json
{
  "ticker": "BOKF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROE TTM 11.2% is above FY2024 9.8% and FY2025 10.1% [RA], so the 5y fall is a dip already reversing; the 1y FCF margin drop (64.8% -> 31.4%) is bank working-capital swing, not lost earnings [CF-T]; Q3 beat with 11.5% loan growth and the 24% dividend raise [OV headlines].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Credit-cycle de-rating: HY spread +0.95pp in ~3m (macro overlay) raising expected provisions and pushing P/B toward its 1.1x 5y low, with 16.06% short interest [ST] signalling bearish positioning. Country risk is not adverse (US-only, USD reporter).",
    "veto": null
  },
  "thesis": "A steady regional bank with recovering ROE, buybacks and a raised dividend, sold off with the sector to a P/E below its own 5y low, but without a moat or a reliable discount to make it compelling.",
  "rationale": "The fall looks sector- and positioning-driven, not a broken business: Q3 beat, dividend raised, no 10-Q change. But returns barely clear the cost of equity, there is no evident moat, fair value is unreliable and the best method sits near the price, and credit spreads are widening. Good but not compelling: AVOID, unchanged from November.",
  "price_at_decision": 114.92,
  "price_date": "2026-12-08",
  "research_note": "research/BOKF/2026-12-09.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 9%, below the FY2024 trough", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9.0}},
    {"text": "Net (profit) margin TTM falls below 24%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 24}},
    {"text": "Share count growth turns positive (buybacks reverse into dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}},
    {"text": "A 10-Q shows provision expense materially above the Q3-call guidance or loan growth turning negative"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 148.29, "basis": "Spreads stabilise and P/B recovers toward its 1.3x 5y median on steady ROE, matching the blended bull fair value 148.29 [RA, fact sheet fair value]."},
    "base": {"probability": 0.45, "target_price_12m": 125.0, "basis": "ROE holds near 11.2% and P/E recovers part way from 10.4x toward the 12.5x peer median, between the P/B + ROE base 112.18 and the blended base 132.55, which is weighed lightly because it is flagged unreliable [RA, fact sheet fair value]."},
    "bear": {"probability": 0.30, "target_price_12m": 104.19, "basis": "HY spreads keep widening and provisions rise, P/B slides to its 1.1x 5y low, the P/B + ROE bear 104.19; probability moved up by the macro overlay's small tilt toward bear (research/BOKF/2026-12-09-macro.md)."}
  },
  "entry_price": 112.67,
  "entry_basis": "valuation file: base 132.55 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
