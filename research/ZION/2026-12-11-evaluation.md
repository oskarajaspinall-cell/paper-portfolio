# Evaluation: Zions Bancorporation, National Association (ZION) — 2026-12-11
## Bear case
The fall has no identified company cause, and in regional banking an unexplained slide often precedes a credit disclosure [Guessing]. Q3 earnings growth came from low credit costs, not spread: NIM slipped to 3.23% from 3.28% [company-reported] and the efficiency ratio worsened to 61.9% [company-reported] [Certain]. Charge-offs of 0.02% look like a trough that can only normalise, and the macro overlay shows HY spreads +0.94pp in 3m with a 2y at 4.78% pricing further tightening, which pressures deposit costs and CRE credit [Likely]. ROE TTM of 16.7% sits above its 5-year run of 12.8%-14.7%, so earnings may be near a peak and a 7.0x P/E may be fair on normalised profits [Likely]. Mechanical fair value is flagged unreliable (methods disagree 4.3x) [Certain]. The moat is narrow at best, with fintechs, private credit and stablecoins named as new deposit risks [Likely]. The price is below both moving averages, so no trend support [Certain].
## Bull case
On reported numbers the business is working: Q3 EPS rose 20% YoY, NPAs are 0.50% of loans and charge-offs 0.02% [company-reported] [Certain]. The stock trades at 7.0x P/E, below its 5y minimum of 8.5x and well under the 11.1x peer median, and at 1.1x book, the floor of its 5y range [Certain]. The P/B + ROE method, the right one for a bank, gives a base of 83.73 [Likely]. Management guides 2%-4% loan growth, stronger 2027 NII and fees, and returns surplus capital through buybacks; shares fell 0.57% YoY [Certain]. Short interest is 4.56%, not crowded, and RSI 23.1 shows an oversold, sentiment-driven move partly explained by macro repricing of bank risk premia rather than any filing change (Risk Factors unchanged) [Likely].
## Decision
```json
{
 "ticker": "ZION",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {"decline_cause": "none", "decline_evidence": "Python finds nothing falling over 1 or 3 years: TTM ROE of 16.7% is above every fiscal year shown and Q3 EPS rose 20% with charge-offs at 0.02% [company-reported] (research/ZION/2026-12-11.md).", "moat": "narrow", "key_risk": "medium", "key_risk_text": "Credit normalisation from trough charge-offs plus deposit-cost pressure on NIM (already 3.23% from 3.28%) as the macro overlay shows spreads widening and a flat curve; the dip's cause is unidentified, so a CRE or AI/data-center credit problem cannot be ruled out before Q4 results on Jan 19, 2027. US-only business: no country risk.", "veto": null},
 "thesis": "A Western US regional bank earning a 16.7% ROE at 7.0x earnings and 1.1x book, priced for a credit or deposit problem its reported numbers do not yet show.",
 "rationale": "Cheap on every own-history and peer multiple with clean credit, but earnings are lifted by trough credit costs, NIM is slipping, the moat is narrow, fair value is flagged unreliable and the fall is unexplained with macro drifting toward bear. Scorecard gives 3: good but not compelling, so AVOID.",
 "price_at_decision": 56.93,
 "price_date": "2026-12-10",
 "research_note": "research/ZION/2026-12-11.md",
 "triggers": [
  {"text": "ROE (ratios page, TTM) falls below 12%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
  {"text": "Nonperforming assets rise above 0.80% of loans in a 10-Q (from 0.50%)"},
  {"text": "Net interest margin falls below 3.00% in a 10-Q"},
  {"text": "Annualised net charge-offs exceed 0.30% of average loans for two consecutive quarters"}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 79.7, "basis": "Credit stays clean through Q4 and P/E returns to its 5y median 9.8x [RA] on TTM earnings, below the P/B + ROE base of 83.73 (fact sheet fair value)."},
  "base": {"probability": 0.45, "target_price_12m": 62.1, "basis": "Earnings hold but NIM pressure persists; P/B re-rates only to the 1.2x peer median [RA], well below the unreliable mechanical base 96.32 because ROE is near a peak."},
  "bear": {"probability": 0.3, "target_price_12m": 47.0, "basis": "Macro overlay tilt toward bear (small, research/ZION/2026-12-11-macro.md): wider spreads lift charge-offs from 0.02% and P/B de-rates below its 1.1x 5y floor [RA]."}
 },
 "entry_price": null,
 "entry_basis": "Price is not the obstacle: the stock is already below every own-history multiple floor; conviction is held back by the unexplained fall, slipping NIM and peak-like credit costs, which Q4 results (Jan 19, 2027) must resolve.",
 "replaces": null,
 "replacement_reason": null
}
```
