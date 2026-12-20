# Evaluation: Science Applications International Corporation (SAIC) — 2026-12-20
## Bear case
The fall from 176.57 on results day to 152.44 is the market pricing next year, not noise: management guided FY2028 to start at ~2% organic growth amid RITS headwinds [Likely]. Organic growth is already only about 3% [company-reported] (https://www.sec.gov/Archives/edgar/data/1571123/000157112326000157/saic-20261030.htm), gross margin of 12.9% shows little pricing power and contracts are re-bid [Certain]. Leverage is high at 3.16x net debt/EBITDA, and the company just priced an upsized $500 million notes offering [Certain]. A continuing resolution funds the government only through December 2026, so a shutdown could hit revenue timing [Certain]. The price is still 26.8% above its 200-day average after a +48.8% year; if growth slows into FY2028 the multiple can de-rate back toward the EV/EBITDA fair value of 146.04, below today's price [Likely]. A new CFO adds execution risk [Guessing].
## Bull case
The business is working: on the rolling 12 months operating margin rose to 8.5% from 7.1%, FCF margin to 8.8% from 5.8% and ROIC to 12.9% [Certain]; there is no Direction change line. Q3 beat with guidance raised and a 10.5% adjusted EBITDA margin [Likely]. The dip is an overreaction to a known, contract-specific headwind (RITS), not lost share across the book [Likely]. The stock is cheap on cash: FCF yield 10.30%, P/FCF 9.7x at 17% of its 5y range and -28% vs peers [Certain]; the reverse DCF implies -8.0% revenue growth, far below the low-single-digit organic growth reported [Certain]. Shares outstanding fell 7.66% YoY, so buybacks compound per-share value [Certain]. Beta 0.27 and federal end-markets give little macro sensitivity [Certain].
## Decision
```json
{
  "ticker": "SAIC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cash-rich, buyback-led federal IT integrator with improving margins trading at a 10% FCF yield, held back by low organic growth and high leverage.",
  "rationale": "Margins and FCF are improving and the stock is cheap on cash, but organic growth is slowing into FY2028, leverage is high and the second valuation method sits below the price. Good but not compelling: no position.",
  "price_at_decision": 152.44,
  "price_date": "2026-12-18",
  "research_note": "research/SAIC/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling: rolling-12-month ROIC, operating margin and FCF margin all rose [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Organic growth stalls as RITS winds down and recompetes are lost, while leverage of 3.16x limits buybacks; with the price well above its 200-day average a slowdown would de-rate the multiple. Macro is context only and there is no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 7.5%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 7.5}},
    {"text": "FCF margin (TTM) falls below 6.0%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 6.0}},
    {"text": "ROIC (TTM) falls below 10.0%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10.0}},
    {"text": "Net debt/EBITDA rises above 3.8x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.8}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 205, "basis": "P/FCF re-rates toward the peer median 13.4x [RA, peers] as FY2027 guidance is met and buybacks continue; still below the DCF base 215.44."},
    "base": {"probability": 0.5, "target_price_12m": 170, "basis": "P/FCF moves back toward its 5y median 11.2x [RA] on TTM FCF, held back by ~2% FY2028 organic growth (Q3 transcript [OV]); well below the DCF-led base fair value 215.44, which assumes faster growth."},
    "bear": {"probability": 0.25, "target_price_12m": 131.51, "basis": "Growth stalls and a funding shutdown hits timing, so EV/EBITDA falls to the bear multiple of its own range, the EV/EBITDA bear value 131.51 [RA]."}
  },
  "entry_price": 135,
  "entry_basis": "Close to the EV/EBITDA bear value 131.51 and below the 2026-11 swing lows near 140.79 [HI]: at that price the 10% FCF yield would more than offset the growth slowdown.",
  "replaces": null,
  "replacement_reason": null
}
```
