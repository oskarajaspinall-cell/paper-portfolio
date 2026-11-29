# Evaluation: B3 S.A. - Brasil, Bolsa, Balcão (BVMF:B3SA3) — 2026-11-29
## Bear case
The mechanical base fair value of 12.43 BRL sits 28.2% below the 17.31 close, and the reverse DCF needs 11.2% year-1 revenue growth from a cyclical volume business [Certain]. P/B of 4.6x is above its 5y maximum of 4.1x [Certain]. The trend case is thin: the price is only +2.3% above its 200-day average and -3.1% below its 50-day, so an extended multiple risks a de-rating if turnover slows [Likely]. The macro overlay tilts toward bear: BRL per USD rose 0.918 in a month and the VIX is 26.8, a direct hit to foreign flows and to a USD holder [Likely]. A 24.28 high (2026-10-05) and 11.83 low (2026-10-26) are unexplained and may be a data artefact, so the trend inputs are suspect [Likely]. The FCF margin is 37.8pp below its 2-year high, though that high reflects lumpy FY2024 cash timing [Certain].

## Bull case
B3 is Brazil's single exchange plus clearing house, with switching costs and network effects that are hard to replicate [Likely]. TTM ROIC is 27.5%, up from 24.7% a year earlier, so the 5-year "falling" ROIC label reflects a 2022-23 trough that has reversed [Certain]. Operating margin is 65.6%, net debt/EBITDA -0.11x and FCF conversion 114.1% of net income [Certain]. The share count fell 3.96% YoY through buybacks and the FCF yield is 7.56% [Certain]. On P/E of 15.4x it trades 45% below exchange peers and at its own 5y median [Certain]. Q3 revenue and recurring earnings grew on higher trading activity (https://stockanalysis.com/quote/bvmf/B3SA3/transcripts/673421-q3-2026/) [Likely]. Selic easing to 13.75% would lift turnover and the multiple [Likely].

## Decision
```json
{
  "ticker": "BVMF:B3SA3",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Fiscal-year ROIC fell from 26.1% (FY2021) to 22.6% (FY2025) but TTM ROIC is 27.5% vs 24.7% a year earlier [RA-T]; the FCF-margin fall vs 96.7% at FY2024 reflects lumpy cash timing (FY2022 and FY2024 FCF conversion above 200% of net income) [CF,IS], not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brazil risk-off (BRL weakness, foreign outflows) cuts trading volumes and de-rates a multiple already at the top of its P/B range; macro overlay tilt toward bear.",
    "veto": {"code": "data_conflict", "reason": "Price history shows a 24.28 high (2026-10-05) and 11.83 low (2026-10-26) around a 17.31 close, unexplained by the note or overlay; ATR, momentum and trend-strength inputs may be corrupted."}
  },
  "thesis": "A high-return, net-cash Brazilian exchange monopoly at its own median P/E, but priced above its mechanical fair value with unreliable price data and a bearish macro tilt.",
  "rationale": "Quality is excellent and ROIC is rising, but the price sits above the base fair value, the trend case rests on price data that looks corrupted, and the macro overlay leans bear on BRL and flows. Good but not compelling: AVOID, watch for an entry nearer fair value.",
  "price_at_decision": 17.31,
  "price_date": "2026-11-27",
  "research_note": "research/BVMF-B3SA3/2026-11-29.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 18%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 18}},
    {"text": "Operating margin (TTM) falls below 58%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 58}},
    {"text": "Debt/EBITDA (statistics page) rises above 3x, signalling leverage-funded returns", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3}},
    {"text": "TTM revenue declines year on year for two consecutive quarters, signalling lost share or volume"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 20.60, "basis": "P/E bull fair value 20.60 BRL [IS,RA,ST] as Selic easing lifts turnover and the multiple moves toward its 5y max of 19.3x [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 17.52, "basis": "P/E base fair value 17.52 BRL [IS,RA,ST], the multiple holding near its 5y median 15.5x [RA] on rising earnings; above the DCF base 12.43 because DCF on a 3.0% country premium understates a net-cash compounder."},
    "bear": {"probability": 0.35, "target_price_12m": 12.43, "basis": "DCF base fair value 12.43 BRL [valuation] if BRL weakness and risk-off cut flows; probability raised for the macro overlay's small toward-bear tilt (research/BVMF-B3SA3/2026-11-29-macro.md)."}
  },
  "entry_price": 10.57,
  "entry_basis": "valuation file: base 12.43 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
