# Evaluation: Krones AG (KRN) — 2026-12-27
## Bear case
The growth story is resetting. Q3 cut FY2026 revenue guidance to 1%–2% and lowered the 2028 target to €6.0bn–€6.2bn, against the €7 billion talked up in June [Certain]. Nine-month revenue grew only 0.8% FX-adjusted [Certain]. Capital-equipment orders lead revenue, so a soft beverage capex cycle plus tariffs can push growth negative in 2027 [Likely]. Cash is the weak leg: FCF margin is 4.0% TTM, 2.8pp below its 2-year high of 6.8%, and FCF/NI is 74.7% [Certain]; ROIC sits 2.6pp below its 2-year high of 19.6% and is 5.3pp lower over three years [Certain]. A cheap multiple on a no-growth machinery maker can stay cheap: peers grow faster, so the discount to them overstates mispricing [Likely]. The stock is below its 200-day average and down 20.3% in a year, so no trend support [Certain]. Netstal keeps diluting margin [Likely].

## Bull case
Krones is a net-cash leader (net debt/EBITDA -0.60x) trading at 11.1x P/E and 5.0x EV/EBITDA, both below their own 5-year minimums of 13.7x and 5.9x, and far below peers (27.2x, 13.4x) [Certain]. The business is not breaking: operating margin is 7.7% TTM, a 2-year high and up 1.1pp on the year; gross margin 52.9%; ROIC 17.0% is up 1.4pp over the last year [Certain]. Margin guidance was held through the revenue cut [Certain]. The ROIC dip is from the FY2022 spike of 26.2%, not a current slide [Likely]; the FCF dip reflects capital-equipment working-capital swings [Guessing]. The reverse DCF implies only 3.7% year-1 growth, roughly what a flat-to-modest year delivers [Likely]. FCF yield is 6.74% and insiders own 36.83%, with a closely associated buy in October [Certain]. The base fair value is 131.16 [Certain].

## Decision
```json
{
  "ticker": "ETR:KRN",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A net-cash beverage-equipment leader with rising rolling margins and mid-to-high-teens ROIC trades below its own 5-year minimum P/E and EV/EBITDA, pricing only modest growth after a revenue-guidance reset that left margin guidance intact.",
  "rationale": "Quality, net cash and a discount to its own history and peers outweigh a revenue-guidance reset that did not touch margins. Python sizes it. Cash is at the floor and no holding is below the buy bar, so it waits in the funding queue rather than naming a replacement.",
  "price_at_decision": 107.00,
  "price_date": "2026-12-23",
  "research_note": "research/ETR-KRN/2026-12-27.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC is falling over 3 years from the FY2022 peak of 26.2% but rose 1.4pp in the last year [RA-T]; operating margin is at its 2-year high of 7.7% [IS-T] and Q3 maintained margin guidance (https://stockanalysis.com/quote/etr/KRN/transcripts/665739-q3-2026/); the FCF margin dip with net cash intact fits capital-equipment working capital, not a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A beverage-capex and tariff-driven order slowdown turns revenue negative in 2027 and pulls operating margin and FCF down with it, keeping the multiple at its depressed level. Country risk is not the key risk: Germany carries a 0.5% premium and the overlay finds the euro's fall a mild tailwind and the ECB move small next to order intake.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12%, under the FY2021 level of 13.0%, showing returns are eroding beyond the post-2022 normalisation.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 6.0%, under the FY2023 level of 6.3%, showing the held margin guidance has failed.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 6.0}},
    {"text": "TTM FCF margin falls below 2.0%, showing cash conversion is breaking down beyond working-capital timing.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 2.0}},
    {"text": "Reported revenue growth turns negative on two consecutive quarterly reports (income-statement page), or the company cuts margin guidance."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 150.00, "basis": "Orders recover and the stock re-rates toward the EV/EBITDA method's base value of 154.20 [IS,RA], still below its 5y median EV/EBITDA of 8.1x [RA]."},
    "base": {"probability": 0.50, "target_price_12m": 125.00, "basis": "Flat-to-modest growth as guided at Q3 with margins held; P/E moves back toward its 5y minimum of 13.7x [RA] on TTM earnings, a little below the blended base fair value of 131.16 because the DCF leg (119.64) carries the growth reset."},
    "bear": {"probability": 0.25, "target_price_12m": 90.00, "basis": "Revenue turns negative in 2027 and margin slips from 7.7% [IS-T]; the multiple stays below its 5y minimum on lower earnings, above the mechanical bear of 50.54 because net cash (-0.60x net debt/EBITDA [BS,IS]) limits the downside."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
