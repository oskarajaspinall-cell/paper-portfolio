# Evaluation: Fuso Chemical Co.,Ltd. (TYO:4368) — 2026-12-27
## Bear case
The stock has fallen from 4,975 to 2,775 JPY in six months, 17.3% below its 200-day average, and nothing in our sources explains why [Certain]. A fall that large with no visible cause often front-runs an earnings or customer problem that the TTM figures do not yet show [Guessing]. Earnings are cyclical: ROIC halved from 23.2% to 10.4% and operating margin dropped to 18.8% in FY2024 [Certain], so the 5-year falling trend could resume. The 27.8% FCF margin and 123.4% conversion follow years of near-zero or negative FCF and are unlikely to last [Likely]; P/FCF below its 5y minimum overstates cheapness. On normal multiples the stock is not cheap: P/E 15.4x sits above its 14.6x median and P/B at 88% of its range [Certain]. The EV/EBITDA method's base of 2,662.83 is below the price [Certain]. Segment mix, customers and moat are unverified [Certain].
## Bull case
A net-cash balance sheet (net debt/EBITDA -0.96x), Altman Z 6.50 and Piotroski F 7 make a permanent loss unlikely [Certain]. The last 12 months reverse the 5-year decline: ROIC 14.0% to 17.0%, operating margin 24.6% to 26.4%, FCF margin 9.9% to 27.8% [Certain]; the FY2024 dip looks like a cycle trough plus heavy investment that is now paying back [Likely]. Margins held near 19% even at the trough, suggesting specification-driven products [Likely]. The stock trades below peers on P/E (15.4x vs 19.0x) and EV/EBITDA (7.5x vs 10.7x) [Certain], and the reverse DCF implies -2.1% revenue growth [Certain], undemanding if earnings hold. The DCF base of 3,518.09 points to real upside if FCF stays normalised [Likely].
## Decision
```json
{
  "ticker": "TYO:4368",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-margin specialty chemicals maker recovering from its FY2024 trough, but its unexplained six-month halving in price and mid-range normal multiples leave too little verified edge.",
  "rationale": "Quality and balance sheet are strong and the 12-month direction is improving, but the discount rests on a DCF fed by an unusually strong FCF year, the price is below its 200-day average, and the cause of the fall is unknown. Good but not compelling: AVOID.",
  "price_at_decision": 2775.00,
  "price_date": "2026-12-25",
  "research_note": "research/TYO-4368/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Over the last 1 and 3 years ROIC (+3.0pp / +2.3pp), operating margin (+1.8pp / +1.6pp) and FCF margin (+17.8pp / +40.0pp) are all rising [RA-T, IS-T, CF-T]; only the 5-year fiscal endpoints fall, from the FY2022-23 peak through the FY2024 trough.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Earnings cyclicality: the unexplained six-month fall from 4,975 to 2,775 JPY may anticipate a demand downturn like FY2024, when ROIC fell to 10.4% and FCF turned negative, which would cut both earnings and the FCF that drives the DCF. Next results Feb 5, 2027. Country risk is not adverse (macro overlay: context; Japan premium 0.5%).",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC TTM (ratios page) falls below 12%, signalling a return to the FY2024-type trough.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Operating margin TTM falls below 20%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "FCF margin TTM falls below 10%, meaning the FY2026 recovery was a capex-timing effect.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA rises above 0.5x, i.e. net cash gives way to leverage.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3518.09, "basis": "FCF margin holds near its TTM 27.8% [CF-T,IS-T] and the DCF method's base value of 3,518.09 is reached (fact sheet Fair value, DCF row)."},
    "base": {"probability": 0.5, "target_price_12m": 2950, "basis": "Earnings hold at TTM levels with operating margin near 26.4% [IS-T] and P/E stays around its current 15.4x, slightly above its 5y median of 14.6x [RA], giving modest upside from the close."},
    "bear": {"probability": 0.25, "target_price_12m": 1841.72, "basis": "A FY2024-type downturn (ROIC 10.4%, operating margin 18.8% [RA,IS]) takes EV/EBITDA to the method's bear value of 1,841.72 (fact sheet Fair value, EV/EBITDA row)."}
  },
  "entry_price": 2748,
  "entry_basis": "valuation file: base 3233 x 0.85; at that discount to fair value the same evidence would justify conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
