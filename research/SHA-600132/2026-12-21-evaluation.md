# Evaluation: Chongqing Brewery (SHA:600132) — 2026-12-21
## Bear case
The price has been falling, not just the multiple: the 12-month change is -20.8% and the close sits 6.1% below its 200-day average, with the 50-day 12.7% under the 200-day [Certain]. Cash generation is weakening: FCF margin fell from 16.2% to 13.4% over the last year and from 21.6% in FY2021, and operating margin is down 3.0pp over three years [Certain]. ROCE at 62.4% is 31.2pp below its 2-year high of 93.6% [Certain]. The reverse DCF implying 0.6% growth may simply be right for a mature domestic beer market, so multiples below their 5-year minimums could be a lasting de-rating rather than a discount [Guessing]. Moat, brand mix and payout detail are unverified [Certain], and the China currency, rate and regulatory checks in the macro overlay all came back unverified [Certain]. The 2026-12-07 jump is unexplained [Guessing].
## Bull case
A net-cash brewer (net debt/EBITDA -0.99x) with steady gross margin of 48.0-50.3% for five years and a 20.0% operating margin [Certain]. Every main multiple is below its own 5-year minimum: P/E 18.9x, EV/EBITDA 5.8x, P/FCF 11.1x, with a 9.03% FCF yield and EV/EBITDA 28% below peers [Certain]. FCF conversion is still 170.1% of net income, so the FCF dip looks like cash timing on an intact margin structure, not a pricing break [Likely]. ROCE has edged up 1.3pp over the year [Certain]. The base fair value of 51.60 already carries a 3.5% country premium [Certain]. Low beta of 0.18 and a +14.3% 3-month move suggest the selling may have run its course [Guessing].
## Decision
```json
{
  "ticker": "SHA:600132",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-return Chinese brewer priced below its own 5-year multiple range, but with falling FCF margin, a downtrend and an unverified moat.",
  "rationale": "Cheap on every multiple and financially strong, but the discount to base fair value is moderate, FCF margin and operating margin are slipping, the price is below its 200-day average and the moat is unverified. Good but not compelling: cash is acceptable.",
  "price_at_decision": 43.17,
  "price_date": "2026-12-18",
  "research_note": "research/SHA-600132/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Gross margin held at 48.0-50.3% FY2021-FY2025 and 49.9% TTM, operating margin moved only -0.6pp in the last year, and FCF conversion is still 170.1% of net income [IS, CF-T]: the pricing structure is intact and the FCF margin dip reads as cash timing or investment, not lost share; cause not confirmed from a primary source.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Stagnant China beer volumes keep FCF margin sliding (13.4% TTM from 16.2%) and the multiples stay below their 5-year range, the stagnation the reverse DCF (0.6% growth) already prices. China country risk is not the key risk: the overlay found no confirmed currency, rate or regulatory shock and the 3.5% premium is already in fair value.",
    "veto": null
  },
  "triggers": [
    {"text": "Gross margin (TTM) falls below 46%, signalling lost pricing power", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 46}},
    {"text": "Operating margin (TTM) falls below 17%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "FCF margin (TTM) falls below 10%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Debt/EBITDA (statistics page, gross debt) rises above 1.0x, a material shift away from the net-cash balance sheet", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 63.08, "basis": "EV/EBITDA re-rates toward its 5y median 8.2x [RA], matching the EV/EBITDA method's base value of 63.08 in the fair value section, as FCF margin recovers toward its 2-year high of 17.8% [CF-T]."},
    "base": {"probability": 0.5, "target_price_12m": 49.0, "basis": "Margins hold near 20.0% operating [IS] and the price moves part-way to the base fair value of 51.60, between the DCF base of 45.86 and the blend, as P/FCF stays below its 5y median 20.8x [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 36.5, "basis": "FCF margin keeps sliding from 13.4% [CF-T] and the stock revisits its 52-week low of 36.50 [HI], near the blended bear fair value of 37.98."}
  },
  "entry_price": 37.37,
  "entry_basis": "The default anchor (base fair value less the 15% margin of safety) sits above today's close, so the anchor is the recent swing low of 37.37 [HI], where the value-blend upside would reach the scorecard's top discount band (30%) for the extra valuation point.",
  "replaces": null,
  "replacement_reason": null
}
```
