# Evaluation: East West Bancorp (EWBC) — 2026-12-14
## Bear case
The fall has no identified stock-specific cause: no earnings-type reaction and no headline explains it [Certain], so we may be buying into unseen information. The 10-Q flags China conditions as adding uncertainty to cross-border activity and quarterly ROATCE fell year on year [company-reported] [Certain]; TCE slid from 10.54% to 10.02% as assets outgrew equity [company-reported] [Certain]. The macro overlay shows the Fed hiking again and high-yield spreads up 1.15pp in ~3m, its tilt toward bear [Certain]; for a bank that means credit costs and a lower P/B [Likely]. P/B of 1.7x sits at its 5y median and well above the 1.1x peer median, so a de-rating toward the 1.5x low is plausible [Likely]. The FCF margin direction change (falling over five years, rising over the last 12 months) is bank cash-flow noise, not evidence either way [Likely]. The mechanical fair value is flagged unreliable (methods disagree 3.8x) [Certain].
## Bull case
Q3 2026 was a record quarter for revenue, NII and EPS, with FY NII growth guidance raised to 9%-10% and charge-off guidance lowered [Likely]. ROE of 16.6% TTM has held near 16-19% for five years [Certain], and a Q3 efficiency ratio of 34.40% [company-reported] points to a real cost advantage [Likely]. At 10.6x P/E the stock trades below its 5y median 11.4x and 8% below peers, with a 13.69% FCF yield [Certain]. The reverse DCF implies -4.0% revenue growth, which looks too pessimistic against record revenue [Likely]. RSI of 21.9 and the price near its 6-month low suggest the move is a sector/macro de-rating rather than a broken franchise [Guessing]. Buybacks continue modestly (shares -0.45% YoY) [Certain]. The best-method P/B + ROE base of 119.87 sits above the price [Certain].
## Decision
```json
{
  "ticker": "EWBC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; ROE TTM 16.6% is above FY2025 15.9% [RA] and FCF margin is rising over the last 12 months [CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit deterioration in CRE/C&I as the Fed tightens and spreads widen (macro overlay), compressing P/B toward its 1.5x low. US-China country risk is a tail inside this, not the key risk: CNY is stable and no new event is confirmed (overlay country_risk).",
    "veto": null
  },
  "thesis": "A high-ROE, low-cost regional bank with record Q3 results de-rated with banks on rising rates and spreads; fair-to-cheap but not clearly mispriced.",
  "rationale": "The fall is unexplained by company news and fits a sector de-rating; the business case is intact but the valuation discount is modest, the fair value unreliable and macro tilts toward bear. Good but not compelling: AVOID, re-check at Q4 results.",
  "price_at_decision": 111.20,
  "price_date": "2026-12-11",
  "research_note": "research/EWBC/2026-12-14.md",
  "triggers": [
    {"text": "ROE TTM (ratios page) falls below 13%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 13}},
    {"text": "Shares outstanding change YoY above 3% (forced dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "TCE ratio (10-Q) falls below 9%"},
    {"text": "Net interest margin (10-Q/earnings release) below 3.25%"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 137.77, "basis": "P/B + ROE bull value [RA,BS] as spreads retrace and NII grows at the raised 9%-10% guidance (Q3 call transcript); near the 52-week high of 137.47 [HI]."},
    "base": {"probability": 0.45, "target_price_12m": 119.87, "basis": "P/B + ROE base value, the best method [RA,BS]: ROE holds near 16.6% [RA] and P/B stays near its 1.7x median."},
    "bear": {"probability": 0.30, "target_price_12m": 98.11, "basis": "P/B de-rates toward its 1.5x 5y low [RA] on credit costs; probability raised a small step per the macro overlay's tilt toward bear (research/EWBC/2026-12-14-macro.md)."}
  },
  "entry_price": 98.11,
  "entry_basis": "P/B back at its 5y low of 1.5x [RA] (the fair-value base x 0.85 sits above the price and the fair value is flagged unreliable).",
  "replaces": null,
  "replacement_reason": null
}
```
