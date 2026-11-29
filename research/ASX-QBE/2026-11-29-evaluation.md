# Evaluation: QBE Insurance Group (ASX:QBE) — 2026-11-29
## Bear case
QBE is a cyclical P&C insurer valued as if the hard market never ends [Likely]. P/B 2.4x sits above its 5-year maximum of 1.7x, and EV/Sales is above its own range too, so the price only works if ROE holds near 19.3% [Certain]. The mechanical base fair value is 19.58 AUD against a 26.64 close, and the bear 9.15 [Certain]. Rolling ROIC has stopped improving: 15.5% TTM, flat on a year earlier and below the 2-year high of 16.1% [Certain]. That plateau looks like the top of the pricing cycle, not a structural loss [Likely]. The stock is up 34.7% in 12 months and +13.2% above its 200-day as a defensive haven [Certain]; if premium growth or pricing softens, an extended price risks a de-rating toward the P/E-implied value of 14.74 [Likely]. Catastrophe and reserve risk are unquantifiable here, and the country revenue split is unverified [Certain].
## Bull case
Returns have doubled: ROIC 7.3% in FY2022 to 15.5% TTM, ROE 6.7% to 19.3%, with net debt/EBITDA (site) down from 2.60x to 0.64x [Certain]. On earnings it is cheap: P/E 12.9x at the 22nd percentile of its 5-year range and about 25% below the peer median of 17.3x; EV/EBITDA 9.1x is 22% below peers [Certain]. The FCF yield is 12.65%, though float timing flatters it [Likely]. The 2026-11-26 update reported higher nine-month premium and kept the annual outlook [Likely]; management targets mid-single-digit growth and 15%+ ROE [Likely]. The trend is healthy, not parabolic: above the 200-day, relative strength vs SPY +27.5pp over 12 months, RSI 57.0 [Certain]. Beta of 0.08 makes it a genuine diversifier [Certain]. If ROE holds above 15%, the P/B + ROE bull value of 27.10 to the blend bull of 30.51 is reachable [Guessing].
## Decision
```json
{
  "ticker": "ASX:QBE",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Rolling ROIC is flat (15.5% TTM vs 15.7% a year earlier, RA-T); operating and FCF margins are not published for this insurer.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "P&C pricing softens from a hard market, ROE fades from 19.3% and the P/B of 2.4x (above its 5y max) de-rates after a 34.7% 12-month run.",
    "veto": null
  },
  "thesis": "A re-rated global P&C insurer with doubled returns and a strong trend, but priced on book for peak-cycle ROE.",
  "rationale": "Quality and trend are real and earnings multiples are low, but P/B above its own 5-year max and a base fair value well below the price show the market already pays for sustained peak ROE in a cyclical, narrow-moat business. Good but not compelling: AVOID.",
  "price_at_decision": 26.64,
  "price_date": "2026-11-27",
  "research_note": "research/ASX-QBE/2026-11-29.md",
  "triggers": [
    {"text": "ROIC TTM (ratios page) falls below 12%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "ROE falls below 14%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "Net debt/EBITDA (site definition) rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 30.51, "basis": "ROE holds near 19.3% [RA] and the mechanical bull fair value of 30.51 [fact sheet Fair value] is reached as the 2026-11-26 premium update and retained outlook (Reuters URL in fact sheet) extend the cycle."},
    "base": {"probability": 0.5, "target_price_12m": 26.0, "basis": "ROE settles toward management's 15%+ target (H2 2025 transcript [OV]) and P/B + ROE value of 21.99 to 27.10 [fact sheet Fair value] caps the price near today's level, above the blended base 19.58 because ROE has structurally improved."},
    "bear": {"probability": 0.25, "target_price_12m": 19.58, "basis": "Pricing softens, ROIC slips from its 16.1% 2-year high [RA-T] and P/B de-rates from 2.4x toward its 5y range [RA], landing on the mechanical base fair value 19.58; not the 9.15 bear, which assumes a full return to FY2022 returns."}
  },
  "entry_price": 16.64,
  "entry_basis": "valuation file: base 19.58 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
