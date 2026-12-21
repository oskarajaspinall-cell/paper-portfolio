# Evaluation: NetEase, Inc. (HKG:9999) — 2026-12-21
## Bear case
The market is not buying the numbers: the price is 11.1% below its 200-day average, -21.0% over 12 months and near its 52-week low of 150.30, with the 50-day below the 200-day [Certain]. Rolling ROIC fell from 144.6% to 33.7% and sits far below its 2-year high of 237.1%; FCF margin is 3.3pp below its 2-year high of 45.0% [Certain]. If the ROIC collapse is more than a denominator effect, capital returns are weakening [Guessing]. Earnings rest on hit-driven games whose franchises can fade, and the moat is not contractual [Likely]. Revenue is predominantly mainland China; game regulation and capital controls are real but unverified in the macro overlay [Likely]. On P/E it is 22% above the peer median, so it is not cheap on earnings [Certain]. Insiders hold 45.31%, concentrating control [Certain]. Buybacks only offset dilution, with shares up 0.39% [Certain].
## Bull case
Profitability is at its best, not falling: TTM operating margin 36.6% is its 2-year high, gross margin 68.2%, ROCE rising to 23.2% [Certain]. ROCE and margins rising while ROIC falls points to a shrinking invested-capital base in a cash-heavy balance sheet, not lower profits [Likely]. FCF margin of 41.7% is flat year on year, FCF conversion 149.9% [Certain]. Net cash (net debt/EBITDA -3.84x) funds a dividend and continuing buybacks [Certain]. EV/EBITDA 6.5x, P/FCF 9.4x and P/B 2.6x are all below their 5-year minimums, with a 10.66% FCF yield [Certain]. The reverse DCF prices -8.4% year-1 revenue, while margins and revenue are rising [Likely]. Base fair value 217.04 HKD already carries a 3.5% China risk premium [Certain]. The Where Winds Meet expansion on 25 Dec is a minor catalyst [Guessing].
## Decision
```json
{
 "ticker": "HKG:9999",
 "decision": "ADD",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Python flags rolling ROIC (144.6% to 33.7%) [RA-T]; over the same year operating margin rose to its 2-year high of 36.6% [IS-T] and ROCE rose to 23.2% [RA-T], so the drop reflects the invested-capital denominator of a cash-heavy balance sheet, not weaker profits; FCF margin is flat y/y [CF-T] (research/HKG-9999/2026-12-21.md).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "The game pipeline loses traction and revenue starts falling as the reverse DCF prices, eroding margins from their peak. China country risk (game regulation, capital controls) is not the key risk here: the macro overlay finds no confirmed new event and the 3.5% premium is already in fair value, but it remains the main tail risk.",
  "veto": null
 },
 "thesis": "A net-cash games franchise with operating margin at a 2-year high and a 41.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF, where the price implies a revenue decline its results do not show.",
 "rationale": "Same evidence as the 28 November ADD: margins, ROCE and cash conversion at or near highs on net cash, multiples below 5-year minimums. The scorecard keeps conviction 4, so the verdict stays ADD; Python sizes any step to the conviction-4 size within cash and the caps.",
 "price_at_decision": 166.0,
 "price_date": "2026-12-18",
 "research_note": "research/HKG-9999/2026-12-21.md",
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
   "target_price_12m": 243.61,
   "basis": "New content restores revenue growth and the market re-rates to the mechanical bull fair value of 243.61 HKD, with EV/EBITDA moving back toward its 5y min of 9.3x [RA]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 205.0,
   "basis": "Margins hold near 36.6% [IS-T] with flat revenue; price settles between the EV/Revenue base of 186.30 and the DCF base of 232.41, below the blended 217.04 because the stock trades under its 200-day average with no trend support [HI]."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 146.28,
   "basis": "The pipeline fades, revenue falls as the reverse DCF's -8.4% implies, and multiples stay below their 5y minimums: the mechanical bear fair value of 146.28 HKD [IS,RA]."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/HKG-9999/2026-12-21-evaluation-2.md",
  "conviction": 4
 }
}
```
