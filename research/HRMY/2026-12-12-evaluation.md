# Evaluation: Harmony Biosciences Holdings, Inc. (HRMY) — 2026-12-12
## Bear case
HRMY is one molecule: WAKIX is effectively all revenue, licensed from Bioprojet and sold through three specialty pharmacies, CVS Caremark at 39% [company-reported] (https://www.sec.gov/Archives/edgar/data/1802665/000110465926122390/hrmy-20260930x10q.htm) [Certain]. Every return metric fell over the last 12 months: ROIC 51.7% to 42.7%, operating margin 27.3% to 22.2%, FCF margin 35.9% to 32.6% [RA-T, IS-T, CF-T] [Certain]; gross margin has slipped every year since FY2021 to 74.0% [IS], cause undisclosed, so a royalty or pricing drag can't be ruled out [Guessing]. Litigation and a competitor launch are flagged watch points on the Q3 call (https://stockanalysis.com/stocks/hrmy/transcripts/723633-q3-2026/) [Likely]; generic timing is unverified [Certain]. Short interest is 14.37% of float, up 30.8% in a month [ST] [Certain]. Low multiples may be the correct price for a decaying franchise; the EV/Revenue fair value ignores the patent cliff [Likely]. Price is below its 200-day average, 3-month momentum -17.1% [HI] [Certain].

## Bull case
The stock trades below its own 5-year minimum on P/E (11.4x), EV/EBITDA (5.7x) and EV/Sales (1.4x), with a 15.98% FCF yield and net cash (net debt/EBITDA -2.52x) [RA, ST, BS] [Certain]. WAKIX is still growing: FY guidance of $1.00B-$1.04B reaffirmed with 400 net patient adds in Q3 (https://stockanalysis.com/stocks/hrmy/transcripts/723633-q3-2026/) [Likely]. The margin decline looks like pipeline and in-licensing spend rather than a pricing collapse [Guessing], and that cash is buying optionality: EPX-100 Dravet 18-month extension data looked durable, with Phase 3 data in 2027, and BP-205 top-line data in Q1 2027 [OV news] [Likely]. ROIC of 42.7% remains elite [RA] [Certain]. Dilution is minimal (shares +0.57% YoY) [ST] [Certain]. Any pipeline success or a later-than-feared generic date would re-rate a stock priced for decay [Guessing].

## Decision
```json
{
  "ticker": "HRMY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Revenue still growing (FY WAKIX guidance $1.00B-$1.04B reaffirmed, 400 net patient adds in Q3, https://stockanalysis.com/stocks/hrmy/transcripts/723633-q3-2026/) while cash goes into in-licensing and pipeline (EPX-100, BP-205; 10-Q MD&A, https://www.sec.gov/Archives/edgar/data/1802665/000110465926122390/hrmy-20260930x10q.htm); net cash intact. The gross-margin slide is unexplained, so this is a judgement, not proven.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "WAKIX loss of exclusivity (generic entry via patent litigation) or share loss to a competitor launch on a single-product business; litigation flagged on the Q3 call and generic timing unverified, short interest rising. No country risk applies (macro overlay: USD reporter, no foreign country near 10%).",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC single-drug franchise priced below its own 5-year multiple lows, whose value hinges on how long WAKIX exclusivity lasts and whether the pipeline replaces it.",
  "rationale": "Cheap on every own-history multiple with a 15.98% FCF yield, but returns are falling across ROIC, operating and FCF margin, all revenue rests on one molecule with unverified generic timing, and the fair value ignores the patent cliff. Good but not compelling: AVOID; the scorecard does not reach 4.",
  "price_at_decision": 34.41,
  "price_date": "2026-12-11",
  "research_note": "research/HRMY/2026-12-12.md",
  "triggers": [
    {"text": "TTM operating margin falls below 18% (statistics page)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 18}},
    {"text": "TTM ROIC falls below 30% (statistics page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "TTM FCF margin falls below 25% (statistics page)", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "A 10-Q/10-K discloses a WAKIX generic entry date earlier than currently disclosed, or an adverse patent ruling."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 52.0, "basis": "EPX-100/BP-205 data support the pipeline (OV news 2026-12-07, 2026-12-03) and P/E recovers toward its 5y median 14.7x [RA] on rising WAKIX earnings; held below the mechanical bull because that EV/Revenue case ignores the patent cliff."},
    "base": {"probability": 0.5, "target_price_12m": 40.0, "basis": "WAKIX hits guidance (Q3 call transcript) and EV/EBITDA edges back toward its 5y min 7.1x [RA]; below the mechanical base 60.09 because EV/Revenue alone ignores loss-of-exclusivity risk (fact sheet: rNPV data unavailable)."},
    "bear": {"probability": 0.25, "target_price_12m": 26.0, "basis": "An adverse patent ruling or competitor share loss compresses multiples further, retesting the 52-week low 25.90 [HI]; below the mechanical bear 42.39, which assumes no exclusivity loss."}
  },
  "entry_price": 29.0,
  "entry_basis": "Default anchor (valuation file: base 60.09 x 0.85) is above the price and unreliable because EV/Revenue ignores the patent cliff; instead a level near the 52-week low 25.90 [HI] range where the bear case is largely priced. Price is only part of the obstacle: generic-timing clarity matters more.",
  "replaces": null,
  "replacement_reason": null
}
```
