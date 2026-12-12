# Evaluation: Stride, Inc. (LRN) — 2026-12-12
## Bear case
Demand is slipping: Q1 FY27 enrollments averaged 241.4K against 247.7K a year earlier, and General Education enrollments fell 6.2% [company-reported] (https://www.sec.gov/Archives/edgar/data/1157408/000110465926117480/lrn-20260930x10q.htm) [Certain]. Management blamed platform friction and lower applications (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/), which reads as self-inflicted share loss in a per-enrollment model [Likely]. The Direction change is real: TTM ROIC is 24.4% against 25.6% a year earlier and 30.8% at its 2-year high, while instructional costs rose to 62.3% of revenue [company-reported] [Certain]. Part of the SG&A gain came from forfeited stock awards and may not recur [Likely]. Short interest is 22.03% of float and rising, so informed money expects worse [Likely]. The price is below its 200-day average with a 6-month change of -19.1%, so this is a value case, not a working trend [Certain]. Public school funding is a policy decision that can change [Guessing].

## Bull case
The price assumes collapse: the reverse DCF implies -17.9% year-1 revenue growth while Q1 revenue rose and FY guidance was kept (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/) [Likely]. EV/EBITDA of 5.8x and P/FCF of 6.6x sit below their 5y minimums, P/E at 11.1x is at 4% of its range [Certain]. Operating margin (18.4%) and FCF margin (19.9%) are at their 2-year highs on the trailing view, and ROCE is rising, so the ROIC dip is not a broad profit decline [Certain]. The balance sheet is net cash (-0.50x) [Certain]; shares fell 7.15% YoY with a $500 million buyback authorisation extended [company-reported], so a 15.13% FCF yield is being returned [Likely]. Enrollment friction is an execution issue management is targeting, not a lost market [Guessing]. Beta of 0.16 diversifies the portfolio [Certain].

## Decision
```json
{
  "ticker": "LRN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-return online K-12 operator priced for revenue collapse, if the Q1 FY27 enrollment slip proves to be fixable execution rather than lost demand.",
  "rationale": "Scorecard gives 3: top quality and net cash, but the mechanical fair value is unreliable, the price is below its 200-day average, and falling enrollment with rising short interest is a medium risk. Good but not compelling; the January results will show whether enrollment friction is fixed.",
  "price_at_decision": 80.45,
  "price_date": "2026-12-11",
  "research_note": "research/LRN/2026-12-12.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (25.6% to 24.4% TTM); operating margin (18.4%) and FCF margin (19.9%) are at 2-year highs and ROCE rose [RA-T, IS-T, CF-T]; revenue grew and FY27 guidance was maintained despite the enrollment slip, which management ties to platform friction it is fixing (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/); balance sheet net cash [RA].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Enrollment keeps falling because families choose other providers, turning a one-year execution slip into structural share loss in a per-enrollment model; plausible given General Education enrollments fell 6.2% [company-reported] and short interest is 22.03% and rising [ST]. Macro is context only (US-only, USD, no adverse country risk).",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC (ratios page, trailing view) falls below 20%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 15%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 14%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Enrollments decline year on year for two more consecutive quarters with both General Education and Career Learning negative (company quarterly release)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 120, "basis": "Enrollment returns to growth and EV/EBITDA re-rates toward the EV/EBITDA bull value of 120.84 in the fair-value table [RA, ST]; the unreliable DCF base of 225.84 is ignored."},
    "base": {"probability": 0.45, "target_price_12m": 95, "basis": "Margins hold at 18.4% operating [IS-T] while enrollment stabilises, and P/E recovers part of the way from 11.1x toward its 5y median of 14.7x [RA]; below the flagged-unreliable base fair value of 174.05."},
    "bear": {"probability": 0.30, "target_price_12m": 62, "basis": "Enrollment declines persist, ROIC keeps sliding from 24.4% [RA-T] and the price revisits its 52-week low of 62.06 [HI], between the EV/EBITDA bear (53.72) and base (70.47) values."}
  },
  "entry_price": 74.00,
  "entry_basis": "The default (base 174.05 x 0.85) is above the price because the fair value is flagged unreliable. Instead: the recent swing low of 74.00 [HI], where the scorecard's value-blend upside clears its next band, giving the extra valuation point that conviction 4 needs on the same evidence.",
  "replaces": null,
  "replacement_reason": null
}
```
