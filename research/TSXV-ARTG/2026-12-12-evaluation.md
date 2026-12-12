# Evaluation: Artemis Gold Inc. (TSXV:ARTG) — 2026-12-12
## Bear case
Artemis is a single-mine price taker: the 70.8% operating margin is the gold price working through a low-cost pit, not a moat [Likely]. It trades at a premium on every multiple, P/E 14.4x vs a 9.0x peer median and EV/EBITDA 8.3x vs 4.9x [Certain], so it needs the expansion to deliver and gold to hold. The macro overlay tilts toward bear: real yields up to 2.80% and a stronger dollar are gold headwinds [Likely]. Cash conversion is weak at 44.0% of net income, and FCF margin is 4.6pp below its 2-year high, ROCE 2.0pp below its high, as Phase I-A and EP2 capex absorb cash [Likely]; that dip looks temporary, not structural, but a cost overrun or a commissioning slip would extend it [Guessing]. Beta is 1.64 and the price sits below its 200-day average [Certain]. No fair value is computable, so there is no margin of safety to measure [Certain].
## Bull case
Blackwater has turned Artemis from a developer with negative returns every year FY2021-FY2024 into a producer earning 39.3% ROIC TTM [Certain]. FCF margin swung from -10.0% to 17.9% in a year and net debt/EBITDA is only 0.39x [Certain]. Q3 production and AISC were within guidance, guidance was maintained, and Phase I-A is on track for December commissioning [Likely] (https://stockanalysis.com/news/pr/313099-artemis-gold-reports-financial-and-operating-results-for-q3-2026/). Once expansion capex rolls off, FCF should converge toward net income, and P/FCF of 32.4x is already close to peers' 29.6x [Likely]. Drilling is extending mineralisation beyond the reserve pit [Likely] (https://stockanalysis.com/news/pr/364961-artemis-gold-continues-to-extend-gold-mineralization-beyond-the-blackwater-reserve-pit-and-provides-first-phase-exploration-drilling-results-at-top-lake/). A dividend is being paid while expanding [Certain]. Piotroski F of 7 and Altman Z of 4.81 confirm a sound balance sheet [Certain].
## Decision
```json
{
  "ticker": "TSXV:ARTG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; ROCE is 2.0pp and FCF margin 4.6pp below their 2-year highs while ROIC is up 17.5pp year on year, a gap from Phase I-A and EP2 expansion capex with 2026 guidance maintained (https://stockanalysis.com/news/pr/313099-artemis-gold-reports-financial-and-operating-results-for-q3-2026/), not weaker operations.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A lower gold price (real yields and the dollar rising, per the macro overlay) on a single mine during its capex phase would squeeze FCF and compress the premium multiple toward peers. Country risk: Canada, no adverse country-risk finding in the overlay.",
    "veto": null
  },
  "thesis": "A newly producing, low-cost single-asset Canadian gold miner with high returns and a light balance sheet, but priced at a premium to peers with no computable fair value and the price below its 200-day average.",
  "rationale": "Quality and balance sheet are strong, but valuation offers neither a measurable discount (no fair value, premium to peers) nor trend strength (below the 200-day average). No moat beyond a gold-price-dependent cost position. Good but not compelling: AVOID.",
  "price_at_decision": 35.50,
  "price_date": "2026-12-11",
  "research_note": "research/TSXV-ARTG/2026-12-12.md",
  "triggers": [
    {"text": "ROIC TTM falls below 20% (statistics)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "FCF margin TTM falls below 10% (statistics)", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt / EBITDA rises above 2.0x (statistics)", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "Full-year 2026 production or AISC reported outside guidance (annual results, Feb 2027)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 45.28, "basis": "Phase I-A commissions on time and FCF converges toward net income, taking the price back to its 6-month high of 45.28 [HI] (no fair value computable [fair value section])."},
    "base": {"probability": 0.45, "target_price_12m": 36.93, "basis": "Guidance holds and the premium multiple (P/E 14.4x vs 9.0x peers [RA]) persists, leaving the price near its 200-day average of 36.93 [ST,HI]."},
    "bear": {"probability": 0.30, "target_price_12m": 29.13, "basis": "Macro overlay tilts small toward bear (real yields and dollar rising, research/TSXV-ARTG/2026-12-12-macro.md): weaker gold compresses the multiple toward peers, back to the 52-week low of 29.13 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "No fair value is computable from stockanalysis.com data (NAV needs mine-level values), so no anchored entry price exists; the obstacle is the absence of a measurable discount and of a moat, which a lower price alone does not fix.",
  "replaces": null,
  "replacement_reason": null
}
```
