# Evaluation: GoDaddy Inc. (GDDY) — 2026-11-28
## Bear case
The 10-Q adds a risk factor that AI website builders and closed third-party AI ecosystems could cut demand for site-building, hosting and domains or pressure pricing (sec.gov 10-Q) [Certain]; the -18.9% 12-month change [ST] shows the market believes it [Likely]. Unit volume is soft: productivity bookings rely on price increases while seats per email account fall, and management flags competitive pricing tests [Likely]. Direction change: ROIC fell from 29.5% to 27.4% over the last 12 months, 7.5pp below its 2-year high of 35.0% [RA-T]; the note attributes it to a higher tax charge, and operating margin is flattered by intangible amortisation rolling off [Likely]. Altman Z 1.44 and thin equity leave little room if FCF falls [Likely]. With the price 11.1% above its 200-day average, a slowdown in bookings could still de-rate it [Guessing]. The moat is narrow: hosting and websites are contestable [Likely].
## Bull case
The price already assumes decline: the reverse DCF implies -9.9% revenue growth in year 1 while Q3 revenue and bookings each grew 6% and 2026 revenue is guided to the higher end of range [Likely]. EV/EBITDA 10.6x and P/FCF 7.2x sit below their 5-year minimums, P/E 14.2x at 7% of its range, with a 13.95% FCF yield [RA][ST] [Certain]. Quality is rising on the rolling view: ROCE, operating margin (26.1%) and FCF margin (33.7%) are all at 2-year highs [IS-T][CF-T] [Certain]; the ROIC dip is tax-driven, not operational [Likely]. Shares fell 7.62% YoY on FCF-funded buybacks, accretive at this yield, while net debt/EBITDA fell to 1.88x from 4.35x [ST][BS] [Certain]. Airo is now incrementally additive to bookings, turning AI into a product rather than only a threat [Likely]. Even the mechanical bear fair value, 104.14, is about the price [Likely].
## Decision
```json
{
  "ticker": "GDDY",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only TTM ROIC fell (29.5% to 27.4%, RA-T) while ROCE, operating and FCF margin are at 2-year highs; the 10-Q attributes the change to a higher tax provision on higher pre-tax income and fewer stock-comp tax benefits (https://www.sec.gov/Archives/edgar/data/1609711/000160971126000120/gddy-20260930.htm), not weaker operations.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "AI website builders and closed AI ecosystems cut demand or pricing for sites, hosting and domains (new 10-Q risk factor); bookings are still growing and Airo is additive, so a break within 12 months is possible but not the likely path.",
    "veto": null
  },
  "thesis": "A deleveraging, high-return domain and SMB-software franchise with a 33.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF, where the price implies a revenue decline that growing bookings and high-end guidance do not show.",
  "rationale": "Thesis intact since the last review: margins and FCF at 2-year highs, the ROIC dip is tax-driven, and the price still implies decline at a 13.95% FCF yield. The position sits at its conviction size and cash above the floor is minimal, so HOLD rather than ADD; AI disintermediation stays the risk to monitor.",
  "price_at_decision": 103.07,
  "price_date": "2026-11-27",
  "research_note": "research/GDDY/2026-11-28.md",
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard already gives conviction 4 at today's price; the HOLD reflects a position already at its conviction size and minimal cash above the floor, so a lower price would not change the decision.",
  "triggers": [
    {"text": "TTM ROIC falls below 20%, reversing most of the five-year improvement from 12.5% (FY2021) to 27.4%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 20%, erasing the post-2023 step-up (FY2024 20.4%).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 25%, under the FY2024 level of 27.6%, showing the cash gains were transitory.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Total bookings growth in the 10-Q/earnings release turns negative for two consecutive quarters (AI substitution showing in demand), or net debt/EBITDA on the ratios page rises above 3.0x."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 189.83, "basis": "Bookings growth and Airo dispel the AI-substitution fear and the price re-rates to the mechanical base fair value 189.83 (DCF 210.20, EV/Revenue 149.08) [fact sheet Fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 140, "basis": "Steady mid-single-digit growth with buybacks lifts EV/Sales from 2.9x toward, but still below, its 5y minimum 3.5x [RA], near the EV/Revenue base of 149.08 less an AI-risk discount, below the DCF base."},
    "bear": {"probability": 0.25, "target_price_12m": 79, "basis": "AI substitution shows in softer bookings and pricing, and P/E compresses from 14.2x to its 5y minimum 10.9x [RA], below the mechanical bear 104.14 because that assumes no de-rating."}
  }
}
```
