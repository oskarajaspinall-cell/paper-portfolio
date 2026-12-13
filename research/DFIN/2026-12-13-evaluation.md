# Evaluation: Donnelley Financial Solutions (DFIN) — 2026-12-13
## Bear case
The TTM FCF margin of 22.7% rests on working capital: FCF conversion of 183.7% of net income is not repeatable, so the 11.92% FCF yield and the DCF base of 79.16 overstate steady-state cash [Likely]. Capital-markets transactional revenue follows IPO/M&A volume, and the 10-Q added language on tariff-driven volatility [Certain]; a deal slump would hit the highest-margin slice [Likely]. The five-year falls in ROIC (35.4% to 20.7%) and operating margin came off the 2021 transaction peak; the last-12-month rebound in ROCE and operating margin (the Direction change lines) could reverse with the deal cycle [Likely]. The price is 23.8% above its 200-day average after a +65.5% six-month run: if growth slows, a de-rating toward the EV/Revenue values (base 50.47) is the risk [Likely]. Mechanical base upside is only +12.9% [Certain].
## Bull case
Recurring compliance software is taking share from print: ActiveDisclosure net sales up $16.3 million over nine months [company-reported] (https://www.sec.gov/Archives/edgar/data/1669811/000119312526437777/dfin-20260930.htm) [Likely]. Gross margin rose to 64.7% (+5.0pp over five years) and the last 12 months show ROCE 22.8% to 26.9% and operating margin 18.9% to 20.0%, so the mix shift is lifting returns, not a cycle alone [Likely]. Balance sheet is strong: net debt/EBITDA 0.66x, Altman Z 4.76, Piotroski 7 [Certain]. Shares fell 10.52% year on year via buybacks [Certain]. P/E 16.4x sits at 21% of its 5y range and 43% below peers; P/FCF 8.4x is below its 5y minimum [Certain]. The reverse DCF implies revenue shrinking 6.5% in year 1, too pessimistic for a compliance-led grower [Likely]. Q3 beat and Q4 guidance were above consensus [Likely].
## Decision
```json
{
  "ticker": "DFIN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cash-rich compliance-software shift at a below-history multiple, but the cash flow behind the low multiple is flattered by working capital and the deal cycle drives the margin.",
  "rationale": "Quality, direction and balance sheet are strong and the trend is healthy, but the value blend offers only modest upside after a sharp run, TTM FCF is inflated by working capital and the deal cycle is a medium risk. Scorecard gives 3: good, not compelling, so no position.",
  "price_at_decision": 61.64,
  "price_date": "2026-12-11",
  "research_note": "research/DFIN/2026-12-13.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; the five-year falls in ROIC and operating margin run from the 2021 capital-markets transaction peak, and the last 12 months show ROCE 22.8% to 26.9% and operating margin 18.9% to 20.0% [RA-T, IS-T], with net debt/EBITDA 0.66x [BS,IS].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A capital-markets deal slump combined with FCF normalising from working-capital-inflated levels would cut margins and de-rate a price that sits well above its 200-day average; moderately likely within 12 months. Macro weight is context; no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 17%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "FCF margin (TTM) falls below 12%, showing the working-capital boost reversed below the 5-year level", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "Software solutions net sales growth (10-Q MD&A) turns negative year on year"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 79.16, "basis": "Software mix keeps lifting margins and FCF holds near TTM, so the DCF base value 79.16 [IS,CF,RA] is earned."},
    "base": {"probability": 0.5, "target_price_12m": 69.59, "basis": "Compliance growth continues while FCF normalises somewhat; the blended base fair value 69.59 [IS,BS,CF,RA,ST,HI] is reached."},
    "bear": {"probability": 0.25, "target_price_12m": 45.43, "basis": "A deal slump and FCF reverting cut margins and the stock de-rates to the EV/Revenue bear value 45.43 [IS,BS,CF,RA,ST], near its September swing lows [HI]."}
  },
  "entry_price": 59.15,
  "entry_basis": "valuation file: base 69.59 x 0.85"
}
```
