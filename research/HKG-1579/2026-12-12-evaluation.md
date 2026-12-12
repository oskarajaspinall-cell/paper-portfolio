# Evaluation: Yihai International Holding Ltd. (HKG:1579) — 2026-12-12
## Bear case
The price has already run: up 45.6% over 12 months, 16.9% above its 200-day average, RSI 65.2 [Certain]. The mechanical base fair value is HKD 14.61 against a 17.85 close, and the reverse DCF needs 15.9% year-one revenue growth from a mature condiment maker [Likely]. If growth slows, an extended price de-rates toward the DCF leg (11.58) [Likely]. Over five fiscal years ROIC fell from 39.1% to 31.2%; the last-12-month rebound to 33.3% (and operating margin to 20.1%) is a recovery to the 2021 level, so margins now sit at the top of their range and may mean-revert [Likely]. Dependence on the Haidilao channel is unverified and cuts both ways [Guessing]. China consumer demand and regulation remain unpriced tail risks; the macro overlay found no verified policy event [Likely]. It trades at a premium to peers on P/E and EV/EBITDA [Certain].
## Bull case
A net-cash (net debt/EBITDA -1.02x), high-return business: TTM ROIC 33.3%, operating margin 20.1%, FCF conversion 91.8% [Certain]. The last 12 months reverse the five-year ROIC decline, with operating margin up from 16.7% to 20.1% and FCF margin up from 10.3% to 12.0%, so the dip looks like a temporary trough, not a broken model [Likely]. On its own history it is cheap: P/E at the 14th and EV/EBITDA at the 9th percentile of the 5y range, P/FCF at the 1st, FCF yield 5.63% [Certain]. The uptrend is real (50-day above 200-day by 4.7%) and beats SPY by +35.5pp over 3 months [Certain]. Insiders own 47.10%, aligning management [Likely]. The P/E fair-value leg (20.68) supports upside if margins hold [Likely].
## Decision
```json
{
  "ticker": "HKG:1579",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC rose from 26.3% to 33.3% TTM (RA-T) and operating margin from 16.7% to 20.1% (IS-T); the 5-year fiscal ROIC decline is a trough already recovered, with net cash intact (-1.02x, BS).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Margin mean-reversion with an extended price: margins sit at the top of their 5y range and the price is 16.9% above its 200-day after a 45.6% rise, so slower growth would de-rate it toward the DCF leg. China country risk is not the key risk: the overlay finds CNY stable and no verified policy event, and the 3.5% premium is already in the fair value.",
    "veto": null
  },
  "thesis": "A net-cash, 30%+ ROIC Chinese condiment maker whose margins have recovered, trading cheap to its own history but above its mechanical base fair value after a strong run.",
  "rationale": "Quality, balance sheet and the recovery are strong, but the price sits above base fair value after a 45.6% rise, so the scorecard does not reach the buy bar. Good but not compelling: AVOID, watch the entry price.",
  "price_at_decision": 17.85,
  "price_date": "2026-12-11",
  "research_note": "research/HKG-1579/2026-12-12.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 16%, ending the margin recovery.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 16}},
    {"text": "ROIC (TTM) falls below 25%, back under the 2025 trough.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "Net debt/EBITDA (debt less cash, balance sheet) turns positive, ending the net-cash position."},
    {"text": "FCF conversion (FCF/NI) falls below 60% for a full fiscal year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 20.83, "basis": "Margins hold at the recovered TTM level and the P/E stays near the P/E fair-value leg, matching the mechanical bull fair value (fact sheet Fair value, RA, IS)."},
    "base": {"probability": 0.5, "target_price_12m": 16.5, "basis": "Earnings hold but the multiple drifts from 16.3x toward the lower part of its range as momentum fades, landing between the price and the base fair value 14.61 (fact sheet Fair value, RA)."},
    "bear": {"probability": 0.25, "target_price_12m": 11.58, "basis": "Margins revert from the top of their range and growth slows, de-rating the stock to the DCF base leg 11.58 (fact sheet Fair value, IS-T)."}
  },
  "entry_price": 12.42,
  "entry_basis": "valuation file: base 14.61 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
