# Evaluation: International Bancshares Corporation (IBOC) — 2026-12-21
## Bear case
ROE has slid from its 18.3% FY2023 peak to 13.0% TTM [RA], and the 10-Q credits recent earnings to lower deposit costs and bigger books, i.e. the rate tailwind is fading [Likely]. FCF margin is 3.9pp below its 2-year high of 58.5% [CF-T]; the Direction change reflects that same normalisation, not a broken model, but it caps the earnings path [Likely]. Credit is the real worry: nine-month provisions up 64.9% on non-accrual loan changes, cause unidentified [company-reported] (https://www.sec.gov/Archives/edgar/data/315709/000110465926123250/iboc-20260930x10q.htm) [Certain]. The border economy faces the USMCA review and tariffs, with Mexico exposure undisclosed [Likely]. The stock is 16.4% below its 200-day average with RSI 27.0 [ST,HI]: a falling price with no confirmed cause, and the fair value is flagged unreliable (methods disagree 5.2x) [Certain]. P/B below its 5y minimum may be the market pricing credit losses ahead [Guessing].
## Bull case
A low-cost border deposit franchise earns ROE 13.0% and a 49.4% net margin TTM [RA,IS] with FCF conversion of 110.6% [CF] [Certain]. The price is undemanding on every own-history and peer measure: P/E 8.7x at the 22% point of its 5y range and 26% below peers, P/B 1.1x below its 5y low, FCF yield 12.71% [RA,ST] [Certain]. The reverse DCF implies -11.1% revenue growth in year 1, pessimistic for a bank whose loans and deposits grew year to date [company-reported] (https://www.sec.gov/Archives/edgar/data/315709/000110465926123250/iboc-20260930x10q.htm) [Likely]. Q3 provision fell 11.1% and ACL is 1.74% of loans [company-reported] (same source), so credit is not yet spiralling [Likely]. Shares are flat and the dividend rose to $0.73 from $0.70 [company-reported] [Certain]. A Texas listing move may explain technical selling unrelated to fundamentals [Guessing].
## Decision
```json
{
  "ticker": "IBOC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists no metric falling over 1 or 3 years. ROE is below its FY2023 rate-cycle peak of 18.3% at 13.0% TTM [RA] and FCF margin is flat over the last year, 3.9pp below its 2-year high [CF-T]: cyclical normalisation with loans and deposits growing year to date (https://www.sec.gov/Archives/edgar/data/315709/000110465926123250/iboc-20260930x10q.htm), not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit quality: nine-month provisions up 64.9% on non-accrual loan changes with the cause unidentified [company-reported]; if non-accruals spread, ROE falls toward 10% and the cheap P/B is justified. Mexico/border country risk is part of this credit risk rather than a separate key risk: the overlay finds it indirect and unverified, with no currency, rate or decree evidence of an adverse move.",
    "veto": null
  },
  "thesis": "A high-return Texas border deposit franchise trading below its own 5y P/B range and well below peers, provided credit losses stay contained.",
  "rationale": "Cheap on own history and peers with strong cash conversion, but the scorecard gives conviction 3: mid-teens ROE, a narrow moat and an unexplained rise in non-accrual provisions, with modest scenario upside. Good but not compelling, so AVOID; cash is acceptable.",
  "price_at_decision": 58.71,
  "price_date": "2026-12-18",
  "research_note": "research/IBOC/2026-12-21.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 10%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "FCF margin (TTM) falls below 48%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 48}},
    {"text": "Net margin (TTM) falls below 44%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 44}},
    {"text": "Allowance for credit losses rises above 2.2% of total loans in a 10-Q/10-K, from 1.74%"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 75.0, "basis": "P/B re-rates to its 5y median 1.4x [RA] as credit worries fade; set below the unreliable fair value range because the P/B + ROE and FCFE methods assume returns the dividend method contradicts (5.2x spread)."},
    "base": {"probability": 0.5, "target_price_12m": 65.0, "basis": "P/E returns to its 5y median 9.6x [RA] on roughly flat TTM earnings as ROE holds near 13.0% [RA]; well below the flagged-unreliable base fair value, which we weigh lightly."},
    "bear": {"probability": 0.25, "target_price_12m": 50.0, "basis": "Non-accrual-driven provisions keep rising [company-reported, 10-Q] and ROE heads toward 10%, so P/E stays at its 5y low 8.2x [RA] on lower earnings."}
  },
  "new_evidence": null,
  "replaces": null,
  "replacement_reason": null,
  "entry_price": null,
  "entry_basis": "Price is not the main obstacle: a deeper discount adds at most a valuation point, leaving the score short of 4 on ROE level, moat and the unresolved credit trend; resolving the non-accrual cause would change it, a lower price alone would not."
}
```
