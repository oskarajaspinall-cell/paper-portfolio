# Evaluation: Solar Industries India Limited (NSE:SOLARINDS) — 2026-11-28
## Bear case
The price already discounts the bull case. EV/EBITDA is 49.6x, at 86% of its 5y range and well above the 34.1x peer median, and EV/Sales of 13.9x is above its 5y max [Certain]. The mechanical base fair value is 7,536.94 INR against a 19,450.00 close, and the bull value is barely above the price [Certain]. Growth is not turning into cash: TTM FCF margin fell from 8.2% to -3.4% and FCF yield is -0.24% [Certain], with heavy capex the likely cause [Guessing]. The debt-funded Omnia acquisition adds integration and leverage risk just as cash generation has stalled [Likely]. ROIC sits 2.9pp below its 2-year high, a plateau [Likely]. At an extended multiple, any slowdown in defence orders or a supply-chain hiccup, which management itself flagged, risks a sharp de-rating [Likely].
## Bull case
This is a high-quality business that is working. TTM ROIC is 32.0%, ROE 35.1%, and operating margin rose from 17.4% to 25.6% since FY2022 [Certain], while ROIC is up 5.1pp year on year [Certain]. Licensing and qualification barriers in explosives and defence give a narrow moat [Likely]. Q2 results drove a +6.6% reaction on 2.0x volume that held fully, and management expects to exceed FY27 guidance [Likely]. The balance sheet is conservative at 0.36x net debt/EBITDA, with no dilution [Certain]. The trend is healthy: 11.5% above the 200-day average, +44.5% over 12 months [Certain]. If capex converts, the negative FCF is a temporary investment phase [Likely].
## Decision
```json
{
  "ticker": "NSE:SOLARINDS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "temporary", "decline_evidence": "FCF margin fell to -3.4% TTM while ROIC and operating margin rose year on year; management flagged significant CapEx plans (https://stockanalysis.com/quote/nse/SOLARINDS/transcripts/551309-q4-25-26/), so investment rather than a broken model is the likely cause, though unproven.", "moat": "narrow", "key_risk": "high", "key_risk_text": "De-rating from an extended multiple (EV/Sales above its 5y max, EV/EBITDA near its 5y high) if defence orders slow or capex and the debt-funded Omnia deal fail to convert to cash.", "veto": null},
  "thesis": "An exceptional-return explosives and defence franchise whose price already discounts its bull case while growth is not yet converting to free cash flow.",
  "rationale": "Quality and direction are strong, but valuation earns nothing: no discount to fair value and no trend-strength credit with a negative FCF yield. Good but not compelling, so AVOID; cash is acceptable.",
  "price_at_decision": 19450.00,
  "price_date": "2026-11-27",
  "research_note": "research/NSE-SOLARINDS/2026-11-28.md",
  "triggers": [
    {"text": "TTM ROIC falls below 25% (ratios page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "TTM operating margin falls below 21%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 21}},
    {"text": "Net debt / EBITDA rises above 2.0x, e.g. after the Omnia deal.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "TTM FCF margin still negative after two more quarterly reports: growth not converting to cash."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 22700, "basis": "Results beat FY27 guidance as management expects (Q2 transcript) and EV/EBITDA holds near its 5y max of 53.5x [RA], retesting the 52-week high [HI]; consistent with the mechanical bull value of 20,158.61 plus earnings growth."},
    "base": {"probability": 0.45, "target_price_12m": 18000, "basis": "EBITDA growth is partly offset by EV/EBITDA drifting toward its 5y median of 42.1x [RA]; above the mechanical base of 7,536.94 because that EV/EBITDA method ignores the improved ROIC and order book."},
    "bear": {"probability": 0.30, "target_price_12m": 11646, "basis": "FCF stays negative and the Omnia deal adds leverage, de-rating EV/EBITDA toward its 5y low of 25.7x [RA], back to the 52-week low [HI]; above the mechanical bear of 4,545.46 as earnings keep growing."}
  },
  "entry_price": 6406.40,
  "entry_basis": "valuation file: base 7,536.94 x 0.85; price is the main obstacle, though negative FCF conversion must also resolve.",
  "replaces": null,
  "replacement_reason": null
}
```
