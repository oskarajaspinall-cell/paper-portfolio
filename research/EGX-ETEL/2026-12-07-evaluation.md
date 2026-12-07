# Evaluation: Telecom Egypt Company (EGX:ETEL) — 2026-12-07
## Bear case
The shares are up 112.3% in 12 months and P/E 8.2x and P/B 2.7x sit above their 5y maxima [Certain]: the re-rating has largely happened, so an extended price risks a de-rating if growth slows [Likely]. The business is Egypt-only and reports in EGP [Likely]; a stronger dollar and higher US real yields raise devaluation risk, but the macro overlay could verify neither the EGP path nor the central bank rate [Certain], so the key exposure is unmeasured. Cash generation is unproven: FCF margin was negative in FY2023-24 and the 5-year FCF trend is still down; the recovery to 16.8% TTM rests on a single year [Certain], so the Direction change may reverse if the capex cycle repeats [Likely]. Altman Z 1.66 is in the grey zone [Certain]. Likely state control and 0.00% insider ownership create minority-holder risk [Guessing]. The mechanical fair value is unreliable (methods disagree 13.6x) [Certain].
## Bull case
Returns are high and rising on both the fiscal and rolling views: ROIC 20.7% TTM from 9.8% in FY2021, operating margin 29.6% from 20.7%, ROIC up 4.2pp in the last year [Certain]. The FCF Direction change is a recovery, not a decline: FCF margin rose from 4.6% to 16.8% in the last 12 months as the FY2023-24 investment cycle ended, and net debt/EBITDA fell from 2.35x to 0.92x [Certain]. Q3 2026 was described by management as ahead of full-year guidance [Likely]. EV/EBITDA 3.7x sits low in its own 5y range and well below the 6.9x peer median, with a 9.28% FCF yield [Certain]. The incumbent fixed network and cable landing assets are hard to replicate [Likely]. The price is above its rising 200-day average and the reverse DCF implies shrinking EGP revenue, a low bar for a nominal-currency business [Likely].
## Decision
```json
{
  "ticker": "EGX:ETEL",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Over the last 1 and 3 years ROIC, operating margin and FCF margin are all rising (FCF margin 4.6% -> 16.8% TTM [CF-T,IS-T]); the 5-year FCF fall reflects the FY2023-24 investment cycle, since reversed with net debt/EBITDA down from 2.35x to 0.92x [BS,IS].",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "EGP devaluation and Egypt country risk is the key risk: an EGP-only earner whose USD value can fall even as EGP earnings grow; the overlay could not verify the EGP path or the policy rate (macro overlay 2026-12-07), and after a 112.3% 12-month run an extended price risks a de-rating if growth slows.",
    "veto": null
  },
  "thesis": "A cash-recovering Egyptian telecom incumbent with rising returns trading at a low EV/EBITDA, but the price has already re-rated and the dominant risk, the Egyptian pound, is unverified.",
  "rationale": "Quality and direction are strong and EV/EBITDA is low, but the scorecard lands below the buy line: high, unmeasured currency risk, an FCF recovery resting on one year and an already re-rated price. Good but not compelling; cash is acceptable.",
  "price_at_decision": 129.50,
  "price_date": "2026-12-06",
  "research_note": "research/EGX-ETEL/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 24%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 24}},
    {"text": "FCF margin (TTM) falls below 5%, signalling a repeat of the FY2023-24 cash burn", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}},
    {"text": "Net debt/EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 165, "basis": "EV/EBITDA re-rates toward its 5y max 4.6x [RA] on rising TTM EBITDA as the Q3 2026 beat and FCF recovery persist [OV transcript]; well below the unreliable mechanical bull 410.33."},
    "base": {"probability": 0.5, "target_price_12m": 140, "basis": "EV/EBITDA holds near 3.7x [RA] while EGP earnings grow; below the unreliable mechanical base 286.40, which the fact sheet says to weigh lightly given methods disagree 13.6x."},
    "bear": {"probability": 0.25, "target_price_12m": 90, "basis": "An EGP devaluation shock (macro overlay 2026-12-07, unverified) plus a de-rating of P/E from above its 5y max 6.9x [RA] takes the price back toward the 6-month low 89.01 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the main obstacle: the high key risk is the unverified EGP/Egypt exposure; a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
