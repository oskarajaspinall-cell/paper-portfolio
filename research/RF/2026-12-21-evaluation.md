# Evaluation: Regions Financial Corporation (RF) — 2026-12-21
## Bear case
The fall has no identified company cause, so the market may be pricing a credit turn the reported data do not yet show [Guessing]. HY spreads widened +1.01pp in ~3m to 3.71% (macro overlay) and a regional bank's provisions and multiple follow [Likely]. The allowance fell to 1.61% of loans from 1.76% while qualitative adjustments rose on economic uncertainty; trucking non-performing loans are $43 million with $33 million charged off in nine months [company-reported] (10-Q) [Certain]: reserve releases flatter earnings into a possible cycle [Likely]. ROE of 12.4% TTM is below 13.8% in FY2021 and modest for the sector; net margin fell from 36.2% to 31.3% [Certain] [RA]. P/B 1.2x sits at the 92nd percentile of its range and above peers at 1.1x [Certain], so the cheapness is only on earnings. Price is below both averages (no trend strength) and the fair value is flagged unreliable [Certain].
## Bull case
Reported fundamentals are improving: Q3 net interest margin 3.68%, up 9bp, and net charge-offs 0.29% vs 0.55% a year earlier [company-reported] (10-Q) [Certain]. Management guides fixed-asset repricing supporting margin into 2027 and commercial pipelines up ~25% (Goldman conference transcript) [Likely]. ROE recovered to 12.4% from 10.7% in FY2024 [Certain]. P/E 9.4x is at the 22nd percentile of its 5y range and 13% below peers [Certain]; the reverse DCF implies -7.1% year-1 revenue growth, pessimistic against these trends [Likely]. Share count fell 4.50% year on year [Certain]. No filing shows a stock-specific shock; the Risk Factors are unchanged (SEC delta) [Certain], so the fall looks like a sector risk-premium repricing that can unwind [Likely].
## Decision
```json
{
  "ticker": "RF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A sound regional deposit franchise with improving margin and credit, cheap on earnings but full on book, whose fall reflects a sector credit-risk repricing rather than company damage.",
  "rationale": "The dip is an unexplained sector repricing, not broken business, but quality is only adequate (ROE 12.4%), P/B is near its 5y high, there is no trend strength and the fair value is unreliable. Good but not compelling; cash is acceptable.",
  "price_at_decision": 24.13,
  "price_date": "2026-12-18",
  "research_note": "research/RF/2026-12-21.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROE recovered to 12.4% TTM from 10.7% in FY2024; Q3 NIM 3.68% up 9bp and charge-offs 0.29% vs 0.55% [company-reported] (https://www.sec.gov/Archives/edgar/data/1281761/000128176126000073/rf-20260930.htm). The 5-year ROE dip from 13.8% was the deposit-cost rate cycle.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A credit-cycle turn: widening spreads (HY +1.01pp in ~3m, macro overlay) lift provisions from a reduced allowance (1.61% of loans) and spread trucking stress, cutting ROE and compressing P/B toward 1.0x. Macro overlay shows no adverse country risk; the business is domestic US.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (ratios page) below 10%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net charge-offs above 0.60% of average loans for two consecutive quarters (10-Q MD&A)"},
    {"text": "Net interest margin (taxable-equivalent, 10-Q) below 3.45%"},
    {"text": "Trucking non-performing loans (10-Q) above $75 million"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 27.72, "basis": "P/E re-rates from 9.4x to the peer median 10.8x [RA] on TTM earnings as margin repricing and low charge-offs continue (note, 10-Q)."},
    "base": {"probability": 0.45, "target_price_12m": 25.41, "basis": "P/B + sustainable ROE base 25.41 [fact sheet fair value], used on its own because the blended fair value is flagged unreliable; P/B already near its 5y median 1.2x [RA]."},
    "bear": {"probability": 0.30, "target_price_12m": 21.03, "basis": "P/B + ROE bear 21.03 [fact sheet fair value]: spreads widen and provisions rise, P/B toward its 5y low 1.0x [RA]; probability raised by the macro overlay's small tilt toward bear (research/RF/2026-12-21-macro.md)."}
  },
  "entry_price": 21.03,
  "entry_basis": "Base fair value x 0.85 sits above today's price and that fair value is unreliable, so anchored on the P/B + ROE bear value 21.03, about P/B at its 5y low of 1.0x [RA].",
  "replaces": null,
  "replacement_reason": null
}
```
