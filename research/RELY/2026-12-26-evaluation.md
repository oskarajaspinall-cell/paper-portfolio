# Evaluation: Remitly Global (RELY) — 2026-12-26
## Bear case
The headline returns flatter: TTM ROIC of 51.9% and net margin of 19.1% include a discrete $140.6M valuation-allowance release [company-reported], so P/E 16.5x understates the true multiple and EV/EBITDA of 20.3x sits far above the 6.4x peer median [Certain]. The valuation points come from trend strength, not a deep discount: after a +89.8% year the price is 23.2% above its 200-day average, and if the guided slowdown to high-teens 2027 revenue growth arrives with any take-rate pressure, the stock de-rates toward the 15.83 bear fair value [Likely]. Remittance is price-competitive (Wise, Western Union, banks) [Likely]; US senders are 67.4% of revenue [company-reported], exposing it to US immigration and tax policy, which the 10-Q lists as risks [Likely]. Shares still rose 2.75% YoY despite buybacks, and an Australian AML inquiry remains unquantified [Certain]. The fair value rests on EV/Revenue alone [Certain].
## Bull case
The business is working: operating margin rose to 13.0% TTM from 2.2% a year earlier, FCF margin to 20.8% and gross margin to 62.5%, all at or near their two-year highs [Certain]. Q3 delivered record revenue with FY2026 guidance raised, and management expects 50 bps of normalized EBITDA margin expansion in 2027 [Likely]. The balance sheet is net cash (net debt/EBITDA -2.45x, Altman Z 7.69) and FCF yield is 6.73% [Certain]. Against its own history the stock is not stretched: P/FCF 14.9x sits at 11% of its five-year range versus a 42.3x median, EV/Sales at 26% [Certain]. The board lifted the buyback authorisation to $500M and the CEO bought $1.09M of stock in the open market after the post-earnings dip [Certain]. Beta of 0.46 and a disbursement network with compliance scale give a narrow but real moat [Likely].
## Decision
```json
{
  "ticker": "RELY",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A net-cash, newly profitable digital remitter with record margins and a 6.73% FCF yield, still low in its own P/FCF range and below its base fair value, whose margin expansion has room to run.",
  "rationale": "Thesis intact and strengthening since the 2026-12-19 HOLD: margins and FCF at or near highs, net cash, buyback plus CEO buying. Upside to the value blend is modest after the run, so hold at size rather than add; the extended price and tax-flattered returns argue against adding.",
  "price_at_decision": 27.39,
  "price_date": "2026-12-24",
  "research_note": "research/RELY/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "No quality metric is falling: ROIC, ROCE, operating and FCF margin all rose over the last year (RA-T, IS-T, CF-T); FCF margin is 20.8% versus a 21.4% two-year high, a small gap.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Take-rate compression from Wise, Western Union and banks, or a US immigration/remittance policy change hitting US senders (67.4% of revenue [company-reported]), slowing growth while the price sits well above its 200-day average after a strong year, which would de-rate the shares. Receive-country FX (peso, rupee) is not the key risk: the overlay finds the moves modest and revenue is booked in send markets.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 8%, reversing most of the step-up to 13.0%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 8}},
    {"text": "TTM FCF margin falls below 12%, losing the cash-conversion leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "Gross margin falls below 58%, showing take-rate pressure.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 58}},
    {"text": "Share count growth YoY rises above 4%, showing dilution outrunning the buyback.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 4}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 37.0, "basis": "High-teens revenue growth with margin expansion lets EV/Sales rerate from 2.8x toward its 3.3x five-year median [RA], above the 33.95 EV/Revenue bull fair value because that value omits the 2027 growth."},
    "base": {"probability": 0.55, "target_price_12m": 31.39, "basis": "Growth slows to the guided high-teens and EV/Sales holds near its current position, matching the EV/Revenue base fair value of 31.39 [fact sheet Fair value]."},
    "bear": {"probability": 0.2, "target_price_12m": 16.0, "basis": "Take-rate pressure or a US policy shock on senders de-rates EV/Sales toward its 1.5x five-year low [RA], near the 15.83 bear fair value."}
  },
  "entry_price": 26.68,
  "entry_basis": "valuation file: base 31.39 x 0.85; the level at which this same evidence would carry a full discount rather than trend-strength valuation points.",
  "replaces": null,
  "replacement_reason": null
}
```
