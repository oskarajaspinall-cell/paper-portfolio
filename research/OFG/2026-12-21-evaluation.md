# Evaluation: OFG Bancorp (OFG) — 2026-12-21
## Bear case
OFG is essentially a single-economy bank: apart from a small US Virgin Islands presence, its book sits in Puerto Rico, so a local credit or deposit shock has no offset [Likely]. The stock is in a clear downtrend, -10.8% below its 200-day average, -18.5% over 3 months and -14.0pp behind SPY, with short interest up 28.0% on the month and no headline explaining the fall; the market may be pricing a credit turn we cannot see [Guessing]. The high-yield spread widened +1.01pp over 3 months [Certain]. The Piotroski F-score is only 4 [Certain]. The FCF margin of 37.9% is 8.8pp below its 2-year high of 46.6%; bank cash flow is lumpy and, with ROE and net margin at highs, this reads as noise, not erosion [Likely]. Guidance is only low-single-digit loan growth, so a re-rating rests on sentiment [Likely]. The mechanical fair value is flagged unreliable [Certain].

## Bull case
ROE is 16.6% TTM and has risen from 13.6% in FY2021; net margin is 34.1%, up 5.9pp [Certain]. Q3 EPS rose 14.7% year on year on commercial loan growth with resilient credit, and NIM is guided near 5.25% [company-reported]. The stock trades at 8.2x earnings, 15% of its own 5y range and 15% below the peer median of 9.6x, with a 13.98% FCF yield [Certain]. Capital returns are heavy: the share count is down 5.35% YoY and the dividend was just raised 14% [Certain]. The reverse DCF implies -12.3% year-1 revenue growth, pessimistic for a growing loan book [Likely]. Even the P/B + ROE bear value of 52.77 sits above the price [Certain]. The board raised the dividend after the fall began, which argues against a hidden credit problem [Guessing].

## Decision
```json
{
  "ticker": "OFG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE, heavily buying-back Puerto Rico bank trading near the bottom of its own P/E range, held back by a single-economy credit risk and a falling price with no visible cause.",
  "rationale": "Quality and cheapness are real, but the scorecard does not reach 4: ROE-led quality with a narrow moat and a medium single-economy credit risk. Cash is acceptable; re-examine if price falls to the entry level.",
  "price_at_decision": 42.80,
  "price_date": "2026-12-18",
  "research_note": "research/OFG/2026-12-21.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE rose from 13.6% in FY2021 to 16.6% TTM [RA] and the TTM FCF margin is up 9.0pp year on year [CF-T]; the gap to the 2024-09-30 FCF high of 46.6% reflects lumpy bank cash flow while net margin is at a high of 34.1% [IS].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A Puerto Rico credit downturn (consumer and auto losses) in a single-island book with no geographic offset, the risk the unexplained -18.5% 3-month fall and rising short interest may be pricing; credit is guided resilient for now. The macro overlay finds no adverse country risk (USD-reporting US territory).",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 13%, back below its FY2021 level", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 13}},
    {"text": "Net (profit) margin falls below 28%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "FCF margin falls below 25%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Share count stops shrinking (shares change YoY turns positive)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 51.00, "basis": "P/E re-rates to its 5y max of 9.8x [RA] on TTM earnings as credit stays resilient and NIM holds near 5.25% (Q3 call, fact sheet news [OV]); below the unreliable P/B + ROE value because it uses only observed multiples."},
    "base": {"probability": 0.50, "target_price_12m": 47.50, "basis": "P/E returns to its 5y median of 9.1x [RA] on TTM earnings with low-single-digit loan growth; set from the multiple, not the flagged-unreliable blended fair value."},
    "bear": {"probability": 0.25, "target_price_12m": 39.50, "basis": "P/B falls to its 5y low of 1.2x [RA] as a Puerto Rico credit turn and the widening high-yield spread (macro overlay) compress the multiple."}
  },
  "entry_price": 38.50,
  "entry_basis": "P/E near its 5y low of 7.9x [RA] (price scaled from 8.2x at 42.80); the mechanical base fair value is flagged unreliable, so the own-history multiple is used instead of base x 0.85.",
  "replaces": null,
  "replacement_reason": null
}
```
