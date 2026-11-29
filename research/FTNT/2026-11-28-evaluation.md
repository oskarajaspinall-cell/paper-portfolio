# Evaluation: Fortinet, Inc. (FTNT) — 2026-11-28
## Bear case
The price of 139.48 sits above even the mechanical bull fair value of 120.15, and the reverse DCF needs 24.7% year-one revenue growth just as management says H2 2026 product growth normalizes after outsized H1 gains [Certain]. The 21.3% fall on 2026-10-29 shows how a growth miss de-rates a 45.6x P/E stock; a second slowdown could do it again [Likely]. ROCE has fallen from 44.2% to 37.8% over the last year, and the TTM FCF margin of 43.5% runs well above the falling fiscal-year trend, so cash flow is likely flattered by timing (deferred revenue, lower capex) and real-estate spend is a flagged drag [Likely]. The 10-Q adds memory-chip purchase commitments, a slowing-growth risk and securities class actions [Certain]. Price is 12.0% below the 50-day and 3-month momentum is -19.3%: the uptrend is damaged, and a 3.35% FCF yield gives little floor [Likely].

## Bull case
This is a top-tier business: TTM ROIC 37.2%, operating margin 32.9% (up 11.2pp over five years), gross margin 79.7% and net cash (net debt/EBITDA -1.54x) [Certain]. The ASIC-based price/performance edge and a renewing subscription base form a durable moat [Likely]. ROIC and operating margin are still rising on a rolling 12-month basis, so the ROCE dip is a denominator/mix effect rather than eroding economics [Likely]. On its own history the stock is cheap: P/E, EV/EBITDA and P/FCF sit low in their 5-year ranges, and peers trade far higher [Certain]. Shares are down 3.66% YoY from buybacks, services growth is guided higher in 2027, and sector M&A (CrowdStrike–Zscaler) shows what buyers pay for security assets [Likely]. The price still holds above its 200-day average [Certain].

## Decision
```json
{
  "ticker": "FTNT",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin are all higher than a year earlier on the rolling TTM view [RA-T, IS-T, CF-T]; only ROCE fell (44.2% -> 37.8%), which the scorecard does not use.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Product growth normalizing after H1 gains (BMO transcript, 10-Q slowing-growth risk) against a price that needs 24.7% year-one growth: another miss de-rates the multiple, as on 2026-10-29.",
    "veto": null
  },
  "thesis": "An exceptional, net-cash security franchise whose price already discounts growth its normalizing product cycle may not deliver.",
  "rationale": "Quality and balance sheet are excellent, but the price is above the mechanical bull fair value, the reverse DCF needs growth well above a normalizing product cycle, and the uptrend broke on the October miss. Good but not compelling at this price: AVOID, watch for a lower entry.",
  "price_at_decision": 139.48,
  "price_date": "2026-11-27",
  "research_note": "research/FTNT/2026-11-28.md",
  "triggers": [
    {"text": "TTM gross margin falls below 76%, near the FY2021-23 range, showing ASIC price/performance edge eroding.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 76}},
    {"text": "TTM operating margin falls below 28%, reversing most of the post-FY2023 expansion.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "TTM ROIC falls below 28%, under the FY2022 level, showing returns eroding.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 28}},
    {"text": "Net debt/EBITDA on the ratios page rises above 0x (net cash lost), e.g. a debt-funded acquisition."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 175, "basis": "Services growth reaccelerates in 2027 (BMO transcript) and the P/E holds near its 5y median 41.5x [RA] on rising TTM earnings [IS], above the mechanical bull 120.15 because the DCF ignores the low position of P/E in its own range."},
    "base": {"probability": 0.5, "target_price_12m": 130, "basis": "Product growth normalizes as guided while margins hold; the multiple drifts down toward the EV/Revenue bull value of 129.96 [valuation file], still above the DCF base 81.34 since history multiples show the market pays more for this quality."},
    "bear": {"probability": 0.25, "target_price_12m": 92, "basis": "A further growth miss repeats the 2026-10-29 de-rating (Reuters URL in note) toward the EV/Revenue bear value of 91.32 [valuation file]."}
  },
  "entry_price": 73.19,
  "entry_basis": "valuation file: base 86.11 x 0.85.",
  "replaces": null,
  "replacement_reason": null
}
```
