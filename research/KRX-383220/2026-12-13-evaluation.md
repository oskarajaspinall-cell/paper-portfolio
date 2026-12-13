# Evaluation: F&F Co., Ltd (KRX-383220) — 2026-12-13
## Bear case
Returns have fallen year after year: ROIC from 43.7% (FY2021) to 18.5% TTM, operating margin from 29.6% to 24.2% [RA, IS] [Certain]. The direction change is not reassuring: ROIC sits 5.7pp below its 2-year high and ROCE fell 2.4pp in the last 12 months [RA-T] [Certain], and Q3 2026 operating income declined again (nasdaq.com headline, cause unread) [Likely]. No guided reset or one-off explains the slide; it reads as brand maturity, which rarely reverses [Likely]. The FCF margin rebound (4.1% to 21.7%) follows a negative FY2024 and looks like lumpy working capital, not a better business [Likely]. The price is below its 200-day average with a 6-month fall of 24.4% [HI] [Certain]: no trend support. Geographic mix, including any China exposure, is unknown [Certain], and the reverse DCF says the market expects revenue to fall 22.1% [Certain]; cheapness may be a value trap. BOK tightening is a mild domestic demand drag [Likely].
## Bull case
Even after the slide, this is a high-return, net-cash business: ROIC 18.5%, operating margin 24.2%, gross margin 66.9%, net debt/EBITDA -0.20x [RA, IS] [Certain]. Every multiple sits below its 5-year minimum: P/E 4.8x vs a 8.0x median, EV/EBITDA 3.4x vs 5.7x, P/FCF 5.5x, FCF yield 18.31% [RA, ST] [Certain]. Operating margin was flat over the last 12 months (+0.3pp) [IS-T], suggesting the decline may be stabilising [Guessing]. Cash conversion recovered to 87.9% TTM and the share count is not diluting [CF, ST] [Certain]. Insiders own 29.47%, aligning management [Certain]. If revenue merely holds instead of falling 22.1% as priced, a re-rating toward the 5-year median EV/EBITDA is plausible [Likely]. The won strengthened against the dollar, a translation tailwind [Certain].
## Decision
```json
{
  "ticker": "KRX:383220",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "ROIC fell every fiscal year from 43.7% (FY2021) to 18.6% (FY2025) and operating margin from 29.6% to 24.2% [RA, IS]; ROCE is still down 2.4pp over the last 12 months [RA-T] and Q3 2026 operating income declined again (https://www.nasdaq.com/articles/ff-co-operating-income-declines-q3). No guided reset, one-off or investment phase is identified; the note reads it as brand maturity.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Continued brand fatigue keeps eroding margins and returns (the reverse DCF prices a steep revenue fall), with an unverified China exposure. Country risk is adverse (BOK raised 25bp to 3.25% on 2026-11-26, bok.or.kr) but is not the key risk: it is a mild demand drag offset by a firmer won, while the return decline is company-specific and predates it.",
    "veto": null
  },
  "thesis": "A net-cash, high-return Korean apparel brand owner priced below its 5-year minimum multiples, but with returns in steady structural decline and no evidence yet that the slide has stopped.",
  "rationale": "Very cheap with a strong balance sheet, but ROIC and margins have fallen every year without a temporary cause, Q3 fell again and the price is in a downtrend. Good but not compelling: the scorecard lands below the buy bar, so no position; cash is acceptable.",
  "price_at_decision": 62900.00,
  "price_date": "2026-12-11",
  "research_note": "research/KRX-383220/2026-12-13.md",
  "triggers": [
    {"text": "TTM operating margin falls below 20% (statistics page)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM ROIC falls below 15% (statistics page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 10% (statistics page)", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Positive: two consecutive quarters of year-on-year operating income growth in the company's quarterly reports, showing the return decline has stopped"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 89531.74, "basis": "Margins stabilise (operating margin flat over 12 months [IS-T]) and EV/EBITDA returns to its 5y median 5.7x [RA], matching the EV/EBITDA method's base of 89,531.74 [valuation file]; the DCF base is excluded as flagged unreliable."},
    "base": {"probability": 0.5, "target_price_12m": 63463.09, "basis": "Returns keep drifting lower as in the 3-year trend [RA-T] and the multiple stays depressed near the EV/EBITDA method's bear value of 63,463.09 [valuation file], roughly the current price."},
    "bear": {"probability": 0.25, "target_price_12m": 56500.00, "basis": "Further operating income declines after the Q3 2026 drop (nasdaq.com headline [OV]) push the price back to its 52-week low of 56,500 [HI]; the mechanical bear of 14,816.85 is ignored as part of an unreliable fair value."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades below its 5-year minimum multiples, and the barrier is a structural decline in returns with no sign of stabilising. A lower price would not change the decision; evidence of operating income growth would.",
  "replaces": null,
  "replacement_reason": null
}
```
