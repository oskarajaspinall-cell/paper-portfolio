# Evaluation: CF Industries Holdings (CF) — 2026-12-12
## Bear case
CF earns a commodity spread, and TTM returns sit near a cycle high: ROIC 26.4% against 15.4% in FY2024, operating margin 38.5% against 29.1% [Certain]. The 3-year changes in ROIC, operating margin and FCF margin are all falling; the rolling rise in ROCE (16.6% to 20.8%) is a price upswing, not a better business [Likely]. FCF margin is 4.2pp below its 2-year high as Blue Point capex rises and FCF conversion slips to 95.4% [Certain]. The fall since our last research has no company-specific cause the note could find, so the market may be pricing a nitrogen-price roll-over before it shows in results [Guessing]. The EV/EBITDA method values the stock at only 140.42, and its bear at 76.39, near the 52-week low [Certain]. Buybacks at cyclically high earnings and the cash-funded Faustina deal risk overpaying at the top [Likely]. Macro is context only [Certain].
## Bull case
CF is the lowest-cost, largest ammonia producer, with cheap North American gas, net debt/EBITDA of 0.21x and an Altman Z of 3.15 [Certain]. At 7.5x P/E and 4.2x EV/EBITDA it trades low in its own 5-year ranges and well below peers, with a 13.29% FCF yield [Certain]. The reverse DCF implies -17.3% year-1 revenue growth, while Q3 ran at 97% ammonia utilisation and management called nitrogen fundamentals constructive into 2027 [Likely]. Shares outstanding fell 7.59% YoY, compounding per-share value [Certain]. Faustina adds capacity cheaply against a 15.7bn market cap, and projects target more mid-cycle EBITDA by 2030 [Likely]. Even the mechanical bear fair value of 114.22 sits above the 107.03 close [Certain]. The FCF-margin dip is investment (Blue Point), not erosion [Likely].
## Decision
```json
{
 "ticker": "CF",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "The 3-year falls in ROIC, operating margin and FCF margin measure from the 2022 nitrogen price peak (ROIC 51.0% FY2022) [RA]; the last 12 months are rising (ROIC +7.3pp, operating margin +6.6pp) [RA-T, IS-T], and the FCF-margin gap to its 2-year high reflects Blue Point capex with net debt/EBITDA at 0.21x (note section 5).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "A nitrogen-price downturn returning margins and ROIC toward the FY2024 trough (ROIC 15.4%) from near-peak TTM levels; the price already discounts part of it (reverse DCF -17.3%). Macro overlay is context only and finds no adverse country risk.",
  "veto": null
 },
 "new_evidence": {
  "type": "price_move",
  "text": "Close 107.03 on 2026-12-11 is 14.4% below the price at our 2026-11-15 AVOID at conviction 3, with no company-specific cause found; Q3 2026 results beat and management called nitrogen constructive into 2027 (https://stockanalysis.com/stocks/cf/transcripts/664386-q3-2026/)."
 },
 "thesis": "The lowest-cost North American ammonia producer, nearly unlevered with a 13.29% FCF yield, trades low in its own multiple ranges and below peers, where the price implies a revenue fall that Q3 results and guidance do not show.",
 "rationale": "The fall is unexplained by company news: Q3 beat, utilisation 97%, outlook constructive, balance sheet nearly unlevered. Cheap on own-history and peer multiples even after haircutting peak earnings. Conviction 4 at standard size; JKHY, held at conviction 3 with the price already above its framework, funds it.",
 "price_at_decision": 107.03,
 "price_date": "2026-12-11",
 "research_note": "research/CF/2026-12-12.md",
 "triggers": [
  {
   "text": "TTM gross margin falls below 36%, showing the nitrogen spread has compressed toward trough levels.",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 36
   }
  },
  {
   "text": "TTM ROIC falls below 15%, under the FY2024 trough of 15.4%.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 15
   }
  },
  {
   "text": "Net debt/EBITDA rises above 1.5x, signalling debt-funded deals or buybacks into a downturn.",
   "check": {
    "source": "statistics",
    "field": "debtEbitda",
    "op": ">",
    "value": 1.5
   }
  },
  {
   "text": "TTM FCF margin falls below 18%, showing capex or a weaker spread is eroding cash generation.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 18
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.2,
   "target_price_12m": 192.32,
   "basis": "Nitrogen stays constructive into 2027 as management guided (transcript Q3 2026) and the stock reaches the mechanical base fair value of 192.32 [IS,BS,CF,RA]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 140.42,
   "basis": "EV/EBITDA returns toward its 5y median 5.7x [RA] on earnings that fade from near-peak, matching the EV/EBITDA method's base of 140.42, below the through-cycle DCF because TTM ROIC 26.4% sits above its FY2025 level of 20.6% [RA]."
  },
  "bear": {
   "probability": 0.3,
   "target_price_12m": 76.39,
   "basis": "A nitrogen-price downturn takes returns back toward the FY2024 trough (ROIC 15.4%) [RA] and the stock to the EV/EBITDA bear value of 76.39, near the 52-week low of 75.87 [HI]."
  }
 },
 "replaces": "JKHY",
 "replacement_reason": "The portfolio holds 14 names with cash near the floor, so a full buy needs funding. JKHY is held at conviction 3, and its own thesis says the price already implies growth above the company's framework; CF is a conviction-4 idea with a larger discount to its own-history multiples and peers.",
 "second_opinion": {
  "file": "research/CF/2026-12-12-evaluation-2.md",
  "conviction": 4
 }
}
```
