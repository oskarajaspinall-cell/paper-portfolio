# Evaluation: Perdoceo Education Corporation (PRDO) — 2026-12-13
## Bear case
The business lives on federal Title IV aid, and the 10-Q adds 2025 legislation changing graduate loans, repayment, borrower defense and a program-level earnings-premium test for eligibility, with more rulemaking ahead [Certain]; a failed test at a large program could cut enrolment [Guessing]. ROIC is 9.0pp under its 2-year high of 47.7% and down over five years as gross margin slid from 86.8% to 80.1% [Certain]; if that reflects a costlier student acquisition model rather than mix, returns keep eroding [Guessing]. The ROCE direction change (falling over five fiscal years, rising over the last 12 months) is too short to call a turn [Likely]. The South University deal adds integration and legal-fee risk [Likely]. The price is 18.1% under its 200-day average [Certain]; it is not cheap against its own history (P/E at 44% of its 5y range), so the low multiple may be the permanent sector discount [Likely].
## Bull case
A net-cash franchise (net debt/EBITDA -2.64x) earning 38.6% ROIC, 24.9% operating margin and a 29.7% FCF margin, the last at its 2-year high [Certain]. Q3 was ahead of the company's expectations and FY26 revenue guidance was raised, with AIUS and USAHS enrolments growing [company-reported] [Certain]. Operating margin, FCF margin and ROCE all rose over the last 12 months, so the ROIC slip is a capital-base and mix effect, not a margin collapse [Likely]. A 15.37% FCF yield funds buybacks (shares down 4.39% YoY) and a dividend [Certain]. At 9.4x P/E and 4.0x EV/EBITDA it trades far below peers LOPE, STRA, ATGE, UTI, and the reverse DCF prices a 25.9% revenue fall that results and guidance do not show [Certain]. The fall has no verified company-specific cause [Likely].
## Decision
```json
{
  "ticker": "PRDO",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, very high-return online educator with rising margins trades far below peers at a 15.37% FCF yield, but Title IV rule changes and a downtrend leave the discount possibly deserved.",
  "rationale": "Quality and cash generation are excellent and the price implies a revenue collapse results do not show, but the stock is mid-range on its own history, the fair value is unreliable, the price is in a downtrend and regulation is a live risk. Good but not compelling; no position.",
  "price_at_decision": 26.89,
  "price_date": "2026-12-11",
  "research_note": "research/PRDO/2026-12-13.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (38.6% TTM vs 40.2% a year earlier, 9.0pp under its 2-year high [RA-T]) while operating margin (+1.1pp), FCF margin (+5.7pp) and ROCE (+1.3pp) rose over the same 12 months [IS-T, CF-T, RA-T]; the note attributes it to mix and cost investment with bad debt falling (research/PRDO/2026-12-13.md, 10-Q https://www.sec.gov/Archives/edgar/data/1046568/000119312526449730/prdo-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Title IV regulation: the 2025 legislation's program-level earnings-premium test, graduate-loan and borrower-defense changes (10-Q) could remove eligibility of programs and cut enrolment; likely gradual rather than within 12 months. Macro overlay is context only with no adverse country risk (US-only, USD).",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC TTM (ratios trailing page) falls below 30%, showing returns eroding beyond a capital-base effect.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "FCF margin TTM falls below 20%, losing the cash-generation leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}},
    {"text": "Operating margin TTM falls below 21%, under the FY2021-22 levels, showing enrolment or cost pressure.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 21}},
    {"text": "A company filing discloses a program failing the earnings-premium test or losing Title IV eligibility, or net debt/EBITDA turns positive above 1.0x after the South University deal."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 35.0, "basis": "P/E re-rates toward its 5y max of 11.8x [RA] on TTM earnings lifted by the raised FY26 guidance [OV], as Title IV fears ease."},
    "base": {"probability": 0.5, "target_price_12m": 30.0, "basis": "P/E holds near its 5y median 9.7x [RA] on modestly higher earnings plus buybacks (shares -4.39% YoY [ST]); the unreliable DCF-led fair value [valuation file] is set aside because the EV/EBITDA method's base sits near today's price."},
    "bear": {"probability": 0.25, "target_price_12m": 21.5, "basis": "P/E falls to its 5y min 7.5x [RA] on TTM earnings as earnings-premium rulemaking (10-Q, research/PRDO/2026-12-13.md) weighs on enrolment."}
  },
  "entry_price": 23.0,
  "entry_basis": "Fair value flagged unreliable, so not base x 0.85; anchored on the EV/EBITDA method's base of 23.23 [valuation file], near the bottom of the 5y P/E range [RA]."
}
```
