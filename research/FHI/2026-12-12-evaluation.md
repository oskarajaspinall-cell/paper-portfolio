# Evaluation: Federated Hermes, Inc. (FHI) — 2026-12-12
## Bear case
FHI is an active manager in structural fee decline against passive [Likely]. The money-market pool, its largest asset base, is rate- and allocation-sensitive: Q3 2026 money-market assets fell $27B QoQ and a $1.7B fixed-income redemption is flagged for Q4 (https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/) [Certain]. The **Direction change** is real: TTM ROIC fell from 35.5% to 33.4%, 6.1pp below its 2-year high of 39.5% [Certain]; operating margin is flat over five years at 27.8%, so the ROIC climb came mostly from buybacks, not a better business [Likely]. The fair value is flagged unreliable (DCF 103.75 vs P/E 42.82) [Certain]. Part of the score is trend strength (price above its 200-day average, up 17.4% in 12 months): if flows slow, that momentum can reverse into a de-rating toward the P/E 5y low of 9.7x [Likely]. P/B 3.3x is above its 5y max [Certain].

## Bull case
A net-cash (net debt/EBITDA -0.15x), high-return franchise (ROIC 33.4%, ROE 31.0%) priced at P/E 10.9x, 32% of its 5y range and 8% below peers, with a 9.04% FCF yield [Certain]. The reverse DCF implies revenue shrinking 7.4% in year 1, undemanding against record equity AUM of $110.5B, positive equity flows and $6.5B of institutional wins awaiting funding (Q3 transcript) [Likely]. The ROIC dip is a retreat from a FY2025 peak, not erosion: operating margin moved only -0.4pp and FCF margin rose +4.7pp over the year [Certain], so the decline looks temporary. Buybacks shrank the share count 5.11% YoY at a low multiple, compounding per-share value [Likely]. The price is only 3.4% above its 200-day average, not overextended, and beat SPY by +9.3pp over 3 months with a beta of 0.63 [Certain].

## Decision
```json
{
 "ticker": "FHI",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Only ROIC falls over the last year (35.5% -> 33.4%), from a FY2025 peak of 39.5% [RA-T]; operating margin is flat (-0.4pp) and FCF margin rose +4.7pp [IS-T, CF-T], net cash intact (-0.15x [RA]), and Q3 2026 beat with record equity AUM (https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Money-market outflows and active-fee pressure shrink AUM and revenue (money-market assets fell $27B QoQ in Q3, Q4 fixed-income redemption flagged; https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/), which would also de-rate a price supported partly by trend strength; offset so far by equity inflows and net cash. Macro overlay weight is context, no adverse country risk.",
  "veto": null
 },
 "thesis": "A net-cash, high-ROIC asset manager trading low in its own P/E and EV/EBITDA ranges and below peers, in a healthy uptrend, with buybacks compounding per-share value while equity flows offset money-market outflows.",
 "rationale": "Scorecard conviction 4: top quality and balance sheet, a temporary ROIC dip from a peak with margins intact, a below-median multiple and a healthy, not extended, uptrend. Python sizes it. Cash is near the floor at 14 holdings, so it replaces JKHY, a conviction-3 holding whose own thesis says the price already implies growth above its framework.",
 "price_at_decision": 60.52,
 "price_date": "2026-12-11",
 "research_note": "research/FHI/2026-12-12.md",
 "triggers": [
  {
   "text": "ROIC (trailing) falls below 25%",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 25
   }
  },
  {
   "text": "Operating margin (trailing) falls below 24%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 24
   }
  },
  {
   "text": "FCF margin (trailing) falls below 14%",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 14
   }
  },
  {
   "text": "Net debt/EBITDA rises above 1.0x",
   "check": {
    "source": "statistics",
    "field": "debtEbitda",
    "op": ">",
    "value": 1.0
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 83.44,
   "basis": "Equity wins fund and money-market assets stabilise, so the market accepts the mechanical base fair value 83.44 (DCF-led blend) [IS,BS,CF,RA,ST,HI]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 69.4,
   "basis": "P/E re-rates from 10.9x to its 5y median 12.5x [RA] on flat TTM earnings, below the unreliable DCF-led base because the P/E method (42.82) contradicts it."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 50.81,
   "basis": "Further money-market outflows and the flagged Q4 redemption (Q3 transcript) de-rate the price back to its 52-week low 50.81 [HI], near the P/E 5y low of 9.7x [RA]; below the mechanical bear 57.83."
  }
 },
 "replaces": "JKHY",
 "replacement_reason": "The BUY would breach the cash floor at 14 holdings; JKHY is a conviction-3 holding below the buy bar whose latest thesis says its price already implies growth above the company's framework, while FHI clears the bar at a below-median multiple.",
 "second_opinion": {
  "file": "research/FHI/2026-12-12-evaluation-2.md",
  "conviction": 4
 }
}
```
