# Evaluation: Home BancShares, Inc. (HOMB) — 2026-12-11
## Bear case
The fall is not unexplained: credit is turning. Non-performing loans rose to 1.19% of loans from 0.54% at year-end, driven by one $92.1M relationship, and allowance coverage of NPLs fell to 162.45% from 350.17% [company-reported] [Certain]. Q3 booked no provision despite that, so earnings may be flattered and a catch-up reserve build could hit 2027 EPS [Likely]. P/E of 10.9x below its 5y minimum may be the market pricing exactly this [Likely]. Quality is only adequate: ROE 11.1% TTM, flat for five years, Piotroski F of 4 [Certain]. FCF margin fell over five fiscal years; for a bank this is mostly cash-flow noise, but it removes a support [Likely]. Revenue missed in Q3 and NIM eased to 4.53% from 4.56% [Certain]. The fair value is flagged unreliable (methods disagree 3.0x); the best method's base, 28.68, sits only modestly above the price [Certain]. No uptrend: price is below its 200-day average [Certain].

## Bull case
A high-margin regional franchise at a historic-low multiple. Net margin 43.4% TTM and NIM 4.53% [company-reported] are top-tier for a regional bank, pointing to a low-cost deposit base [Likely]. P/E 10.9x is below the 5y minimum of 11.5x and below peers' 11.6x; P/B 1.2x is below its 5y minimum [Certain]. Q3 was a record quarter, the board raised the buyback, and FCF yield is 8.97% with TTM FCF conversion at 98.4% [Certain]. The NPL rise is concentrated in one relationship, coverage remains above 100%, and short interest is only 2.30%, so the market is not positioned for a credit blow-up [Likely]. FCF margin has recovered over the last 12 months (34.0% to 42.8%), so the 5-year fall reflects bank cash-flow lumpiness, not a broken model [Likely]. If credit stays contained into the Jan 13, 2027 results, the multiple should mean-revert [Guessing].

## Decision
```json
{
  "ticker": "HOMB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROE (11.1% TTM) and net margin (43.4%) are flat [RA, IS] and FCF margin rose over the last 12 months from 34.0% to 42.8% [CF-T]. The 5-year FCF-margin fall in the Direction change line is bank cash-flow timing, not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit: NPLs rose to 1.19% of loans from 0.54% and NPL coverage fell to 162.45% from 350.17% [company-reported, 10-Q], with no Q3 provision; a further large non-accrual or reserve build would cut earnings and keep the multiple at its lows. Concentrated in one relationship so far, hence medium. Macro is context only (overlay), not the key risk.",
    "veto": null
  },
  "thesis": "A high-margin regional deposit franchise trading below its 5-year P/E and P/B minimums, worth owning only once the credit uptick is shown to be contained.",
  "rationale": "Cheap on P/E and P/B with a record Q3 and buybacks, but ROE is only about 11%, NPLs doubled with falling coverage and no provision, and the fair value is unreliable. The dip looks like credit being priced, not a clear overreaction; conviction stays below the buy bar.",
  "price_at_decision": 26.65,
  "price_date": "2026-12-10",
  "research_note": "research/HOMB/2026-12-11.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 9%, showing earnings power has broken down", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9}},
    {"text": "Net (profit) margin TTM falls below 38%, e.g. from a reserve build or NIM compression", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 38}},
    {"text": "Non-performing loans exceed 2.0% of total loans in a 10-Q/10-K (sec.gov MD&A credit quality)"},
    {"text": "Allowance coverage of non-performing loans falls below 100%, or another large relationship goes to non-accrual, in the next filing"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 31.38, "basis": "Credit proves contained at the Jan 13, 2027 results and P/B re-rates to the P/B+ROE bull value of 31.38 [fact sheet fair value], near the 52-week high of 31.70 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 28.68, "basis": "ROE holds near 11.1% [RA] and P/B recovers toward its 5y range low of 1.3x, matching the best-method (P/B+ROE) base of 28.68; the blended base of 33.79 is discounted because the fair value is flagged unreliable."},
    "bear": {"probability": 0.25, "target_price_12m": 24.0, "basis": "NPLs keep rising and a catch-up provision cuts earnings [10-Q, note section 2], pushing the price below the P/B+ROE bear value of 25.07 and the 52-week low of 25.50 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: even at a deep discount the scorecard stays short of 4 (adequate ROE and the open credit question hold it back). A buy needs evidence that the NPL rise is contained, not a lower price.",
  "replaces": null,
  "replacement_reason": null
}
```
