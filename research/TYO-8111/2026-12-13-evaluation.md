# Evaluation: Goldwin Inc. (TYO:8111) — 2026-12-13
## Bear case
Returns are rolling over and the cause is unconfirmed [Certain]: TTM ROIC fell from 26.3% to 23.2% in a year, 6.2pp below its 2-year high; ROCE fell from 19.7% to 17.1%; FCF margin sits 2.3pp below its 17.0% high. The note never read the Q2 filing, so a demand slowdown at The North Face in Japan cannot be ruled out [Guessing]. The price is down 27.2% over 12 months, below both its 50-day and 200-day averages, with the 50-day under the 200-day: the market is pricing a durable decline (reverse DCF -3.1% year-1 growth) [Certain]. The moat leans on licensed brands whose terms are undisclosed; a licensor repricing would cut returns structurally [Guessing]. Peers trade at growth multiples, so the peer discount overstates value [Likely]. Yen weakness may lift import costs (macro overlay, context only) [Guessing].
## Bull case
This is a high-return, net-cash business at a trough multiple [Certain]: ROIC 23.2%, gross margin 53.6% (flat at 52-53% for five years), operating margin 17.1%, net debt/EBITDA -2.00x, Piotroski F 7, Altman Z 8.50. Operating margin is roughly flat over the last year (-0.4pp), so the ROIC fall reads as a larger capital base rather than lost pricing power [Likely]. P/E 12.6x is at the bottom of its 5-year range; EV/EBITDA 6.9x, EV/Sales 1.7x, P/FCF 14.2x and P/B 2.2x are all below their 5-year minimums, with a 7.03% FCF yield [Certain]. The base fair value of 2,916.76 sits well above the 2,107.00 close, and even the bear fair value is above it [Certain]. If returns merely stabilise, a partial re-rating toward the 5-year median multiples is plausible [Likely].
## Decision
```json
{
 "ticker": "TYO:8111",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC, ROCE and FCF margin fell over the last year, but gross margin (53.6%) and operating margin (17.1%, -0.4pp) held and net cash grew (net debt/EBITDA -2.00x) [IS-T, RA]; this points to return dilution from a larger capital base, not lost pricing, though the Q2 filing cause is unconfirmed (research/TYO-8111/2026-12-13.md).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Brand demand or licence terms for The North Face in Japan weaken, turning the margin-stable ROIC dip into a structural decline; licence terms are undisclosed and the cause of the de-rating unconfirmed (note sections 2 and 6). Macro weight is context only.",
  "veto": null
 },
 "thesis": "A net-cash Japanese apparel brand owner with ROIC of 23.2% trades below its 5-year minimum multiples, priced for decline while its margins hold.",
 "rationale": "Scorecard conviction 4: top-quality returns, net cash and multiples below their own 5-year minimums outweigh a medium risk that the ROIC slide is licensed-brand demand weakening. Standard conviction-4 size set by Python; cash is near the floor, so it replaces conviction-3 CI. [Second opinion: conviction 3; a  BUY needs both evaluations at 4+.]",
 "price_at_decision": 2107.0,
 "price_date": "2026-12-11",
 "research_note": "research/TYO-8111/2026-12-13.md",
 "triggers": [
  {
   "text": "TTM ROIC falls below 18% (statistics page).",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 18
   }
  },
  {
   "text": "TTM operating margin falls below 15% (statistics page).",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 15
   }
  },
  {
   "text": "TTM gross margin falls below 50%, signalling lost brand pricing power (statistics page).",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 50
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 3350,
   "basis": "Returns stabilise and EV/EBITDA recovers toward the EV/EBITDA bull fair value of 3,367.02 [RA, IS], still below its 5y median of 14.7x."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 2600,
   "basis": "Margins hold near 17.1% operating [IS-T] and the stock re-rates partway toward the DCF base fair value of 2,792.74, discounted because the decline cause is unconfirmed (note section 6)."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 1850,
   "basis": "ROIC keeps falling from 23.2% [RA-T] on weaker licensed-brand demand and P/E stays at its 5y low of 12.6x [RA] on lower earnings, below the bear fair value of 2,183.57."
  }
 },
 "replaces": "CI",
 "replacement_reason": "CI is held at conviction 3, below the buy bar; Goldwin scores conviction 4 with higher returns, net cash and a deeper discount to its own history, and cash is near the floor.",
 "second_opinion": {
  "file": "research/TYO-8111/2026-12-13-evaluation-2.md",
  "conviction": 3
 },
 "entry_price": 2028.0,
 "entry_basis": "Second opinion at conviction 3: The 52-week low of 2,028.00 [HI]: the default (base fair value 2,916.76 x 0.85) sits above the price, and at this level the value-blend upside clears the scorecard's top valuation band, the one point short of conviction 4 on the same evidence."
}
```
