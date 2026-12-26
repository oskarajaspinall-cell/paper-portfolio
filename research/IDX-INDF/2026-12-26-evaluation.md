# Evaluation: PT Indofood Sukses Makmur Tbk (IDX:INDF) — 2026-12-26
## Bear case
INDF is a holding company, and the cheapness may be permanent: a low multiple can reflect a holding-company discount and minority leakage through listed subsidiaries such as ICBP, so the 27.22% FCF yield may not reach INDF holders [Guessing]. Segment mix, payout and share-count data are [data unavailable], so capital return is unverified [Certain]. Operating margin slipped 0.9pp over the last year to 19.3%, below the 20.4% FY2024 high [Certain]; with wheat and palm-oil inputs that may be commodity pressure rather than a one-off [Likely]. The controlling holder is not shown and insiders own 0.02%, so related-party flows are unchecked [Certain]. Altman Z of 2.01 is grey-zone [Certain]. The rupiah, Bank Indonesia policy and any food price controls could not be verified (macro overlay) [Certain]. The mechanical fair value is flagged unreliable; the P/E leg (base 8,807 IDR) is the credible anchor [Likely].

## Bull case
A domestic staples franchise at 6.0x P/E (11th percentile of its 5y range) and 4.3x EV/EBITDA, below its 5y minimum of 4.7x and 22% under peers [Certain]. Returns are improving: ROIC 13.9% TTM is at its 2-year high, up from 11.5% in FY2021 [Certain]. FCF margin rose 3.3pp in the last year to 12.9%, and FCF has exceeded net income every year since FY2021 [Certain]. Net debt/EBITDA fell from 1.53x to 0.55x, so the balance sheet is no constraint [Certain]. Gross margin held in a 30.5-34.9% band through commodity swings, consistent with brand and distribution scale in noodles and flour [Likely]. The price sits 5.7% above its 200-day average with RSI 50.4, so it is working without being stretched [Certain]. Near-zero beta (0.06) makes it a diversifier [Certain]. A re-rating only to the 5y median P/E of 7.2x is upside without any growth [Likely].

## Decision
```json
{
  "ticker": "IDX:INDF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python flags nothing falling over 1 or 3 years. Operating margin is 0.9pp lower than a year earlier (19.3% vs 20.2% TTM, IS-T) but still 1.8pp above three years ago, with gross margin in its 30.5-34.9% band and ROIC at its 2-year high.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Holding-company leakage: cash generated in listed subsidiaries may not reach INDF holders, keeping the discount permanent (note section 6, [Likely]). Indonesian country risk (rupiah weakness lifting imported wheat costs, food price controls) is real but unverified in the macro overlay and gross margin has absorbed past commodity swings, so it is the second risk, not the key one.",
    "veto": null
  },
  "thesis": "A de-levered Indonesian staples group with rising ROIC and FCF trades below its own 5-year EV/EBITDA floor, if the holding-company structure lets the cash reach shareholders.",
  "rationale": "Scorecard sets conviction 3. The discount is real on earnings multiples, but the fair value is unreliable, capital return and the minority structure are unverified, and the moat is narrow. Good but not compelling: AVOID.",
  "price_at_decision": 7250.00,
  "price_date": "2026-12-23",
  "research_note": "research/IDX-INDF/2026-12-26.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 11%, back under the FY2021-23 levels.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 11}},
    {"text": "Operating margin (TTM) falls below 17%, under the FY2022 low of 17.0%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "FCF margin (TTM) falls below 8%, under the FY2022 low of 8.7%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA (ratios page, site definition) rises above 1.5x, reversing the de-leveraging."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 10000, "basis": "P/E re-rates toward the upper half of its 5y range (median 7.2x, max 9.3x [RA]) as rising FCF margin (12.9% TTM [CF-T]) and lower leverage narrow the holding-company discount; set from P/E, not the unreliable blend."},
    "base": {"probability": 0.5, "target_price_12m": 8700, "basis": "P/E returns to its 5y median 7.2x from 6.0x [RA] on flat TTM earnings, close to the P/E method's base of 8,807 IDR; the DCF-led blend is flagged unreliable and not used."},
    "bear": {"probability": 0.3, "target_price_12m": 6770, "basis": "P/E falls to its 5y minimum 5.6x [RA] as input costs squeeze the operating margin further (down 0.9pp in the last year [IS-T]), matching the P/E method's bear of 6,765.66 IDR."}
  },
  "entry_price": 6200,
  "entry_basis": "The fair value is unreliable, so not base x 0.85; the October swing low of 6,200.00 IDR [HI] puts P/E near its 5y minimum 5.6x [RA], a deeper discount at which the same evidence would score conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
