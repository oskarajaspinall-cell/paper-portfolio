# Evaluation: Bank Hapoalim B.M. (TLV:POLI) — 2026-12-27
## Bear case
The price already capitalises peak returns. P/E is 11.0x, above its own 5y max of 9.7x, and P/B is 1.5x, at the top of its 0.8x–1.5x range [Certain] (RA). ROE has already rolled from 16.0% in FY2025 to 13.8% TTM [Certain] (RA), and management cites lower rates and CPI pressuring financing income plus the special bank tax [Likely] (Q3 2026 transcript, OV). If rates keep falling, earnings drift lower while the multiple sits at a 5y high: a de-rating toward the 7.6x median P/E is the natural risk [Likely]. The best-fit P/B+ROE method's base of 7,834.71 is barely above the close [Certain]. Israel country risk (shekel, rate path, politics, bank tax) cannot be verified from official data [Certain] (macro overlay). The FCF margin's swing from -39.4% to 67.0% over the last year is bank working-capital noise, not a real trend [Likely]. Piotroski F is 4 [Certain] (ST).
## Bull case
A domestic banking oligopoly with a low-cost deposit base [Likely]. ROE rose from 11.9% in FY2021 to 13.8% TTM, and net margin from 31.5% to 39.2% [Certain] (RA, IS). Nine-month profit and a 14% ROE came with strong credit growth, low NPLs and a 50% payout [Likely] (Q3 2026 transcript). Shares outstanding fell 0.96% YoY [Certain] (ST). Beta is 0.37 [Certain], and the stock is above both its 50-day and 200-day averages [Certain] (HI). It trades in line with peers on P/B (1.5x) and close to the peer P/E of 10.4x [Certain]. If the bank tax lapses and credit growth holds, ROE could return toward 16% and support a re-test of the 8,498.00 52-week high [Guessing].
## Decision
```json
{
  "ticker": "TLV:POLI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. The 5y FCF-margin decline is bank working-capital noise (FY2025 -0.6%, TTM 67.0%, rising over the last 12 months) [CF, IS-T], not a business decline.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating: P/E sits above its 5y max and P/B at its 5y max while falling rates and the special bank tax press ROE; a slower earnings path would compress the multiple. Israel country risk is unverified (macro overlay); the bank tax is the country-risk element that touches the business, and it is part of this key risk rather than a separate one, since the shekel and rate path cannot be shown to be adverse.",
    "veto": null
  },
  "thesis": "A solid Israeli bank whose rising ROE and payout are already priced at the top of its own valuation history, leaving little margin of safety.",
  "rationale": "Quality and direction are solid, but valuation sits at its 5y highs with ROE easing on lower rates and the bank tax, the fair value is unreliable and there is no trend strength. The scorecard gives conviction 2: AVOID.",
  "price_at_decision": 7580.00,
  "price_date": "2026-12-25",
  "research_note": "research/TLV-POLI/2026-12-27.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 11%, showing the return improvement has reversed.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 11}},
    {"text": "Net (profit) margin (TTM) falls below 33%.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 33}},
    {"text": "Shares outstanding rise more than 2% YoY, signalling dilution or capital stress.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 2}},
    {"text": "Management cuts the 50%-60% capital-return target or reports a material rise in NPLs in a quarterly release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 8498.00, "basis": "ROE returns toward the FY2025 16.0% [RA] as the bank tax fades and P/B holds at its 1.5x 5y max, re-testing the 52-week high of 8,498.00 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 7834.71, "basis": "P/B + sustainable ROE (the best-fit method) base value of 7,834.71 [fact sheet fair value]; the blended value is flagged unreliable because the DDM disagrees, so the bank-appropriate method is used alone."},
    "bear": {"probability": 0.25, "target_price_12m": 6039.31, "basis": "P/B + ROE bear value of 6,039.31 [fact sheet fair value]: lower rates and the bank tax keep ROE near 13.8% TTM [RA] and the multiple falls back from its 5y high toward the 1.0x median P/B [RA]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
