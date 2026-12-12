# Evaluation: Spark New Zealand Limited (NZE:SPK) — 2026-12-12
## Bear case
FY2026 is not a clean base. The data-centre sale cut net debt and likely flatters the year: FCF conversion of 133.1% and an FCF margin of 16.8% against 6.5% a year earlier are above any sustainable level [Likely]. Strip that out and ROIC returns toward the 8.5-10.0% of FY2024-25, below our quality bar [Guessing]. Legacy voice and data decay is structural, and fibre competition erodes the fixed franchise in a small three-player market [Likely]. The reverse DCF implying -13.8% revenue is a signal the market doubts the earnings, not proof it is wrong [Likely]. Shares rose 2.33% YoY, and AGM shareholders questioned returns, costs and governance [Likely]. The mechanical fair value is flagged unreliable [Certain]. Home-market rate, currency and Commerce Commission checks are unverified [Certain]. The 12-month change is -1.8%, so this is a value case, not trend strength [Certain].
## Bull case
The price assumes decline that results do not show: FY2026 came in within guidance with stable revenue, higher FCF and lower net debt [Likely]. Every rolling-12-month measure is rising: ROIC 15.9% vs 8.5%, operating margin 17.5% vs 12.4% [Certain]. Valuation sits at the bottom of its own history: P/E 8.4x vs a 5y median of 17.7x, EV/EBITDA 5.4x below its 5y minimum of 5.7x, FCF yield 15.82%, and deep discounts to Telstra, Chorus, TPG and Singtel [Certain]. Even the EV/EBITDA method alone gives a 3.88 base [Certain]. Leverage fell to 1.79x net debt/EBITDA and Piotroski F is 8 [Certain]. Mobile growth offsets legacy decline [Likely], and the SPK-30 cost programme supports margins [Likely]. Beta 0.17 makes it a low-correlation holding [Certain].
## Decision
```json
{
  "ticker": "NZE:SPK",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap, deleveraged NZ incumbent whose FY2026 recovery may be flattered by the data-centre sale, so the low multiple partly reflects lower-quality earnings.",
  "rationale": "Deep own-history and peer discount and rising rolling returns, but FY2026 earnings and FCF are likely inflated by the data-centre sale and legacy decline is structural; a sustainable ROIC is uncertain. Scorecard sets the conviction.",
  "price_at_decision": 2.22,
  "price_date": "2026-12-11",
  "research_note": "research/NZE-SPK/2026-12-12.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "No measured decline: ROIC, operating margin and FCF margin all rose over the last 12 months [RA-T, IS-T, CF-T]; FY2026 includes the data-centre sale (https://stockanalysis.com/quote/nze/SPK/transcripts/558710-h2-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "FY2026 returns and FCF are flattered by the data-centre sale and normalise back toward FY2024-25 levels while legacy revenue keeps declining. Country risk: the overlay could not verify NZ rate, currency or regulatory items and found nothing adverse; it is not the key risk because the business is domestic, low beta and its premium is already in the cost of equity.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 10%, showing the FY2026 recovery was a one-off", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin (TTM) falls below 13%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 13}},
    {"text": "Net debt/EBITDA rises above 2.6x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.6}},
    {"text": "FCF margin (TTM) falls below 8%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3.88, "basis": "EV/EBITDA re-rates toward its 5y median 9.0x [RA] as rolling returns hold; matches the EV/EBITDA method's base 3.88 in the fair-value section."},
    "base": {"probability": 0.5, "target_price_12m": 2.6, "basis": "FCF normalises below the inflated FY2026 level (133.1% conversion [CF,IS]) but EV/EBITDA lifts modestly off below its 5y minimum 5.7x [RA]; below the unreliable mechanical base 4.61 for that reason."},
    "bear": {"probability": 0.25, "target_price_12m": 1.82, "basis": "Earnings revert to FY2025 levels (ROIC 8.5% [RA]) and the price returns to its October swing low 1.82 [HI], near the EV/EBITDA bear 2.10."}
  },
  "entry_price": 1.9,
  "entry_basis": "Mechanical base fair value is flagged unreliable, so anchored instead to a deeper discount: near the September swing low 1.92 [HI], where the same evidence would carry a larger margin of safety on normalised FCF.",
  "replaces": null,
  "replacement_reason": null
}
```
