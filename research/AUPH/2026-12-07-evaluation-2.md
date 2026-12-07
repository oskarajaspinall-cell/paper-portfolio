# Evaluation: Aurinia Pharmaceuticals (AUPH) — 2026-12-07
## Bear case
This is one drug, LUPKYNIS, in one disease. Every return figure depends on it [Certain]. Biologics such as belimumab and obinutuzumab already compete in lupus nephritis, and a slowdown from Q3's 12% product-sales growth [company-reported] would move the stock more than any multiple [Likely]. The headline profitability is overstated. Net margin of 97.7% and ROIC of 103.1% include recognition of deferred tax assets, so the 6.3x P/E should be ignored [Likely]. Piotroski F is only 4 [Certain]. The mechanical fair value rests on EV/Revenue alone, and its bear of 7.49 shows how far the price can fall if the market treats the franchise as eroding, with EV/Sales of 4.7x still above the peer median of 3.2x [Certain]. There is no trend support: the price is 6.3% below its 200-day average, 12-month relative strength is -13.4pp, and the CFO has left [Certain]. R&D on aritinercept is rising [Likely].

## Bull case
Cash generation is real and still improving. TTM operating margin is 51.6% against 30.5% a year earlier, and FCF margin is 55.0%, with every rolling metric rising [Certain]. The stock trades at 8.2x EV/EBITDA and 11.0x P/FCF, below its own 5-year minimums of 13.5x and 15.5x and below the peer P/FCF median of 23.7x, for a 9.09% FCF yield [Certain]. The patent runway is long: under the Teva settlement, a generic can launch no earlier than December 2036 [company-reported] [Certain]. The company holds $486.9M of cash and investments [company-reported], net debt/EBITDA is -2.31x, and buybacks have cut the share count 4.00% [Certain]. Q3 met expectations and 2026 revenue guidance was raised [Likely]. Aritinercept is a free option on the pipeline [Guessing]. Base fair value of 17.26 sits above the price [Certain].

## Decision
```json
{
  "ticker": "AUPH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling: ROIC, operating margin and FCF margin all rose over the last 1 and 3 years (RA-T, IS-T, CF-T).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Single-product concentration: LUPKYNIS faces biologic competition in lupus nephritis, and a slowdown in product-sales growth would cut the only earnings stream. Patent cover runs to a December 2036 generic date [company-reported]. Macro is context only and raises no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash, single-product biotech with rising margins and a 9.09% FCF yield trades below its own 5-year minimum EV/EBITDA and P/FCF, but the discount reflects one-drug concentration and there is no trend support.",
  "rationale": "Cash generation and valuation are attractive. But the fair value rests on EV/Revenue alone, ROIC is inflated by a tax-asset gain, the business depends on one drug, and the price sits below its 200-day average. The scorecard does not reach the buy bar, so this is an AVOID; we watch for a lower entry.",
  "price_at_decision": 14.76,
  "price_date": "2026-12-04",
  "research_note": "research/AUPH/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 40%, reversing most of the rise from 30.5% a year earlier to 51.6%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 40}},
    {"text": "TTM FCF margin falls below 40%, under the 45.0% of a year earlier.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 40}},
    {"text": "Quarterly LUPKYNIS net product sales decline year on year (10-Q MD&A on sec.gov)."},
    {"text": "A generic voclosporin launch earlier than the Teva-settlement date, or a new patent loss, disclosed in an 8-K or 10-Q."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 18.44, "basis": "Sales growth holds and the FCF yield of 9.09% [ST] re-rates toward the mechanical bull fair value of 18.44 [fact sheet Fair value], near the 52-week high of 19.25 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 16.5, "basis": "Raised 2026 revenue guidance is delivered and the stock moves part of the way to the base fair value of 17.26 [fact sheet Fair value], capped by single-product concentration (note section 2)."},
    "bear": {"probability": 0.25, "target_price_12m": 11.0, "basis": "Biologic competition slows sales and EV/Sales falls toward the peer median of 3.2x [RA]. This is less severe than the mechanical bear of 7.49 because the net cash (net debt/EBITDA -2.31x [BS,IS]) and the FCF yield cushion the price."}
  },
  "entry_price": 14.67,
  "entry_basis": "valuation file: base 17.26 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
