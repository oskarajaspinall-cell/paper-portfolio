# Evaluation: First Financial Bancorp. (FFBC) — 2026-12-21
## Bear case
This is an ordinary regional bank: ROE of 10.7% TTM has been flat for five years inside a 9.0–11.9% band, and net margin has slipped 2.7pp [Certain]. Growth is bought with stock: shares outstanding are up 7.75% YoY after the all-stock BankFinancial deal, and Finward closes in January 2027, so per-share returns depend on integration [Certain]. The stock is 15.1% below its 200-day average with 3-month momentum of -17.3%, short interest rising, and the researcher found no company-specific cause for the fall; CRE payoffs and rate-related capital marks were flagged on the Q3 call, and credit metrics (NPLs, charge-offs, CET1) were not read [Likely]. The FCF-margin direction change (rising to 78.4% TTM) is bank cash-flow noise, not evidence either way [Likely]. Fair value is flagged unreliable; the best method (P/B + ROE) puts base at 27.24, barely above the price [Certain].
## Bull case
Q3 2026 was a record quarter: adjusted EPS up 11% year on year, a 4.07% NIM and record fee income, with Q4 guided to a higher NIM and moderated expenses [Certain]. P/E of 9.3x sits at the 20th percentile of its own 5y range (median 10.6x) and P/B is 1.0x, so a re-rating to history needs only stable earnings [Certain]. The price implies -7.2% revenue growth in year 1 while loans are growing and Finward is expected to be accretive [Likely]. RSI of 22.8 suggests the sell-off is stretched [Likely]. Core-deposit franchises across Ohio, Indiana, Kentucky and Chicago give a narrow but real funding advantage [Likely].
## Decision
```json
{
  "ticker": "FFBC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A fairly priced, average-return regional bank whose acquisition-led growth and unexplained sell-off do not add up to a high-conviction buy.",
  "rationale": "ROE near 10.7% is middling, the best fair-value method sits barely above the price, the shares are in a downtrend with no verified cause, and credit quality was not checked. Cheap on own-history P/E, but not compelling; cash is acceptable.",
  "price_at_decision": 26.55,
  "price_date": "2026-12-18",
  "research_note": "research/FFBC/2026-12-21.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python flags nothing falling over 1 or 3 years; ROE is flat (+0.8pp [RA]). The 5-year FCF-margin decline is bank cash-flow noise (59.3%, 28.8%, 58.2%, 31.9%, 37.1% [CF,IS]) and it is rising over the last 12 months (33.1% -> 78.4% [CF-T]).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit or integration: an unexplained fall in a lender with CRE payoffs and rate-related capital marks flagged on the Q3 call, credit metrics unread, and the Finward deal closing in January 2027 on top of 7.75% dilution; a credit miss or a dilutive integration would break the re-rating case.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE falls below 8% TTM (statistics page).", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net margin falls below 25% TTM (statistics page).", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 25}},
    {"text": "Shares change YoY rises above 12%: dilution outrunning earnings.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 12}},
    {"text": "Company-reported net interest margin falls below 3.7% in a 10-Q/10-K, or the Finward closing slips past mid-2027."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 31.97, "basis": "P/E re-rates to its 5y max of 11.2x [RA] on TTM earnings as the record Q3 run-rate and Finward accretion hold (Q3 call, https://stockanalysis.com/stocks/ffbc/transcripts/712438-q3-2026/)."},
    "base": {"probability": 0.5, "target_price_12m": 27.24, "basis": "P/B + ROE base value 27.24 [fact sheet fair value, best method], consistent with P/B 1.0x at its 5y median [RA] and ROE flat near 10.7%; the blended fair value is flagged unreliable so the FCFE figure is not used."},
    "bear": {"probability": 0.25, "target_price_12m": 24.33, "basis": "P/B + ROE bear value 24.33 [fact sheet fair value] if CRE payoffs or capital marks flagged on the Q3 call turn into credit costs, near P/E 8.8x at its 5y min [RA]."}
  },
  "entry_price": 23.15,
  "entry_basis": "valuation file: P/B + ROE base 27.24 x 0.85 (the blended base 33.24 is flagged unreliable, so the best method is used); the scorecard re-scores the exact level.",
  "replaces": null,
  "replacement_reason": null
}
```
