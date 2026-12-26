# Evaluation: QCR Holdings, Inc. (QCRH) — 2026-12-26
## Bear case
ROE has slid from 15.6% in FY2021 to 12.7% TTM [Certain], below the 15% bar for a top-quality compounder, and Piotroski F of 4 is mediocre [Certain]. CRE is the largest loan book, a concentration risk into a tightening cycle [Certain]: the overlay shows fed funds up 0.26, real yields up 0.23 and HY spreads up 0.82 over 3 months, a small bear tilt [Certain]. The multiple is not cheap: P/E 10.1x is mid-range and equal to peers, P/B 1.2x is 25% above the peer median [Certain]. The stock is below both its 50- and 200-day averages with -14.4% 3-month momentum, so no trend-strength support [Certain]. The FCF margin Direction change (3.9pp below its 2-year high) is noise from loans-held-for-sale flows, not a quality signal either way [Likely]. Fair value is flagged unreliable (methods disagree 15.1x) [Certain].

## Bull case
Q3 2026 delivered record EPS, expanding NIM and improving credit with net charge-offs of 0.04% and CET1 of 11.01% [Likely]. ROE has stabilised at 12.1% in FY2024-FY2025 and turned up to 12.7% TTM, so the five-year decline looks like a completed rate-cycle reset, not a broken franchise [Likely]. Office exposure is only 3.0% of total loans [company-reported] (https://www.sec.gov/Archives/edgar/data/906465/000110465926123710/qcrh-20260930x10q.htm). Buybacks cut shares 2.11% YoY and the dividend was raised [Certain]. The LIHTC niche adds fee income peers lack [Guessing]. RSI 27.4 says the sell-off is stretched; the best-method P/B + ROE base of 118.50 sits well above the price [Certain], though weighed lightly.

## Decision
```json
{
  "ticker": "QCRH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A sound Midwest commercial bank with clean credit and buybacks, but sub-15% ROE, a mid-range multiple and a broken price trend give no compelling edge.",
  "rationale": "Quality is adequate, not high (ROE 12.7%), valuation is in line with peers and its own history, and the price sits below its 200-day average, so neither a discount nor trend strength supports a buy. Scorecard well below the buy bar; cash is acceptable.",
  "price_at_decision": 85.92,
  "price_date": "2026-12-24",
  "research_note": "research/QCRH/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROE was 12.1% in FY2024-FY2025 and is 12.7% TTM [RA]; net margin flat [IS]; Q3 2026 release reports record EPS, expanding NIM and improving credit (https://stockanalysis.com/news/pr/24313-qcr-holdings-inc-announces-net-income-of-36-4-million-for-the-third-quarter-of-2026/).",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "CRE credit deterioration: the largest loan segment, exposed if the overlay's bear path (2y above ~5.25%, HY spread past ~4.5%) lifts deposit costs and pressures CRE values, raising provisions and compressing P/B toward 1.1x. No adverse country risk (domestic US).",
    "veto": null
  },
  "triggers": [
    {"text": "ROE TTM falls below 10% (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net (profit) margin falls below 30%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 30}},
    {"text": "Shares outstanding grow more than 3% YoY (buybacks replaced by dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Nonperforming CRE loans in the next 10-Q (sec.gov) double from the September 2026 level"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 101.23, "basis": "Credit stays clean and hikes stall (overlay macro_bull): P/E re-rates from 10.1x to its 5y max of 11.9x [RA] on unchanged TTM earnings."},
    "base": {"probability": 0.5, "target_price_12m": 93.08, "basis": "P/B returns from 1.2x to its 5y median of 1.3x [RA] as the oversold price (RSI 27.4 [ST]) normalises; set from P/B, not the unreliable blended fair value."},
    "bear": {"probability": 0.3, "target_price_12m": 74.86, "basis": "Overlay bear tilt (small, toward bear) raised this probability: wider spreads hit CRE credit and P/E falls from 10.1x to its 5y median of 8.8x [RA]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
