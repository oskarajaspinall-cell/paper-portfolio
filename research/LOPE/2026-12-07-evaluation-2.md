# Evaluation: Grand Canyon Education (LOPE) — 2026-12-07
## Bear case
This is a single-customer business under an unresolved government probe. GCU was 89.1% of service revenue [company-reported], so any action touching GCU's Title IV eligibility or the MSA hits almost all of the cash flow [Likely]. The probe's scope is unverified. The CFO was put on leave in connection with it and has now been reinstated, but the probe has not been shown to be closed [Certain]. Private suits over graduate-program marketing name the CEO, COO and CFO [company-reported] [Certain]. Unit economics are slipping: Q3 enrollments rose 5.2% but service revenue only 2.4%, and ground enrollments fell 4.1% [company-reported] [Likely]. ROIC is 7.1pp below its 2-year high, and short interest of 10.34% is rising [Certain]. The stock trails SPY by 34.0pp and sits 25.4% below its 200-day average [Certain]. The cheap multiples may be a regulatory discount, not a mispricing [Guessing].
## Bull case
The returns are excellent and still rising on a rolling basis: TTM ROIC is 40.9% (+2.3pp on a year) and ROCE 40.1% at its 2-year high, with FCF conversion of 105.5% [Certain]. The 15-year Amended MSA cannot be terminated for convenience [company-reported], so the cash flow is contractually locked in [Likely]. The price sits below its 5-year minimum P/E, EV/EBITDA and P/FCF, with a 9.31% FCF yield, and the reverse DCF implies -3.7% revenue growth while enrollments are still growing [Certain]. Buybacks cut the share count 6.10% in a year [Certain]. The CFO's reinstatement suggests the board found nothing that disqualifies him [Guessing]. The mechanical base fair value is 162.94 [Certain]. The macro overlay rates macro as context only: US-only revenue with a low beta of 0.73 [Likely].
## Decision
```json
{
  "ticker": "LOPE",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. TTM ROIC is 7.1pp below its 2-year high of 48.0% but still +2.3pp on a year, and ROCE is at its 2-year high (RA-T). The dip follows the Amended MSA's 60% fee on tuition and academic fees from 1 July 2026 [company-reported] (https://www.sec.gov/Archives/edgar/data/1434588/000110465926122668/lope-20260930x10q.htm), a one-time contractual reset rather than lost share. Operating margin is flat (-0.1pp, IS-T).",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "A government action from the ongoing probe (scope unverified; the CFO was on leave from August until his December reinstatement) that threatens GCU's Title IV eligibility or the MSA. GCU is 89.1% of service revenue [company-reported], so the hit would be near-total, not partial. The macro overlay finds no adverse country risk (US-only, 0.0% premium), so country risk is not the key risk.",
    "veto": null
  },
  "thesis": "A 40%-ROIC, buyback-heavy education services franchise trades below its own 5-year minimum multiples at a 9.31% FCF yield, but its single-customer exposure to GCU under an unresolved government probe makes the discount look earned for now.",
  "rationale": "The scorecard gives 3. Quality and cash generation are excellent and the price is below every 5-year low, but the key risk is binary and concentrated: an unresolved government probe touching an 89.1% customer. The slower revenue per enrollment also weighs. Good but not compelling, so AVOID (owner rule: high conviction only).",
  "price_at_decision": 112.79,
  "price_date": "2026-12-04",
  "research_note": "research/LOPE/2026-12-07.md",
  "triggers": [
    {"text": "TTM ROIC (ratios page) falls below 30%, showing the MSA reset or enrollment mix is eroding returns structurally.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "TTM operating margin falls below 24%, under the FY2022-23 trough of 25.9%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 24}},
    {"text": "A filing (8-K or 10-Q) discloses that the government probe has closed without action against GCU or GCE, or alternatively discloses an action threatening GCU's Title IV eligibility or the MSA."},
    {"text": "GCU total enrollments (10-Q MD&A) turn negative year on year, or service revenue growth stays below half of enrollment growth for two more quarters."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 162.94, "basis": "The probe closes without action and the price re-rates to the mechanical base fair value of 162.94 (DCF + EV/EBITDA blend, fact sheet Fair value), still below the 5y median P/E of 19.0x [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 125.3, "basis": "The probe stays open but quiet; P/E recovers only to its 5y minimum of 13.0x [RA] on TTM earnings, below the mechanical base of 162.94 because the regulatory overhang and slowing revenue per enrollment (note section 2) keep the discount."},
    "bear": {"probability": 0.25, "target_price_12m": 72.74, "basis": "A government action or a further revenue-per-enrollment squeeze pushes the price to the mechanical bear fair value of 72.74 (fact sheet Fair value), driven by the DCF bear of 33.88."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock is already below every 5-year multiple low. The unresolved government probe against an 89.1% customer is, so a lower price would not change the decision; its disclosed resolution would.",
  "replaces": null,
  "replacement_reason": null
}
```
