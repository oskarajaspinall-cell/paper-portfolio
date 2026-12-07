# Evaluation: Keyence Corporation (TYO:6861) — 2026-12-07
## Bear case
The price already discounts a lot: the reverse DCF implies 31.0% year-1 revenue growth, and EV/EBITDA of 22.6x sits +107% above the peer median [Certain]. The valuation points come from trend strength (+4.9% above the 200-day, +40.9% over 12 months), not a discount; the mechanical base fair value of 10,419.06 JPY is below the 15,400.00 close, though flagged unreliable [Certain]. An extended price risks a de-rating if the factory-automation recovery stalls [Likely]. The direction change cuts both ways: ROIC fell from 27.3% to 21.6% over five fiscal years and the last year's rebound (21.3% to 24.7%) looks cyclical, still 4.9pp below its 2-year high; FCF margin is 2.5pp below its high [Certain]. Regional mix is unverified, so FX and China-capex exposure are unknown [Guessing]. Piotroski F is only 5 [Certain].
## Bull case
Keyence earns economics peers cannot match: 84.6% gross margin, 53.8% operating margin and 24.7% ROIC TTM, with net cash (net debt/EBITDA -2.00x) and Altman Z 41.35 [Certain]. The 5-year decline was a capex-cycle trough with the balance sheet intact, not lost share: gross margin held flat around 82-85% throughout, and the rolling year shows operating margin and ROCE at their 2-year highs [Certain]. Direct-sales application engineering embedded on customer lines makes the returns durable [Likely]. Against its own history the stock is cheap: P/E 34.1x and EV/EBITDA 22.6x at the 13th percentile of their 5y ranges [Certain]. The uptrend is healthy, not overextended, with RSI 52.0 and the price at its 50-day [Certain]. Physical-AI and automation demand could extend the recovery [Guessing].
## Decision
```json
{
  "ticker": "TYO:6861",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over the last 1 or 3 years: the 5-fiscal-year decline in ROIC (27.3% to 21.6% [RA]) and operating margin (55.4% to 51.0% [IS]) has reversed in the rolling 12 months (ROIC 21.3% to 24.7%, op margin 51.2% to 53.8% [RA-T, IS-T]), with gross margin flat throughout: a capex-cycle trough, not lost pricing power.",
    "moat": "wide",
    "key_risk": "medium",
    "key_risk_text": "De-rating: the price implies 31.0% year-1 revenue growth (reverse DCF) at a large peer premium; if the automation recovery stalls the multiple can compress even with margins intact. Country risk is not the key risk: the overlay rates it low (JPY premium 0.5%, small yen move).",
    "veto": null
  },
  "thesis": "A wide-moat, net-cash automation franchise recovering from a capex-cycle trough, trading at the low end of its own 5-year multiple range but far above peers and mechanical fair value.",
  "rationale": "Exceptional net-cash franchise in a healthy uptrend and cheap versus its own history, but the scorecard lands at 3: the probability-weighted scenarios sit at about today's price, so the trend earns no value bonus, and the peer premium plus a demanding implied growth rate carry de-rating risk. Good but not compelling; no position.",
  "price_at_decision": 15400.00,
  "price_date": "2026-12-04",
  "research_note": "research/TYO-6861/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 48%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 48}},
    {"text": "ROIC (TTM) falls below 18%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 18}},
    {"text": "Gross margin (TTM) falls below 80%, signalling lost pricing power", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 80}},
    {"text": "FCF margin (TTM) falls below 28%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 28}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 17748.77, "basis": "EV/EBITDA re-rates toward its 5y median 26.7x [RA] as the margin recovery continues, matching the EV/EBITDA method's base fair value 17,748.77 (fact sheet fair value section)."},
    "base": {"probability": 0.5, "target_price_12m": 15400.00, "basis": "Multiples hold near the 13th percentile of the 5y range [RA] with TTM margins steady; above the unreliable blended fair value because the DCF (6,754.20) ignores the wide moat and net cash."},
    "bear": {"probability": 0.25, "target_price_12m": 12325.30, "basis": "Automation recovery stalls and the multiple de-rates below its 5y low toward peers [RA], landing at the blended bull fair value 12,325.30 (fact sheet fair value section)."}
  },
  "entry_price": 13810.00,
  "entry_basis": "Base fair value is flagged unreliable (methods disagree 2.6x), so not base x 0.85; instead the 2026-11-20 swing low 13,810.00 [HI], where the expected 12-month value from these scenarios would sit clearly above the price.",
  "replaces": null,
  "replacement_reason": null
}
```
