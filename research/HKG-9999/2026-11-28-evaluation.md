# Evaluation: NetEase, Inc. (HKG:9999) — 2026-11-28
## Bear case
Q3 2026 missed on revenue and EPS as some self-developed games sold less [Certain] (https://www.fool.com/earnings/call-transcripts/2026/11/19/netease-ntes-q3-2026-earnings-call-transcript/); a hit-driven portfolio losing momentum is how game franchises de-rate for years [Likely]. The price is near its 52-week low of 150.30, -22.1% over 12 months and below both moving averages, so there is no trend support [Certain]. The rolling ROIC fell from 144.6% to 33.7% and FCF margin is 3.3pp below its 2-year high [Certain]; if the ROIC drop is not just a denominator effect it signals weaker capital returns [Guessing]. The margin gain came from lower revenue-sharing costs, not growth, and may not repeat [Likely]. Revenue is overwhelmingly mainland China, with game regulation unverified in the macro overlay [Likely]. P/E is above the peer median [Certain]. Plaintiff-firm solicitations add noise but no finding [Likely].
## Bull case
Profitability is at its peak, not falling: operating margin 36.6% TTM is a 2-year high, gross margin 68.2%, ROCE rising to 23.2% [Certain]. That ROCE rises while ROIC collapses points to an invested-capital denominator change, not weaker profits [Likely]. FCF margin of 41.7% is flat y/y and FCF/NI is 149.9% [Certain]. Net cash (net debt/EBITDA -3.84x) funds a dividend and ongoing buybacks [Certain]. EV/EBITDA 6.6x, P/FCF 9.5x and P/B 2.6x are all below their 5-year minimums, with a 10.56% FCF yield [Certain]. The reverse DCF prices -8.7% revenue growth in year 1, far worse than one soft quarter [Certain]; mechanical base fair value is 220.49 HKD [Certain]. Insiders own 45.31%, aligning management [Certain]. One quarter's title-level shortfall in a deep catalogue looks like an overreaction [Likely].
## Decision
```json
{
 "ticker": "HKG:9999",
 "decision": "ADD",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Python flags rolling ROIC (144.6% to 33.7%); operating margin is at its 2-year high of 36.6% and ROCE is rising to 23.2% [IS-T, RA-T], so the ROIC drop reflects the invested-capital denominator, and FCF margin is flat y/y [CF-T]; Q3 softness is title-level, not lost share (https://www.fool.com/earnings/call-transcripts/2026/11/19/netease-ntes-q3-2026-earnings-call-transcript/).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Self-developed game revenue keeps declining after the Q3 miss, showing the franchise pipeline is losing traction; China game regulation is an additional unverified tail risk.",
  "veto": null
 },
 "thesis": "A net-cash games franchise with operating margin at a 2-year high and a 41.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF, where the price implies a revenue decline one soft quarter does not justify.",
 "rationale": "Q3 missed on revenue, but margins, ROCE and cash conversion held or improved on a net-cash balance sheet, and valuation sits below 5-year minimums. The scorecard reaches the buy threshold on the same evidence as the last verdict, so ADD back toward the conviction-4 size; Python sizes it within cash above the floor and the caps.",
 "price_at_decision": 167.6,
 "price_date": "2026-11-27",
 "research_note": "research/HKG-9999/2026-11-28.md",
 "triggers": [
  {
   "text": "TTM operating margin falls below the FY2024 level of 28.1%, reversing the five-year expansion.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 28.1
   }
  },
  {
   "text": "TTM FCF margin falls below the FY2024 level of 36.5%, signalling cash generation is no longer keeping pace.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 36.5
   }
  },
  {
   "text": "TTM gross margin falls below the FY2024 level of 62.5%, indicating game-portfolio mix or monetization is deteriorating.",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 62.5
   }
  },
  {
   "text": "A new PRC regulation materially restricts game monetization, or a VIE-related regulatory action forces deconsolidation, as disclosed in a company filing or release."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 247.45,
   "basis": "New titles restore revenue growth and the market re-rates toward the mechanical bull fair value of 247.45 HKD, with EV/EBITDA moving back toward its 5y min of 9.3x [RA]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 205.0,
   "basis": "Margins hold near 36.6% [IS] while revenue is flat; price moves between the EV/Revenue base of 187.53 and the DCF base of 236.97, weighted lower for the Q3 revenue decline (https://www.fool.com/earnings/call-transcripts/2026/11/19/netease-ntes-q3-2026-earnings-call-transcript/)."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 148.12,
   "basis": "Self-developed game revenue keeps falling and the multiple stays below its 5y minimum, matching the mechanical bear fair value of 148.12 HKD [IS,RA]."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/HKG-9999/2026-11-28-evaluation-2.md",
  "conviction": 4
 }
}
```
