# Evaluation: Industria de Diseño Textil, S.A. (BME:ITX) — 2026-11-29
## Bear case
The price already pays for excellence. P/E of 28.5x sits above its 5y max of 28.0x, EV/Sales and P/B are above their 5y max too [RA] [Certain], and the reverse DCF needs 13.5% year-1 revenue growth against a business growing high single digits in constant currency (WSJ headline, fact sheet) [Likely]. Even the mechanical bull fair value of 55.75 EUR is below the 58.64 close [Certain]. The 12-month gain of +22.0% is trend, not discount: if growth slows, the stock de-rates toward its median 25.7x P/E with no valuation cushion [Likely]. Rolling ROIC has slipped from 50.5% to 49.2%, 3.6pp under its 2-year high [RA-T] [Certain]; with operating margin flat this reads as a plateau, but it removes the "still improving" leg [Likely]. Results on Dec 2 are a near-term gap risk either way [Certain].
## Bull case
This is among the best-run retailers in the world: ROIC 49.2%, ROCE at its 2-year high of 36.1%, gross margin 56.5% and operating margin 20.1%, all up over five years [RA, IS] [Certain]. Net cash (net debt/EBITDA -0.43x) and FCF conversion of 129.0% fund growth and dividends without leverage [BS, CF-T] [Certain]. Rolling FCF margin recovered from 16.4% to 20.0%, reversing the five-year slide [CF-T] [Certain]. The stock is in a healthy uptrend, 7.1% above its 200-day average, beating SPY by +14.9pp over 12 months, and trades 15% below peers on EV/EBITDA and 19% below on P/FCF [ST, HI] [Certain]. US expansion and Lefties add new runways (Reuters 2026-09-11; Guardian 2026-08-27) [Likely]. A durable speed-to-shelf model that rivals have not copied supports a wide-ish moat [Likely].
## Decision
```json
{
  "ticker": "BME:ITX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags rolling ROIC down 1.3pp (50.5% to 49.2%) [RA-T]; ROCE (+1.0pp) and operating margin (+0.6pp) still rose and FCF margin recovered to 20.0% [CF-T], so it is a plateau from a very high level, not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating: P/E is above its 5y max and the price implies 13.5% year-1 growth; any growth slowdown (Dec 2 results) compresses the multiple toward its 25.7x median.",
    "veto": null
  },
  "thesis": "An outstanding net-cash, 49% ROIC fashion retailer in a healthy uptrend, but priced above its own 5-year P/E range and above even the mechanical bull fair value.",
  "rationale": "Quality, balance sheet and trend are excellent, but the price sits above every mechanical fair value and its own P/E history, so the valuation pillar gives no support; a good business at a full price is not compelling. Revisit on a de-rating with the fundamentals intact.",
  "price_at_decision": 58.64,
  "price_date": "2026-11-27",
  "research_note": "research/BME-ITX/2026-11-29.md",
  "triggers": [
    {"text": "TTM gross margin falls below 54%, under the five-year low of 54.7%, showing markdowns or sourcing costs eroding the full-price model.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 54}},
    {"text": "TTM operating margin falls below 18%, reversing most of the five-year expansion from 15.4% to 20.1%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 18}},
    {"text": "TTM ROIC falls below 40%, showing returns are eroding rather than plateauing.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 40}},
    {"text": "Net debt/EBITDA on the ratios page turns positive, i.e. the net cash position is gone."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 62.0, "basis": "Dec 2 results and US expansion (Reuters 2026-09-11) sustain growth, so the P/E holds above its 5y max of 28.0x [RA] on rising earnings, above the mechanical bull fair value of 55.75 because the model's own-history multiples cap the re-rating."},
    "base": {"probability": 0.45, "target_price_12m": 55.75, "basis": "Growth stays solid but below the 13.5% the reverse DCF implies, so the P/E drifts toward its 5y range and the price settles near the mechanical bull fair value of 55.75 [fact sheet Fair value]."},
    "bear": {"probability": 0.3, "target_price_12m": 46.6, "basis": "A growth slowdown de-rates the stock toward its median 25.7x P/E [RA]; target is the EV/EBITDA base fair value of 46.60, above the blended base 43.98 because the net cash and margins argue against a full DCF-base reset."}
  },
  "entry_price": 37.38,
  "entry_basis": "valuation file: base 43.98 x 0.85.",
  "replaces": null,
  "replacement_reason": null
}
```
