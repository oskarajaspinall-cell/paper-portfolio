# Evaluation: Bank of Hawaii Corporation (BOH) — 2026-12-27
## Bear case
BOH is a single-state bank whose own Q3 10-Q says the Hawai‘i near-term outlook weakened on storms, tourism softness and energy prices [Certain]; the price fall (-17.5% in 3 months, -21.0% below its 200-day average) is likely the market discounting that, not noise [Likely]. Returns are mediocre: ROE 13.6% TTM against 17.0% in FY2021 on a thin 2.82% net interest margin [Certain]. On P/B it trades 47% above peers (1.6x vs 1.1x), so "cheap vs own history" is cheap only against its premium past [Certain]. The best valuation method (P/B + ROE) puts base value at 57.87, below the 58.68 close, and the dividend model at 43.80; the blended fair value is flagged unreliable [Certain]. Management bought back stock at $78.96 in Q3 [company-reported], above today [Certain]. Rising real yields and wider spreads (macro overlay) add deposit-cost and credit pressure [Likely]. There is no uptrend to lean on.
## Bull case
P/E 10.4x sits below its 5-year minimum of 13.5x and P/FCF 8.6x below its 9.5x minimum, with an 11.63% FCF yield [Certain]. The reverse DCF implies revenue shrinking 9.3% in year 1, harsh for a bank whose Q3 net charge-offs were 0.09% of average loans [company-reported] [Likely]. The five-year declines in ROE and FCF margin trace to the 2023 rate shock and are reversing: ROE rose from 9.7% in FY2024 to 13.6% TTM and FCF margin from 30.4% to 34.9% over the last 12 months (the fact sheet's direction change) [Certain]. NIM rose in Q3 and the buyback authorization was raised to $268.7 million [company-reported] [Certain]. A dominant island deposit franchise with few rivals is a real, if narrow, moat [Likely]. Beta 0.71 [Certain].
## Decision
```json
{
  "ticker": "BOH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A de-rated, well-capitalised island deposit franchise whose returns are recovering, but the cheapness is against a premium history, the best valuation method sees no upside and the local economy is weakening.",
  "rationale": "Quality and direction are adequate (ROE recovering, clean credit), but the P/B + ROE base value sits below the price, the blended fair value is unreliable, and the stock is in a downtrend with no trend support while the Hawai'i economy weakens. Good but not compelling: AVOID.",
  "price_at_decision": 58.68,
  "price_date": "2026-12-24",
  "research_note": "research/BOH/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. The 5-year falls in ROE and FCF margin trace to the 2023 rate shock and are reversing: ROE 9.7% (FY2024) -> 13.6% TTM [RA], FCF margin 30.4% -> 34.9% over the last 12 months [CF-T], with clean Q3 credit (NCO 0.09%, sec.gov 10-Q).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A Hawai'i downturn (tourism softness, storms, energy prices, flagged in the Q3 10-Q) lifting credit costs and stalling deposit growth, pushing ROE back toward 10%. The macro overlay finds no adverse country risk (USD reporter, no foreign exposure).",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM, ratios page) falls below 10%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net charge-offs to average loans (10-Q MD&A) exceed 0.50% in any quarter"},
    {"text": "Net interest margin (quarterly release) falls below 2.70% for two consecutive quarters"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 74.49, "basis": "P/B + ROE bull value [IS,BS,RA]: NIM keeps recovering and the multiple moves back toward its 5y median P/B of 2.0x [RA], as in the overlay's macro bull."},
    "base": {"probability": 0.45, "target_price_12m": 60.00, "basis": "Between the best method's base 57.87 (P/B + ROE) and a modest P/E recovery from 10.4x toward its 5y minimum 13.5x [RA]: ROE holds near 13.6% but the weakening local economy caps re-rating (note, Q3 10-Q)."},
    "bear": {"probability": 0.30, "target_price_12m": 43.80, "basis": "Dividend discount base [IS,BS,CF,RA]: Hawai'i credit costs rise and ROE heads toward 10%; probability raised slightly for the overlay's small tilt toward bear (research/BOH/2026-12-27-macro.md)."}
  },
  "entry_price": 49.19,
  "entry_basis": "valuation file: best method P/B + ROE base 57.87 x 0.85 [IS,BS,RA] (the blended fair value is flagged unreliable, so the best method anchors the margin of safety).",
  "replaces": null,
  "replacement_reason": null
}
```
