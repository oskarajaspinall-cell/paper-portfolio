# Evaluation: UMB Financial Corporation (UMBF) — 2026-12-04

## Bear case
The fall to the entry price has no stock-specific cause in the record: Q3 beat and the drift followed the El Dorado deal announcement [Guessing]. That makes it a rate/sector de-rating, not a mispriced overreaction: the 10y yield is 5.07%, up 0.28pp in 3 months, and the macro overlay calls this context [Likely]. Per-share economics are the issue: shares are up 14.35% year on year and El Dorado ($506 million, 48% stock) [company-reported] dilutes again [Certain]. Q3 was flattered by investment gains while other noninterest income fell 18.6% [company-reported] [Likely]. Piotroski F is only 4 and FCF conversion swings widely (46.5% in FY2024) [Certain]. The 10-Q adds competition language [Likely]. The mechanical fair value is flagged unreliable (methods disagree 9.5x), so the apparent discount rests mainly on P/B + ROE, whose base 141.65 is a modest cushion [Certain]. The price is below its 200-day average, so no trend support [Certain].

## Bull case
UMBF is cheap on its own history and peers: P/E 9.4x sits at the 2% point of its 5y range and 21% below peers; P/FCF 8.3x, FCF yield 12.08% [Certain]. Quality is improving, not decaying: ROE 13.5% TTM is above FY2025's 12.6% and FCF margin is up 3.0pp on a year earlier [Certain]. Q3 net interest income rose 13.7% [company-reported] with a beat on EPS and revenue [Likely]. The fee franchise (30.1% of revenue [company-reported]) diversifies away from spreads [Likely]. The reverse DCF implies revenue shrinking 8.2% in year 1, inconsistent with a bank growing loans [Likely]. The El Dorado deal adds low-cost deposits [Likely]. Even the bear P/B + ROE value of 125.77 sits around today's close [Certain].

## Decision
```json
{
  "ticker": "UMBF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE TTM 13.5% vs 12.6% FY2025 [RA]; FCF margin TTM 39.4% vs 36.3% a year earlier [CF-T]; nothing in the fact sheet is falling.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Acquisition-led dilution (shares +14.35% YoY [ST], El Dorado 48% stock [company-reported]) plus Q3 earnings flattered by investment gains could leave per-share ROE flat while the sector de-rates on higher yields. Macro overlay is context only (USD reporter, no adverse country risk).",
    "veto": null
  },
  "thesis": "A cheap, improving-ROE regional bank with a fee franchise, but per-share dilution from serial M&A and a lack of trend or reliable fair value keep it below the buy bar.",
  "rationale": "The scorecard sets conviction 3. The fall to the entry price has no business cause and no new results since the 2026-11-07 AVOID, so the same evidence gives the same verdict. Cheapness is real but the discount anchor (P/B + ROE) is modest and dilution clouds per-share returns. Cash is acceptable.",
  "price_at_decision": 124.40,
  "price_date": "2026-12-03",
  "research_note": "research/UMBF/2026-12-04.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 11%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 11}},
    {"text": "Net margin (TTM) falls below 28%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Noninterest income share of revenue falls below 28% in a 10-Q [company-reported], showing the fee franchise eroding"},
    {"text": "Net income TTM falls year on year for two consecutive quarters"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 153.59, "basis": "P/B + ROE bull value 153.59 [valuation file], near the 52-week high 153.32 [HI], as ROE holds above FY2025 [RA] and El Dorado deposits lower funding costs (note)."},
    "base": {"probability": 0.5, "target_price_12m": 141.65, "basis": "P/B + ROE base 141.65 [valuation file]; the FCFE DCF base is ignored because the methods disagree 9.5x (fair value flagged unreliable) and P/E re-rates only partly toward its 12.5x median [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 114.00, "basis": "P/B returns to its 5y low 1.1x [RA] as dilution (shares +14.35% [ST]) and weaker fee income (note, section 6) hold per-share ROE flat."}
  },
  "entry_price": 120.40,
  "entry_basis": "valuation file: P/B + ROE base 141.65 x 0.85 (the blended base 186.38 is flagged unreliable, so the best method is used instead).",
  "replaces": null,
  "replacement_reason": null
}
```
