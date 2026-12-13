# Evaluation: Goldwin Inc. (TYO:8111) — 2026-12-13
## Bear case
Returns are rolling over and nobody has explained why [Certain]: TTM ROIC fell from 26.3% to 23.2% in a year, 6.2pp below its 2-year high, ROCE from 19.7% to 17.1%, and FCF margin sits at 14.7% against a 17.0% peak [RA-T, CF-T]. The note did not read the Q2 filings, so the cause of a -27.2% 12-month fall is unconfirmed [Certain]. The franchise leans on The North Face, a licensed brand; a licensor repricing or reclaiming it would remove the core of the returns, and its terms are undisclosed [Likely]. Demand may have been flattered by inbound tourist spending in Japan that can fade [Guessing]. The reverse DCF already implies -3.1% growth, yet a cheap multiple on peaking earnings can stay cheap [Likely]. The price is below its 200-day average, so there is no trend support [Certain]. Yen weakness may lift import costs (macro overlay, context only) [Guessing].
## Bull case
A net-cash (-2.00x net debt/EBITDA), high-return business trading below its own 5-year valuation floor [Certain]: EV/EBITDA 6.9x against a 9.1x minimum, P/E 12.6x at the bottom of its range, P/FCF 14.2x with a 7.03% FCF yield [RA, ST]. Margins are holding: gross margin 53.6% is at a five-year high and operating margin only -0.4pp in twelve months, so the ROIC slide looks like a growing capital base rather than lost pricing power [Likely]. Piotroski F 7 and Altman Z 8.50 confirm balance-sheet strength [Certain]. The mechanical base fair value of 2,916.76 sits well above the price, and the price implies shrinking revenue for a brand portfolio whose gross margin has been flat at 52-53% for five years [Likely]. Low beta (0.48) limits drawdown in a weak market [Certain].
## Decision
```json
{
  "ticker": "TYO:8111",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-margin Japanese outdoor-apparel franchise priced below its own 5-year valuation floor, if falling returns stabilise.",
  "rationale": "Cheap on every own-history multiple with stable margins, but ROIC and ROCE are falling for an unconfirmed reason, the licence dependence is unquantified and the price has no trend support.",
  "price_at_decision": 2107.00,
  "price_date": "2026-12-11",
  "research_note": "research/TYO-8111/2026-12-13.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC, ROCE and FCF margin fell over the last year [RA-T, CF-T], but gross margin rose to 53.6% and operating margin moved only -0.4pp [IS-T] while net cash grew (-2.00x net debt/EBITDA [BS,IS]): returns diluted by a larger capital base, not lost pricing power. Cause not confirmed in filings (note section 6).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Licensed-brand dependence (chiefly The North Face, note section 2): an unfavourable licence change would cut the returns that drive the thesis; terms undisclosed, judged moderately likely over the life of the thesis. Macro is context only (no adverse country risk in the overlay).",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC (ratios page) falls below 18%, showing the return decline is structural.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 18}},
    {"text": "TTM operating margin falls below 15%, showing pricing power is eroding.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "Gross margin falls below 50%, breaking the five-year 52-53% band.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 50}},
    {"text": "The company discloses termination or adverse renegotiation of The North Face licence."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 2916.76, "basis": "Returns stabilise and the stock re-rates to the mechanical base fair value of 2,916.76 (fact sheet Fair value), near the 52-week high of 2,922.50 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 2426.00, "basis": "Margins hold (gross 53.6%, operating 17.1% [IS]) and multiples recover part way from the 5y floor toward the 18.2x median P/E [RA], back to the 6-month high of 2,426.00 [HI]."},
    "bear": {"probability": 0.25, "target_price_12m": 2028.00, "basis": "ROIC keeps falling (bear case) and the stock retests the 52-week low of 2,028.00 [HI] with P/E pinned at its 5y minimum 12.6x [RA]."}
  },
  "entry_price": 2028.00,
  "entry_basis": "The 52-week low of 2,028.00 [HI]: the default (base fair value 2,916.76 x 0.85) sits above the price, and at this level the value-blend upside clears the scorecard's top valuation band, the one point short of conviction 4 on the same evidence.",
  "replaces": null,
  "replacement_reason": null
}
```
