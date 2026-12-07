# Evaluation: Bank of Qingdao Co., Ltd. (HKG:3866) — 2026-12-07
## Bear case
A mainland regional lender with no visible moat, priced on returns that are only adequate: ROE of 11.3% clears its cost of equity only narrowly once the 3.5% country premium is added [Likely]. The cheapness has already been spent: P/B of 0.6x sits above its own 5y max and well above the 0.3x peer median, so the re-rating is behind us [Certain]. The only usable fair-value anchor, P/B + ROE at 5.92 HKD, leaves modest upside; the 8.69 base leans on an FCFE DCF built from deposit-driven cash flow, and the model flags itself unreliable [Certain]. Asset quality, capital adequacy and net interest margin are all [data unavailable], and PBoC rate cuts or regional credit losses could compress earnings unseen [Guessing]. With the price 12.6% above its 200-day after a +31.2% year, a slip in ROE would de-rate it [Likely].

## Bull case
Profitability is genuinely improving: ROE rose every year from 9.3% to 11.3%, and net margin from 40.8% to 47.3% [Certain]. P/E of 4.7x sits at the 8th percentile of its own 5y range [Certain]. Shares outstanding fell 2.04% YoY, so there is no dilution [Certain]. The trend is healthy without being stretched: above both moving averages, RSI 54.9, and beating SPY over 3, 6 and 12 months [Certain]. The yuan is steady and no verified policy or regulatory change hits the bank (macro overlay, context weight) [Certain]. If ROE keeps rising, the P/B premium to peers is earned and the stock can compound on a high payout yield [Guessing].

## Decision
```json
{
  "ticker": "HKG:3866",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "Python finds nothing falling: ROE rose from 9.3% (FY2021) to 11.3% TTM and net margin from 40.8% to 47.3% [RA, IS].", "moat": "none", "key_risk": "medium", "key_risk_text": "Hidden asset-quality deterioration or net interest margin compression from PBoC easing at a regional mainland bank; asset quality, capital and NIM are [data unavailable] and the PBoC rate path is unverified (macro overlay). Country risk is not adverse (CNY steady, no verified decree), so it is carried by the 3.5% premium rather than being the key risk itself.", "veto": null},
  "thesis": "An improving but moat-less mainland regional bank whose re-rating to above its own 5y P/B max leaves only modest upside to the P/B + ROE anchor.",
  "rationale": "Quality is rising but only adequate, there is no moat, the only reliable fair-value method shows modest upside, and asset quality is unseen. The scorecard does not reach the buy bar; good but not compelling is an AVOID.",
  "price_at_decision": 5.34,
  "price_date": "2026-12-04",
  "research_note": "research/HKG-3866/2026-12-07.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 9.0%, reversing the 5-year improvement.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9.0}},
    {"text": "Net margin falls below 42%, signalling NIM compression or rising provisions.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 42}},
    {"text": "Shares outstanding rise more than 5% YoY from a dilutive capital raise.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 5}},
    {"text": "A restatement or auditor qualification on loan-loss provisions in a company filing."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 6.57, "basis": "ROE keeps rising and the stock reaches the P/B + ROE bull value of 6.57 HKD [fact sheet fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 5.92, "basis": "P/B + ROE base of 5.92 HKD, the only usable method; the 8.69 blend is set aside as the FCFE input rests on deposit-driven cash flow and is flagged unreliable [fact sheet fair value, note section 3]."},
    "bear": {"probability": 0.25, "target_price_12m": 4.21, "basis": "Asset-quality or NIM disappointment de-rates P/B from above its 5y max back toward the range, returning the price to its 6-month low of 4.21 HKD [HI, RA]."}
  },
  "entry_price": 5.03,
  "entry_basis": "Valuation file: P/B + ROE base 5.92 x 0.85 [RA,BS] (the blended 8.69 base is flagged unreliable, so the usable method is the anchor).",
  "replaces": null,
  "replacement_reason": null
}
```
