# Evaluation: Pluxee N.V. (EPA:PLX) — 2026-12-26
## Bear case
Brazil's PAT reform is a regulatory cut to merchant pricing, closer to a permanent price cap than a cyclical dip [Likely]. Management calls FY27 a "transition year" with revenue de-growth [Likely] (https://stockanalysis.com/quote/epa/PLX/transcripts/462937-h2-2026/). Returns are already eroding: ROIC 13.0% TTM against 22.7% in FY2024, and FCF margin down from 31.9% to 26.1% in the last year, 8.6pp below its 2-year high [Certain] [RA-T, CF-T]. The direction change is driven by Brazil pricing and lower cash conversion, which threatens the thesis if it spreads beyond FY27 [Likely]. The headline net cash (-2.83x EBITDA) and 20.13% FCF yield are likely flattered by client float that is not shareholders' money [Guessing], so the sub-1x EV/EBITDA may overstate cheapness. Brazil's revenue share is [data unavailable], so the size of the hit can't be bounded [Certain]. The price sits below its 200-day average with 3-month momentum of -15.4%: the market is not yet confirming a bottom [Certain].
## Bull case
Operating margin is steady at 27.7% TTM versus 28.0% a year earlier, and gross margin rose 7.2pp over five years [Certain] [IS]. FY26 exceeded all financial objectives with business volume issued growth of 7.7% [Likely] (GlobeNewswire release listed on [OV]). A P/E of 10.2x is below its 5y minimum of 12.4x and about half the peer median of 20.7x; P/FCF is 5.0x [Certain] [RA, ST]. Buybacks cut the share count 3.18% in a year, the balance sheet is net cash, and the Piotroski F-score is 7 [Certain] [ST]. Higher euro rates (ECB deposit 2.75%) and a 13.75% Selic support float income [Certain] (macro overlay). If the Brazil reset is a one-off step and volumes keep growing, the multiple can re-rate toward its own history [Guessing].
## Decision
```json
{
  "ticker": "EPA:PLX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "ROIC (13.0% vs 22.7% FY2024) and FCF margin (26.1% vs 31.9% a year earlier) fall as Brazil's PAT reform cuts merchant pricing; management guides FY27 revenue de-growth (https://stockanalysis.com/quote/epa/PLX/transcripts/462937-h2-2026/). A regulatory price cut, not a cyclical trough.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brazil's PAT merchant-pricing reform deepening or lasting beyond the guided FY27 transition, cutting earnings further. This adverse Brazil country risk (a regulation touching the business, per the macro overlay) IS the key risk; currency and Selic are not, as BRL is mixed and the Selic steady.",
    "veto": null
  },
  "thesis": "A cash-rich, high-margin employee-benefits network priced at 10.2x earnings, but with returns eroding under a Brazilian regulatory pricing cut of unknown size.",
  "rationale": "Cheap on every own-history multiple, but the decline is regulatory and structural, Brazil's share is unknown, FCF is flattered by float and the price is below its 200-day average. Scorecard well below the buy bar; no position.",
  "price_at_decision": 12.27,
  "price_date": "2026-12-24",
  "research_note": "research/EPA-PLX/2026-12-26.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 22%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "FCF margin (TTM) falls below 18%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}},
    {"text": "Company states the Brazil PAT impact extends beyond FY27 or widens to another major market"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 15.2, "basis": "Brazil reset proves one-off and P/E returns to its 5y minimum of 12.4x [RA]; below the unreliable mechanical fair value, which the float-inflated net cash distorts."},
    "base": {"probability": 0.5, "target_price_12m": 12.3, "basis": "FY27 de-growth as guided (H2 2026 transcript [OV]) is offset by buybacks; P/E holds near 10.2x [RA]; mechanical fair value ignored as flagged unreliable."},
    "bear": {"probability": 0.25, "target_price_12m": 9.9, "basis": "Brazil cut deepens and FCF margin keeps falling from 26.1% [CF-T]; price retests its 52-week low of 9.90 [HI]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
