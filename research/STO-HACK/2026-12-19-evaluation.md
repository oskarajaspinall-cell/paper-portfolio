# Evaluation: Hacksaw AB (STO:HACK) — 2026-12-19
## Bear case
The fall is not a random dip. Q3 growth slowed to 12% from 31% in Q2 on weaker game mix and softer markets, and management gave no Q4 comment [Certain] (Q3 transcript, fact sheet [OV]). A slots studio lives on its creative hit rate; switching costs are low and operators can reallocate shelf space, so one weak release cycle can become a trend [Likely]. ROCE is down 28.6pp in 12 months and ROIC sits 148.7pp below its 2-year high; FCF margin slipped 1.0pp [Certain] [RA-T, CF-T]. Shares outstanding rose 11.65% YoY, so per-share growth lags [Certain] [ST]. Price is 23.6% below its 200-day average with a 50-day 19.9% below the 200-day: no trend support [Certain] [ST, HI]. The mechanical fair value is flagged unreliable, so the discount rests on peer multiples and the reverse DCF [Certain]. Licensing changes market by market (Brazil reset) remain a recurring risk [Likely].

## Bull case
At 54.65 SEK the stock trades on 7.8x P/E, 6.4x EV/EBITDA and a 13.50% FCF yield against a peer median P/E of 30.5x [Certain] [RA, ST]. The reverse DCF implies -13.1% revenue growth in year 1: the price assumes a shrinking business while Q3 revenue still grew 12% with adjusted EBIT up 15% and rounds up 19% [Certain] [OV transcript]. Economics are exceptional and intact: operating margin 82.2% TTM (flat over 12 months), FCF margin 81.8%, ROIC 615.3%, net cash [Certain] [IS, CF, RA]. The ROIC/ROCE declines reflect a tiny, cash-swollen capital base, not eroding margins [Likely]. Long-term targets were reaffirmed and a buyback was approved [Likely] (Q3 transcript). No market exceeds ~10% of revenue, so a single regulator cannot break it [Likely].

## Decision
```json
{
 "ticker": "STO:HACK",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "thesis": "A net-cash, 80%+ margin slots studio priced for shrinkage after a growth slowdown, whose re-rating depends on proving the Q3 game-mix dip was temporary.",
 "rationale": "The further fall since our AVOID removed the price obstacle without breaking the business: margins and cash conversion are intact and Q3 still grew, while the price implies shrinkage. Narrow moat and an unconfirmed Q4 keep it at conviction 4, standard vol-scaled core size; Feb 17, 2027 results test it. [Second opinion: conviction 3; a  BUY needs both evaluations at 4+.]",
 "new_evidence": {
  "type": "price_move",
  "text": "Close 54.65 SEK on 2026-12-18 vs 61.70 at the 2026-12-07 AVOID (conviction 3, entry price 55.40); the business evidence is unchanged, the price crossed the entry level that evaluation set."
 },
 "price_at_decision": 54.65,
 "price_date": "2026-12-18",
 "research_note": "research/STO-HACK/2026-12-19.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROCE and the 1y FCF margin are falling while operating margin is flat at 82.2% TTM [IS-T]; the ROCE fall comes from a growing net-cash capital base, and Q3 revenue still grew 12% with the slowdown attributed to game mix (https://stockanalysis.com/quote/sto/HACK/transcripts/541499-q3-2026/).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Growth stalls rather than dips: a weak release slate and operator shelf reallocation turn the Q3 mix effect into flat or falling revenue, validating the reverse DCF's -13.1% growth. Macro is context only; no adverse country risk.",
  "veto": null
 },
 "triggers": [
  {
   "text": "Operating margin (TTM) falls below 75%.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 75
   }
  },
  {
   "text": "FCF margin (TTM) falls below 65%.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 65
   }
  },
  {
   "text": "Quarterly revenue growth YoY below 5% in two consecutive quarters (income statement page)."
  },
  {
   "text": "Net debt/EBITDA turns positive above 0.5x.",
   "check": {
    "source": "statistics",
    "field": "debtEbitda",
    "op": ">",
    "value": 0.5
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 105,
   "basis": "Growth re-accelerates after the Q3 mix dip and P/FCF re-rates toward the peer median 14.7x [RA, peers] on TTM FCF [CF]; below the unreliable DCF bull."
  },
  "base": {
   "probability": 0.45,
   "target_price_12m": 72,
   "basis": "Growth settles near Q3's 12% [OV transcript] and P/FCF recovers part of the gap from 7.4x toward peers [RA]; set from multiples because the DCF is flagged unreliable."
  },
  "bear": {
   "probability": 0.3,
   "target_price_12m": 44,
   "basis": "Revenue stalls as the reverse DCF's -13.1% year-1 growth implies [fact sheet fair value] and the stock stays at today's 7.4x P/FCF on lower FCF [RA, CF]."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/STO-HACK/2026-12-19-evaluation-2.md",
  "conviction": 3
 },
 "entry_price": 50.0,
 "entry_basis": "Second opinion at conviction 3: Fair value is flagged unreliable, so base x 0.85 is unusable; 50.0 is where the scenario-weighted 12-month value (65.0) sits 30% above the price, the scorecard's top valuation band (upside_bands, CLAUDE.md), which takes this same evidence to conviction 4."
}
```
