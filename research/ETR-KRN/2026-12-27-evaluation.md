# Evaluation: Krones AG (KRN) — 2026-12-27
## Bear case
Growth is resetting: Q3 2026 cut FY2026 revenue guidance to 1%–2% and the 2028 revenue target to €6.0bn–€6.2bn, so the multiples sitting below their 5-year minimums may be a de-rating, not a mispricing [Likely]. Cash conversion is weak: FCF margin is 4.0% TTM, 2.8pp below its 2-year high of 6.8%, and FCF/NI is 74.7% [Certain]; for a capital-equipment maker that can mean customers delaying payments or orders [Guessing]. ROIC sits 2.6pp below its 2-year high of 19.6% [Certain]. Operating margin of 7.7% is thin, so tariffs or a soft order book hit earnings hard [Likely]. The price is below a falling 200-day average and down 20.3% over 12 months, with no trend support [Certain]. Peers trade higher partly because they grow faster [Likely]. The regional revenue mix is unverified [Certain].
## Bull case
Krones is a net-cash leader in beverage filling lines (net debt/EBITDA -0.60x) [Certain] trading at 11.1x P/E and 5.0x EV/EBITDA, below its own 5-year minimums of 13.7x and 5.9x and far below peers at 27.2x and 13.4x [Certain]. Returns are good and recovering: ROIC 17.0% TTM, up 1.4pp in the last year, and operating margin 7.7% is at its 2-year high [Certain]. Margin guidance was kept despite the revenue cut, so the reset is in volume, not pricing [Likely]. FCF yield is 6.74% [Certain]; the FCF dip looks like working-capital timing [Guessing]. The reverse DCF needs only 3.7% year-1 growth for today's price [Certain]. Insiders own 36.83% and a related party bought in October [Certain]. A base fair value of 131.16 implies a 22.6% discount [Likely].
## Decision
```json
{
 "ticker": "ETR:KRN",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "thesis": "A net-cash, high-ROIC beverage-equipment leader priced below its own 5-year multiple range after a growth-guidance reset that left margins intact.",
 "rationale": "Scorecard conviction 4: high ROIC, net cash and multiples below their own 5-year lows, with the ROIC dip judged a temporary volume reset rather than lost share. Python sizes it; cash is near the floor, so the buy waits in the funding queue rather than displacing a conviction-4 holding.",
 "price_at_decision": 107.0,
 "price_date": "2026-12-23",
 "research_note": "research/ETR-KRN/2026-12-27.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Python flags ROIC falling over 3 years. ROIC is up 1.4pp in the last 12 months after its FY2022 peak [RA-T], and operating margin is at its 2-year high with margin guidance kept at Q3 while only revenue guidance was cut (https://stockanalysis.com/quote/etr/KRN/transcripts/665739-q3-2026/): a guided volume reset, not lost share or a broken model.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "A deeper order slowdown in beverage-industry capex (the Q3 revenue-guidance and 2028-target cut) that turns the volume reset into falling margins and further weak cash conversion. Country risk is not the key risk: the overlay rates macro as context, the ECB's 25bp rise and a weaker euro are small next to order intake and tariffs, and Germany's premium is below the 1% threshold.",
  "veto": null
 },
 "triggers": [
  {
   "text": "ROIC (TTM, ratios page) falls below 12%",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 12
   }
  },
  {
   "text": "Operating margin (TTM) falls below 6.0%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 6.0
   }
  },
  {
   "text": "FCF margin (TTM) falls below 2.0%",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 2.0
   }
  },
  {
   "text": "Reported revenue growth turns negative on two consecutive quarterly reports"
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 150.0,
   "basis": "Orders recover and EV/EBITDA moves back toward its 5y median 8.1x [RA], in line with the EV/EBITDA base fair value of 154.20 [IS,BS,CF,RA,ST]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 125.0,
   "basis": "Low-single-digit growth per the Q3 guidance (https://stockanalysis.com/quote/etr/KRN/transcripts/665739-q3-2026/); P/E re-rates toward its 5y minimum 13.7x [RA], between the DCF base 119.64 and the blended base 131.16."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 92.0,
   "basis": "The growth reset deepens and FCF stays weak (FCF margin 4.0% TTM [CF-T]); P/E stays near 11.1x [RA] on lower earnings, below the 52-week low of 100.40 [HI]."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/ETR-KRN/2026-12-27-evaluation-2.md",
  "conviction": 4
 }
}
```
