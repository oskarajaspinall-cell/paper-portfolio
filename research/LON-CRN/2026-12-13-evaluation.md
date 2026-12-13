# Evaluation: Cairn Homes plc (LON:CRN) — 2026-12-13
## Bear case
Cairn is a single-country, cyclical housebuilder: ROIC of 16.4% TTM is a peak-of-cycle figure for a business whose returns sat at 5.6% in FY2021 [Certain]. The reverse DCF already implies revenue falling 21.4% in year 1, so the market prices a cycle turn; but if Irish demand or state support schemes weaken, earnings and the multiple fall together [Likely]. P/B is 1.9x, at 98% of its 5y range and far above UK peers at 0.6x, and EV/EBITDA is above peers [Certain]. The 5-year FCF margin fall (20.8% to 7.3% in FY2025) shows cash is lumpy and land-buying can swallow it again [Certain]. The price is above its 200-day average with momentum points possible; an extended price risks a de-rating if delivery growth slows [Likely]. Results are due 2026-12-17, days away [Certain]. No durable moat: supply catching up erodes returns [Likely].
## Bull case
Every quality line is rising and the last 12 months agree: ROIC up 5.3pp to its 2-year high, operating margin 18.0%, ROCE 18.6% [Certain]. The FCF margin Direction change is a recovery, not a break: -4.6% a year earlier to 18.8% TTM, driven by land and working-capital timing rather than margins, which kept rising [Likely]. The stock is cheap on cash: P/FCF 7.8x at 8% of its 5y range, FCF yield 12.88%, P/E 10.5x against peers at 12.5x [Certain]. Net debt/EBITDA fell every year to 0.99x, Altman Z 4.59, shares slightly shrinking [Certain]. Ireland's housing market is supply-constrained, supporting volumes [Guessing]. The price sits 6.6% above its 200-day average after a 30.4% 12-month gain, a healthy, not stretched, uptrend [Certain].
## Decision
```json
{
  "ticker": "LON:CRN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, lightly geared Irish housebuilder priced on a low cash multiple, but its returns are cyclical and lack a durable moat.",
  "rationale": "Quality, balance sheet and cash yield are strong, but returns are cyclical peak-ish levels with no durable moat, P/B sits at its 5y high, and results land within days. Good but not compelling; set by the scorecard.",
  "price_at_decision": 227.5,
  "price_date": "2026-12-11",
  "research_note": "research/LON-CRN/2026-12-13.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. FCF margin falls only over 5 fiscal years (20.8% to 7.3% in FY2025) while operating margin rose every year, and the TTM recovered to 18.8% from -4.6% a year earlier [CF-T,IS-T], consistent with land and working-capital timing (research/LON-CRN/2026-12-13.md section 2).",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "An Irish housing-cycle turn or change in state demand support cuts volumes and margins from cyclical-high returns, and the trend-strength valuation points leave room for a de-rating if delivery growth slows; medium likelihood within 12 months. Macro overlay is context only and flags no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "Net debt / EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FCF margin (TTM) turns negative again", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 271, "basis": "P/E re-rates to the 12.5x peer median [RA,P:LON:PSN,P:LON:TW,P:LON:BWY] on TTM earnings as returns hold at their 2-year high [RA-T]; the unreliable DCF-led fair value is not used."},
    "base": {"probability": 0.5, "target_price_12m": 235, "basis": "P/E stays near today's 10.5x, around its 5y median 10.2x [RA], with modest earnings growth from rising deliveries (H1 2026 results, [OV]); the flagged-unreliable mechanical fair value is ignored."},
    "bear": {"probability": 0.25, "target_price_12m": 163, "basis": "A cycle turn takes P/E back to its 5y low of 7.5x [RA] on TTM earnings, as the reverse DCF's implied revenue fall suggests is possible [fact sheet Fair value]."}
  },
  "entry_price": 190,
  "entry_basis": "Fair value is flagged unreliable, so no base x 0.85; anchored on the 52-week low area (172.80-190.20 6-month low [HI]) where P/E would sit near the bottom quartile of its 5y range [RA]; Python re-scores the price at which conviction reaches 4."
}
```
