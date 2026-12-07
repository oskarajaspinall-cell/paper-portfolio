# Evaluation: China Hongqiao Group Limited (HKG:1378) — 2026-12-07

## Bear case
Hongqiao is a price-taker in a commodity: gross margin swung from 13.8% (FY2022) to 27.9% TTM [IS], so today's 24.5% operating margin is near the top of its own cycle, not a new floor [Likely]. The shares fell 49.1% in 12 months and 24.4% in the last 20 sessions with no results, filing or headline to explain it [Certain]; an unexplained fall in a China-domiciled producer may be the market seeing an aluminum-price, capacity-policy or energy-cost change we cannot verify (the macro overlay found no confirmed regulator action) [Guessing]. ROCE is down 4.5pp in 12 months to 21.9% [RA-T], a first sign the peak is passing [Likely]. Shares outstanding rose 5.38% YoY, diluting holders [Certain]. The base fair value is flagged unreliable (methods disagree 3.1x; bear 2.56) [Certain], and the price is 37.7% below its 200-day average with no trend support [Certain]. No moat beyond an unverified cost position [Guessing].

## Bull case
At HKD 16.42 the stock trades at 3.3x EV/EBITDA (11th percentile of its 5y range) and 4.2x P/FCF, half the peer median, with a 23.91% FCF yield [RA,ST] [Certain]. The reverse DCF implies -18.8% revenue in year 1 [Certain]: the price already discounts a sharp downturn that current results do not show. Fundamentals are not deteriorating: ROIC is flat at 20.3% vs 21.0% a year earlier, operating margin is flat-to-up and FCF margin rose from 15.3% to 20.4% over 12 months [RA-T,IS-T,CF-T] [Certain], so the 5-year FCF-margin decline reflects the FY2022 trough, not a broken model [Likely]. The balance sheet is strong (net debt/EBITDA 0.26x, Altman Z 3.73) [Certain], so the company can absorb a cyclical downturn without distress [Likely]. Even a return of EV/EBITDA to its 5y median 4.6x would lift the shares well above today's price [Likely].

## Decision
```json
{
  "ticker": "HKG:1378",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists nothing falling over 1 or 3 years: ROIC is flat (21.0% to 20.3%) [RA-T], operating margin flat and FCF margin rising (15.3% to 20.4%) [IS-T,CF-T]. The ROCE drop of 4.5pp is the first sign of the cycle easing, weighed under key risk.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Aluminum/alumina margins revert from near-cycle-high levels (gross margin 27.9% TTM vs 13.8% in FY2022 [IS]) while the cause of the unexplained 49.1% 12-month fall is unverified. Country risk is not the key risk on the evidence: the overlay finds the yuan slightly stronger, the HKD pegged and no confirmed regulator, tax or capacity action, and the 3.5% country premium is already in fair value; an unverified China capacity or energy policy change remains a possible cause of the fall.",
    "veto": null
  },
  "thesis": "A low-leverage, highly cash-generative aluminum producer priced for a sharp earnings decline, but a commodity price-taker with no verified moat whose unexplained share-price collapse may signal the cycle turning.",
  "rationale": "Cheap on every multiple with a strong balance sheet, but margins sit near cycle highs, there is no moat, the fall is unexplained and the fair value is flagged unreliable. The dip is not shown to be an overreaction rather than the market pricing a downturn; the scorecard gives conviction 3, below the buy bar, so AVOID.",
  "price_at_decision": 16.42,
  "price_date": "2026-12-04",
  "research_note": "research/HKG-1378/2026-12-07.md",
  "triggers": [
    {"text": "Gross margin falls below 15%, the FY2022 trough level [IS].", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 15}},
    {"text": "ROIC falls below 10% [RA], showing the cycle has turned down.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Debt/EBITDA on the statistics page rises above 2.5x, a re-leveraging from today's level.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}},
    {"text": "A company, regulator or official source confirms a capacity cap, energy-price or tax change that cuts aluminum output or margins."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 25.08, "basis": "Margins hold near TTM levels and EV/EBITDA rerates toward its 5y median 4.6x [RA], matching the EV/EBITDA method's bull value of 25.08 in the fact sheet's fair value table."},
    "base": {"probability": 0.45, "target_price_12m": 17.0, "basis": "Earnings ease from the cycle high (ROCE already down 4.5pp [RA-T]) while P/FCF stays near its 5y median 4.1x [RA]; below the unreliable blended base of 36.97 because the through-cycle DCF's 47.76 assumes peak-level cash flows persist."},
    "bear": {"probability": 0.30, "target_price_12m": 8.77, "basis": "Margins revert toward the FY2022 trough (gross 13.8%, operating 8.8% [IS]), matching the EV/EBITDA method's bear value of 8.77 in the fair value table."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock is already at the 11th percentile of its 5y EV/EBITDA range; the obstacles are no moat, near-peak cyclical margins and an unexplained fall, which a lower price would not resolve.",
  "replaces": null,
  "replacement_reason": null
}
```
