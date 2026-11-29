# Evaluation: Copa Holdings (CPA) — 2026-11-29
## Bear case
Profitability is turning down. Over the last 12 months ROIC fell from 19.9% to 16.8% and operating margin from 22.8% to 18.5%, 4.4pp below its 2-year high [Certain]. The cause is fuel: Q2 saw an 85% fuel cost surge, and management guided a full-year operating margin below the TTM level [Likely]. If fuel stays high, this is a lower plateau, not a dip [Guessing]. Airlines have thin moats; Copa's Tocumen hub is narrow protection against fuel, Latin American currencies and demand [Likely]. Leverage is rising (net debt/EBITDA 1.19x from 0.86x) to fund fleet growth, and FCF conversion was only 12.4% in FY2025 [Certain]. The mechanical base fair value of 139.71 is below the 153.51 close [Certain], though unreliable. The price is 15.2% above its 200-day average after a +28.1% year; if growth or margins slow, an extended price risks a de-rating [Likely]. Country mix is [data unavailable].
## Bull case
This is an unusually good airline that is working. FY2025 ROIC was 20.5% and ROE 26.1%, far above typical airline returns [Certain]. Q3 beat expectations, traffic grew faster than capacity so load factor rose, and the stock gained 5.5% on 2.5x volume after results [Certain]. FCF margin rose to 9.9% TTM from 7.0% a year earlier, and FCF yield is 6.76% [Certain]. Earnings multiples are low: P/E 10.0x sits at the 5% point of its 5-year range and 41% below peers; EV/EBITDA 6.7x is 31% below peers [Certain]. The margin fall is fuel-driven, not lost share: capacity is growing double digits with traffic keeping up [Likely]. The balance sheet stays sound at 1.19x net debt/EBITDA, and the share count is shrinking [Certain]. Relative strength vs SPY is +20.9pp over 12 months [Certain].
## Decision
```json
{
  "ticker": "CPA",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and operating margin fell over the last 12 months as fuel costs surged (Q2 2026 transcript: 85% fuel cost surge, /stocks/cpa/transcripts/669195-q2-2026/ [OV]) while traffic outgrew capacity and Q3 beat (/stocks/cpa/transcripts/726515-q3-2026/ [OV]); FCF margin rose and net debt/EBITDA is 1.19x [BS,IS]: a cost-cycle squeeze with the balance sheet intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Jet fuel stays high and Latin American demand softens, keeping margins on the lower plateau; with the price 15.2% above its 200-day average after a +28.1% year, that would bring a de-rating.",
    "veto": null
  },
  "thesis": "A high-return, low-cost Panama hub airline trading at low earnings multiples whose margin squeeze is fuel-driven and temporary.",
  "rationale": "Quality and trend are strong and multiples low, but returns are falling on fuel, the moat is narrow in a cyclical industry and fair value does not show a discount. The scorecard does not reach the buy bar; cash is acceptable.",
  "price_at_decision": 153.51,
  "price_date": "2026-11-27",
  "research_note": "research/CPA/2026-11-29.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "ROIC (TTM) falls below 12%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Debt/EBITDA (statistics page) rises above 3.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
    {"text": "FCF margin (TTM) falls below 5%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 185, "basis": "Fuel eases and margins recover toward FY2025's 22.6% [IS], with P/E 10.0x re-rating part way toward the 16.9x peer median [RA,P:DAL]; below the unreliable mechanical bull of 340.04."},
    "base": {"probability": 0.5, "target_price_12m": 150, "basis": "Margins hold near TTM 18.5% [IS] and multiples stay near today's, in line with the through-cycle DCF base of 149.26 [fact sheet fair value]."},
    "bear": {"probability": 0.25, "target_price_12m": 110, "basis": "Fuel keeps margins on the lower plateau and EV/EBITDA returns to its 5y median 5.5x [RA], near the EV/EBITDA method range of 90.27 to 120.62; above the mechanical bear of 37.90, which the methods' disagreement makes unreliable."}
  },
  "entry_price": 118.75,
  "entry_basis": "valuation file: base 139.71 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
