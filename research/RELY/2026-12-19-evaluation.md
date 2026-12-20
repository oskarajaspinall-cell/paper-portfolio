# Evaluation: Remitly Global (RELY) — 2026-12-19
## Bear case
The cheapness argument has largely been spent: the stock is up 84.5% over 12 months and sits 21.1% above its 200-day average, so the valuation support now comes as much from trend as from discount; if growth slows from the guided high-teens for 2027, an extended price de-rates [Likely]. It already trades at a premium to WU, PYPL and Wise on every multiple (EV/EBITDA +158%) [Certain]. The fair value comes from EV/Revenue alone because the DCF failed on a short history, so its base of 31.39 is low-reliability [Certain]. ROIC of 51.9% is flattered by a young profit base and thin invested capital [Likely]. The moat is moderate: Wise, banks and stablecoin rails can match price, and take-rate compression would hit the 62.5% gross margin [Guessing]. Shares outstanding still rise 2.75% a year despite the buyback [Certain]. US remittance-tax and immigration policy is an unquantified send-side risk [Guessing].

## Bull case
Every quality metric is at or near its 2-year high: TTM operating margin 13.0% from 2.2% a year earlier, FCF margin 20.8% from 11.1%, ROIC 51.9% [Certain]. Earnings are cash-backed (FCF conversion 108.5%) and the balance sheet is net cash (net debt/EBITDA -2.45x, Altman Z 7.69) [Certain]. At P/FCF 14.5x, the 10% point of its own 5-year range, with a 6.91% FCF yield, the price does not assume the margin step-up continues [Likely]. Q3 2026 set records and FY26 guidance was raised; the early 2027 view is high-teens growth with further margin expansion [Likely]. The buyback authorisation was raised to $500M and the CEO bought shares on 30 Nov 2026 [Likely]. Demand is largely non-discretionary and beta is 0.46 [Likely]. The base fair value of 31.39 still sits above the price [Certain].

## Decision
```json
{
  "ticker": "RELY",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling: ROIC, operating margin and FCF margin all rose over the last year and sit at or near their 2-year highs [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Take-rate compression from Wise, banks or stablecoin rails that stalls the margin expansion; with the price 21.1% above its 200-day average, a growth slowdown would also de-rate the multiple. The macro overlay's country risk is unverified rather than adverse, so it is not the key risk.",
    "veto": null
  },
  "thesis": "A net-cash, newly profitable digital remitter with margins at record levels and a 6.91% FCF yield still trades low in its own P/FCF range, below its base fair value.",
  "rationale": "Fundamentals have kept improving since the November HOLD and the balance sheet is net cash, but much of the discount has closed after the rally and the fair value rests on one method. The thesis is intact, so we keep the 7% core position; this is not a case for adding.",
  "price_at_decision": 26.68,
  "price_date": "2026-12-18",
  "research_note": "research/RELY/2026-12-19.md",
  "triggers": [
    {"text": "TTM operating margin falls below 8%, reversing most of the step-up from 2.2% a year earlier to 13.0%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 8}},
    {"text": "TTM FCF margin falls below 12%, losing the cash-conversion leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "Gross margin falls below 58%, signalling take-rate compression from competition.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 58}},
    {"text": "ROIC falls below 25%, showing the profit step-up was not durable.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}}
  ],
  "scenarios": {
    "bull": {"probability": 0.3, "target_price_12m": 34.0, "basis": "High-teens 2027 growth with further margin expansion carries the price to the mechanical bull fair value of 33.95 on EV/Revenue [fact sheet Fair value; Q3 2026 transcript OV]."},
    "base": {"probability": 0.45, "target_price_12m": 31.39, "basis": "Margins hold near the TTM 13.0% operating level and EV/Sales stays below its 5y median of 3.3x, consistent with the base fair value of 31.39 [RA, fact sheet Fair value]."},
    "bear": {"probability": 0.25, "target_price_12m": 18.0, "basis": "Growth slows and the extended price de-rates, with P/FCF falling to its 5y low of 9.8x on TTM FCF [RA, CF], above the mechanical bear of 15.83 because the company is net cash."}
  },
  "entry_price": null,
  "entry_basis": "Held at conviction 4: the entry price applies only to a holding at conviction 3 or below.",
  "replaces": null,
  "replacement_reason": null
}
```
