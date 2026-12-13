# Evaluation: Attijariwafa bank SA (CBSE:ATW) — 2026-12-13
## Bear case
The stock is not cheap where it matters for a bank: P/B is 1.8x, the top of its 5-year range and 53% above the local peer median of 1.2x [Certain]. P/E of 11.6x looks low only against its own history; it is still 18% above peers [Certain]. ROE has already risen from 10.8% to 16.5% TTM, so the re-rating has been paid for; a slip back toward 12% would compress both earnings and multiple [Likely]. The price is 4.3% below its 200-day average and down 8.2% over 12 months, so there is no trend support [Certain]. The FCF margin Direction change (falling over 5 years, up to 99.4% TTM) is deposit and loan timing, not a business signal; it neither helps nor hurts the thesis [Likely]. Morocco's policy rate, the MAD and African-subsidiary exposure are unverified (macro overlay), an open risk [Guessing]. The DCF fair value is unreliable and carries no weight [Certain].
## Bull case
A dominant domestic deposit franchise in a concentrated banking system has lifted ROE from 10.8% (FY2021) to 16.5% TTM and net margin from 24.8% to 34.5% [Certain]. Earnings have outgrown the price: P/E of 11.6x sits below its 5-year minimum of 12.1x (median 13.0x) [Certain]. A return to the median multiple on steady earnings gives a modest positive return [Likely]. The low beta of 0.06 and a 3-month fall of 6.3% against SPY's 7.7% show the shares hold up in global risk-off, though that partly reflects thin trading [Likely]. The premium to peers on book is earned by a higher ROE than a typical local bank [Likely]. Next results are due Feb 25, 2027, a catalyst if ROE holds above 16% [Guessing].
## Decision
```json
{
  "ticker": "CBSE:ATW",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE Moroccan franchise bank whose earnings growth has outpaced its share price, but at a book multiple already at the top of its range and above peers.",
  "rationale": "Quality is real and rising, but the price is below its 200-day average, P/B is at its 5-year high, and our P/E-based scenarios give only small expected upside. Local macro inputs are unverified. Good but not compelling: AVOID.",
  "price_at_decision": 661.00,
  "price_date": "2026-12-11",
  "research_note": "research/CBSE-ATW/2026-12-13.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (3-year), and for a bank it swings with deposit and loan timing: 110.9% FY2024, 8.4% FY2025, 99.4% TTM (CF, CF-T); ROE, the financials quality measure, rose to 16.5% TTM (RA). Note section 2.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "ROE mean-reverting from 16.5% toward its FY2021-22 level while P/B sits at its 5-year high of 1.8x, de-rating earnings and multiple together. Morocco country risk (MAD, Bank Al-Maghrib rate, regulation) is unverified rather than adverse per the macro overlay, so it is a second open risk, not the key one: no evidence of a currency slide, rate hike or decree was found.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM, statistics page) falls below 12%, back toward its FY2021-22 level.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net margin (TTM) falls below 28%, giving back the margin gain since FY2022.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Reported net income falls year on year for two consecutive reported periods (income-statement page)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 741, "basis": "P/E re-rates to its 5y median 13.0x [RA] on TTM earnings as ROE holds near 16.5% [RA]; DCF fair value unreliable, so P/E is used instead."},
    "base": {"probability": 0.5, "target_price_12m": 690, "basis": "P/E moves back to its 5y minimum 12.1x [RA] on flat TTM earnings; the unreliable DCF base is ignored."},
    "bear": {"probability": 0.25, "target_price_12m": 558, "basis": "P/E de-rates to the local peer median 9.8x [RA, P:CBSE:BCP] as ROE slips and P/B leaves its 5y high of 1.8x [RA]."}
  },
  "entry_price": 590,
  "entry_basis": "P/E between the local peer median 9.8x and its 5y min 12.1x on TTM earnings [RA], where the value blend gives a real discount; the DCF fair value is unreliable, so the base x 0.85 anchor is not used."
}
```
