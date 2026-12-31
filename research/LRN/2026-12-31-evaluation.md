# Evaluation: Stride, Inc. (LRN) — 2026-12-31
## Bear case
Nothing new explains this fall. The price is back near where it was after the Q1 FY27 release; there have been no new results, guidance or filings since. Demand is slipping: Q1 enrollments averaged 241.4K against 247.7K a year earlier, and General Education enrollments fell 6.2% [company-reported] (https://www.sec.gov/Archives/edgar/data/1157408/000110465926117480/lrn-20260930x10q.htm) [Certain]. Management blamed platform friction and lower applications and lost the Lone Star program (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/). In a per-enrollment model that can become share loss [Likely]. The Direction change is real: TTM ROIC is 24.4% against 25.6% a year earlier and 30.8% at its 2-year high [RA-T] [Certain]. Short interest is 21.44% of float and still rising [ST] [Certain]. The price is 8.3% below its 200-day average, so this is a value case, not a working trend [Certain]. The convertible notes due September 2027 must be repaid in cash, which limits buybacks [Likely].

## Bull case
The price assumes a collapse. The reverse DCF implies revenue falling 18.2% in year 1, yet Q1 revenue rose 3% and FY guidance was kept (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/) [Likely]. EV/EBITDA of 5.6x and P/FCF of 6.4x are below their 5y minimums, and P/E of 10.8x sits at 1% of its range [RA] [Certain]. Operating margin (18.4%) and FCF margin (19.9%) are at their 2-year highs on the trailing view, and ROCE rose 4.1pp, so the ROIC dip is not a broad fall in profits [Certain]. The balance sheet is net cash (-0.50x), shares fell 7.15% YoY and the FCF yield is 15.56% [ST] [Certain]. The enrollment friction looks like execution management can fix, not a lost market [Guessing]. The Jan 26, 2027 results are the test.

## Decision
```json
{
  "ticker": "LRN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-return online K-12 operator priced for revenue collapse, if the Q1 FY27 enrollment slip proves to be fixable execution rather than lost demand.",
  "rationale": "The raw scorecard reaches 4 only because of a small price drift since the 12 December AVOID 3. There are no new results, guidance or filings, and re-scoring the earlier evaluation still gives 3. Same evidence, same verdict, so the no_new_evidence veto holds conviction at 3. The Jan 26, 2027 results are the real test.",
  "price_at_decision": 78.20,
  "price_date": "2026-12-30",
  "research_note": "research/LRN/2026-12-31.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (25.6% to 24.4% TTM) [RA-T]. Operating margin (18.4%) and FCF margin (19.9%) are at 2-year highs and ROCE rose 4.1pp [IS-T, CF-T, RA-T]. Q1 revenue rose and FY27 guidance was kept despite the enrollment slip, which management ties to platform friction it is fixing (https://stockanalysis.com/stocks/lrn/transcripts/724034-q1-2027/). The balance sheet is net cash [RA].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Enrollment keeps falling because families choose other providers, turning an execution slip into structural share loss in a per-enrollment model. This is plausible: General Education enrollments fell 6.2% [company-reported] and short interest is 21.44% of float and rising [ST]. Macro is context only: US-only, USD reporting, no adverse country risk in the overlay.",
    "veto": {"code": "no_new_evidence", "reason": "AVOID 3 on 2026-12-12 on the same Q1 FY27 evidence. Since then there are no new results, guidance or filings, and the price has moved less than the 10% that counts as new evidence. Re-scoring the 12 December evaluation still gives 3, so no rule changed."}
  },
  "triggers": [
    {"text": "TTM ROIC (ratios page, trailing view) falls below 20%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 15%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 14%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Total enrollments stay more than 5% below the prior year for two consecutive quarters (company quarterly release / 10-Q, from the Jan 26, 2027 report)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 120, "basis": "Enrollment returns to growth and EV/EBITDA re-rates toward the EV/EBITDA bull value of 120.84 in the fair-value table [RA, ST]; the unreliable DCF (221.36) is ignored."},
    "base": {"probability": 0.45, "target_price_12m": 92, "basis": "Margins hold at 18.4% operating [IS-T] while enrollment stabilises, and P/E recovers part of the way from 10.8x toward its 5y median of 14.7x [RA]; set well below the base fair value of 171.06, which is flagged unreliable."},
    "bear": {"probability": 0.30, "target_price_12m": 63, "basis": "Enrollment declines persist and ROIC keeps sliding from 24.4% [RA-T]. The price revisits its 52-week low of 63.42 [HI], between the EV/EBITDA bear (53.72) and base (70.47) values."}
  },
  "entry_price": 72.40,
  "entry_basis": "The default (base 171.06 x 0.85) is above the price because the fair value is unreliable. Instead, the level sits more than 10% below the 12 December decision price of 80.45, just under the 6-month low of 73.01 [HI]. That is where the price move counts as new evidence and the conviction 4 the scorecard already gives would no longer be vetoed. The January results may get there first.",
  "replaces": null,
  "replacement_reason": null
}
```
