# Evaluation: Hacksaw AB (STO:HACK) — 2026-12-07
## Bear case
The market is pricing a growth stall, not today's profits: the reverse DCF implies -9.5% revenue growth in year 1 [Certain]. Q3 growth slowed on game mix and softer markets, and the roadmap was rebalanced [Likely] (https://stockanalysis.com/quote/sto/HACK/transcripts/541499-q3-2026/). Slot hits are volatile and copyable, so 82.2% operating margins invite competition [Guessing]. The direction lines are real: ROCE fell from 133.7% to 105.1% in a year, ROIC sits 148.7pp below its 2-year high and FCF margin slipped 1.0pp [Certain]; with margins still above 80% this reads as normalisation, but a shrinking growth rate on a fixed catalogue is how a content studio de-rates [Likely]. Shares outstanding rose 11.65% YoY, unexplained in our inputs [Certain]. The new prediction-markets vertical lacks US authorisation and a new gaming CEO adds execution risk [Likely]. The stock is 13.8% below its 200-day average, with the 50-day below the 200-day [Certain]. The DCF fair value is flagged unreliable [Certain].
## Bull case
This is an exceptionally profitable, net-cash business on a single-digit multiple: P/E 8.8x, EV/EBITDA 7.4x, P/FCF 8.4x and an 11.89% FCF yield, at a discount of 54% to peers on P/E [Certain]. Gross margin is 98.5%, FCF margin 81.8% and FCF/NI 105.2%, so earnings are cash [Certain]. ROIC rose 65.6pp in the last year and operating margin is flat to up, so the core economics are intact [Certain]. Management targets paying out at least 75% of net profit and launched a buyback with Q3 [Likely] (https://stockanalysis.com/quote/sto/HACK/transcripts/541499-q3-2026/). Q3 still grew revenue, rounds and cash generation, and no single market is a material dependency [Likely]. Even if growth stalls, the cash yield alone pays a holder well; any return to growth re-rates the multiple toward peers [Likely]. Net debt/EBITDA of -0.73x means no balance-sheet risk [Certain].
## Decision
```json
{
  "ticker": "STO:HACK",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling over the last year (-1.0pp to 81.8% [CF-T,IS-T]) while ROIC rose 65.6pp and operating margin is flat [IS-T]; management attributes the Q3 slowdown to game mix and softer markets, with cash generation strong (https://stockanalysis.com/quote/sto/HACK/transcripts/541499-q3-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Growth stalls as game hits fade and regulated markets soften, confirming the reverse DCF's -9.5% revenue growth and leaving the multiple low; Q3 already slowed on game mix. Medium likelihood: the catalogue, integrations and net cash cushion it.",
    "veto": null
  },
  "thesis": "A net-cash, 80%-plus-margin slot-content licensor priced at 8.8x earnings for a growth stall that its Q3 results do not yet show.",
  "rationale": "Superb, cash-generative economics on a low multiple, but growth is slowing on a hit-driven catalogue, share count rose unexplained, the DCF is flagged unreliable and the stock is in a downtrend, so no trend points. The scorecard gives conviction 3: good but not compelling, so AVOID and watch for a lower entry.",
  "price_at_decision": 61.70,
  "price_date": "2026-12-04",
  "research_note": "research/STO-HACK/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 75%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 75}},
    {"text": "FCF margin (TTM) falls below 70%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 70}},
    {"text": "Share count growth YoY exceeds 15% (dilution eroding per-share cash)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 15}},
    {"text": "Revenue declines year on year for two consecutive quarters, or a licence loss in a market that becomes a material share of revenue"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 105.0, "basis": "Growth resumes and P/E re-rates toward the peer median of 19.1x [RA,P]; still well below the unreliable DCF bear of 152.38, which we discount because the fact sheet flags it."},
    "base": {"probability": 0.45, "target_price_12m": 72.0, "basis": "Slower but positive growth with the 11.89% FCF yield [ST] largely paid out; P/E drifts modestly up from 8.8x [RA], far below the DCF base of 188.60 because that fair value is flagged unreliable."},
    "bear": {"probability": 0.30, "target_price_12m": 48.0, "basis": "The reverse DCF's -9.5% year-1 revenue decline [Fair value] materialises as game hits fade, and earnings and the multiple both fall."}
  },
  "entry_price": 55.40,
  "entry_basis": "The default anchor (base fair value less 15%) sits above the price because the DCF is flagged unreliable, so we use the 2026-11-25 swing low of 55.40 [HI]: at that level the scenario value's upside reaches the scorecard's top band, which gives conviction 4 on the same evidence.",
  "replaces": null,
  "replacement_reason": null
}
```
