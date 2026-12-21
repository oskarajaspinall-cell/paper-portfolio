# Evaluation: Yifeng Pharmacy Chain (SHA:603939) — 2026-12-21
## Bear case
The re-rating since entry has used up part of the discount: the price is 20.2% above its 200-day average after +41.3% in six months [Certain]. If growth slows, that trend support fades and the stock can de-rate toward the bear fair value of 24.89 CNY [Likely]. On cash multiples it is not cheap against peers: P/FCF is 122% above the peer median and EV/Sales 79% above [Certain]. The **Direction change** line flags FCF margin 3.9pp below its 2-year high of 17.9%, and gross margin has slipped from 40.1% to 38.5% [Certain]. That fits drug-pricing and reimbursement pressure that store density cannot offset [Guessing]. FCF conversion near 197% probably includes working-capital and lease effects that won't repeat [Guessing]. Regulatory events are unverified in the macro overlay [Certain].

## Bull case
Returns keep compounding: ROIC is 24.9%, up 3.7pp in a year and at its 2-year high. Operating margin of 10.4% is at its 2-year high, on net cash of -1.89x EBITDA [Certain]. The FCF-margin gap to its high is not a structural break: FCF margin is up 2.9pp on a year earlier, and FY2022-23 were unusually high years [Certain]. Valuation still sits low in its own history: P/E 19.3x against a 28.7x median, and EV/EBITDA 6.8x below its 5-year minimum, with a 10.43% FCF yield [Certain]. The reverse DCF implies revenue shrinking 5.4% in year 1, which a business with rising profit is not showing [Likely]. Base fair value of 43.41 CNY sits well above the price, with DCF and EV/EBITDA agreeing [Certain]. Beta of 0.18 makes it a diversifier [Certain].

## Decision
```json
{
 "ticker": "SHA:603939",
 "decision": "HOLD",
 "position_type": "CORE",
 "conviction": 4,
 "thesis": "A net-cash Chinese pharmacy chain with ROIC and operating margin at 2-year highs trades low in its own P/E range and below its 5-year minimum EV/EBITDA, though peers are cheaper on cash multiples and regulation caps margins.",
 "rationale": "The thesis is intact and still has room: returns and margins are at 2-year highs, the FCF-margin gap is cyclical timing, and the price sits well below base fair value. The position is already slightly above its vol-scaled size and cash is at the floor, so HOLD rather than ADD.",
 "price_at_decision": 28.12,
 "price_date": "2026-12-18",
 "research_note": "research/SHA-603939/2026-12-21.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Only FCF margin is flagged (3-year change -3.8pp, 3.9pp below its 2-year high of 17.9%). It is up 2.9pp on a year earlier to 14.0% [CF-T,IS-T], conversion is 196.9% of net income and net cash is -1.89x EBITDA [BS,IS]: the high was an unusually strong working-capital period in FY2022-23, not a broken model.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Chinese drug-pricing, procurement or reimbursement policy compressing gross margin (already down from 40.1% to 38.5%), which would also end the re-rating that now supports the price. The macro overlay's country check is unverified rather than adverse; sector regulation, not currency or rates, is the risk.",
  "veto": null
 },
 "triggers": [
  {"text": "TTM ROIC falls below 15%, giving up most of the rise from 14.0% in FY2021 to 24.9%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
  {"text": "TTM operating margin falls below 8.5%, under the five-year low of 8.9%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 8.5}},
  {"text": "TTM gross margin falls below 36%, showing drug-pricing or reimbursement pressure.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 36}},
  {"text": "TTM FCF margin falls below 8%, under the FY2021 level of 8.6%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 43.41, "basis": "Rising ROIC carries the price to the base fair value of 43.41 CNY, where DCF (41.85) and EV/EBITDA (46.53) agree [fact sheet Fair value]."},
  "base": {"probability": 0.5, "target_price_12m": 35.0, "basis": "EV/EBITDA recovers to around its 5y minimum of 8.9x [RA] on TTM EBITDA, short of base fair value because peers trade at 5.8x EV/EBITDA [RA,P]."},
  "bear": {"probability": 0.25, "target_price_12m": 24.89, "basis": "Pricing pressure pushes gross margin lower and the uptrend reverses, taking the stock to the mechanical bear fair value of 24.89 CNY [fact sheet Fair value]."}
 },
 "entry_price": null,
 "entry_basis": "Not applicable: this is a conviction-4 HOLD, already at the buy bar.",
 "replaces": null,
 "replacement_reason": null
}
```
