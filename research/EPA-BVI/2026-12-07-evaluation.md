# Evaluation: Bureau Veritas SA (EPA:BVI) — 2026-12-07
## Bear case
The price already sits above the mechanical base fair value (31.33 vs 32.76), so the return depends on trend, not discount [Certain]. That trend is stretched: 18.6% above the 200-day average, RSI 76.3, P/E 29.1x at 79% of its 5y range and P/B above its 5y maximum [Certain]. Part of the last leg is the 2026-11-25 jump (+6.6% on 3.5x volume) on Advent bid rumours that the company denied; if no bid comes, that premium can unwind [Likely]. ROIC fell over the last 12 months (21.4% to 19.9%) and net margin slipped to 7.5%, as bolt-on M&A such as Topo Solutions enlarges the capital base [Likely]; faster M&A under the next LEAP phase could keep diluting returns [Guessing]. An extended price on a business growing near the 4.9% the reverse DCF implies risks a de-rating if organic growth slows [Likely].
## Bull case
A high-return, regulation-mandated TIC franchise: ROIC 19.9%, ROE 32.9%, operating margin 15.6%, FCF conversion 165.8% of net income, Piotroski 8 [Certain]. The 12-month ROIC dip looks like acquisition capital rather than erosion: ROCE rose from 23.7% to 24.8% and operating margin from 14.6% to 15.6% over the same year [Likely]. Q3 organic growth accelerated to 6.2% with guidance reaffirmed (transcript, fact sheet news) [Likely]. Versus peers it is cheaper on every multiple (EV/EBITDA -18%, P/FCF -15%), EV/EBITDA sits low in its own range at 12.2x, and FCF yield is 5.78% [Certain]. Buybacks cut the share count 1.00% and leverage is moderate at 1.71x [Certain]. Private-equity interest signals strategic value and may put a floor under the price [Guessing].
## Decision
```json
{
  "ticker": "EPA:BVI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only TTM ROIC is falling (21.4% to 19.9%) while ROCE rose 23.7% to 24.8% and operating margin 14.6% to 15.6% over the same 12 months [RA-T, IS-T]; consistent with bolt-on acquisitions (Topo Solutions, 2026-11-23) enlarging invested capital, not lost share or pricing.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "De-rating of an extended price: the stock trades above base fair value with RSI 76.3 and part of the recent move rests on denied Advent bid rumours; if no bid materialises or organic growth slows, the multiple can compress. Macro overlay is context only with no adverse country risk.",
    "veto": null
  },
  "thesis": "A high-return, regulation-mandated TIC compounder trading at a peer discount, but already above its base fair value after a rumour-boosted run.",
  "rationale": "Quality and cash conversion are strong and the ROIC dip looks acquisition-driven, but the price sits above base fair value, momentum is extended and partly rumour-driven. The scorecard does not reach the buy bar; good but not compelling, so AVOID and watch the entry price.",
  "price_at_decision": 32.76,
  "price_date": "2026-12-04",
  "research_note": "research/EPA-BVI/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 17%, showing M&A is diluting returns structurally", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 17}},
    {"text": "Operating margin (TTM) falls below 14%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 14}},
    {"text": "FCF margin (TTM) falls below 10%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA rises above 2.5x, e.g. from debt-funded M&A", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 38.20, "basis": "Organic growth stays above the 4.9% the reverse DCF implies and margins hold, lifting value to the fair-value bull of 38.20 [fact sheet Fair value; Q3 transcript OV]."},
    "base": {"probability": 0.5, "target_price_12m": 31.33, "basis": "Delivery in line with what is priced and the rumour premium fades, leaving the price near the base fair value of 31.33 [fact sheet Fair value; note section 6]."},
    "bear": {"probability": 0.25, "target_price_12m": 23.99, "basis": "Organic growth slows and P/E de-rates from 29.1x toward its 5y median of 23.1x [RA], consistent with the fair-value bear of 23.99."}
  },
  "entry_price": 26.63,
  "entry_basis": "valuation file: base 31.33 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
