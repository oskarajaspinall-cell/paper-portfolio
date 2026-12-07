# Evaluation: Cury Construtora e Incorporadora (BVMF:CURY3) — 2026-12-07
## Bear case
Cury is a Brazilian homebuilder priced by the Selic, which sits at 13.75% with only a slow cut path, while the real weakened over the last month and US real yields rose (macro overlay) [Certain]. The Q3 call flagged credit frictions and cancellations [Likely]. Cash conversion has slipped from 99.6% (FY2022) to 68.1% TTM and the FCF margin is down 2.4pp over three years [Certain], so record booked earnings are turning into less cash. Shares outstanding rose 4.68% [Certain]. ROIC of 84.9% is a cyclical peak in a cyclical industry, and the price trend is broken: 18.9% below the 200-day average and down 29.1% over 12 months [Certain]. The mechanical fair value is flagged unreliable, so the discount rests on multiples alone [Certain]. A Copom pause could push the stock back to its 19.50 low [Guessing].
## Bull case
Returns are exceptional and still rising on a rolling basis: ROIC 84.9%, ROCE 36.7% at its 2-year high, operating margin 24.4% [Certain]. The balance sheet is net cash (-0.15x) and Q3 marked a 30th consecutive quarter of positive cash flow [Likely]. P/E 6.7x and EV/EBITDA 4.9x sit below their 5-year minimums, with a 9.89% FCF yield [Certain]; the reverse DCF prices a shrinking business (-1.4% year-one growth) while Q2 revenue grew and the land bank hit a record [Likely]. The FCF-margin slip looks like working capital tied to growth, not lost economics [Likely]. Selic cuts have begun, which would lift mortgage affordability and the multiple [Likely]. Insiders own 20.66% [Certain].
## Decision
```json
{
  "ticker": "BVMF:CURY3",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only the 3-year FCF margin is falling (-2.4pp; flat over the last year, +0.7pp) while ROIC, ROCE and operating margin rise [RA-T, IS-T]; FCF conversion slipped as revenue and the land bank grew to records (Q2 2026 call, https://stockanalysis.com/quote/bvmf/CURY3/transcripts/637373-q2-2026/) and management expects cash conversion to hold (Q3 2026 call, https://stockanalysis.com/quote/bvmf/CURY3/transcripts/673209-q3-2026/): working capital for growth, not a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brazil rates and mortgage credit: a Selic pause or hike, or worse credit frictions and cancellations (flagged on the Q3 call), would slow sales and hold the multiple down. This country risk IS the key risk: the business is wholly domestic, so the weak real and the Selic path (macro overlay, BCB / FRED DEXBZUS) act directly through demand and the discount rate; the low multiple already prices much of it, hence medium, not high.",
    "veto": null
  },
  "thesis": "A net-cash Brazilian homebuilder with rising returns trades below its 5-year minimum P/E and EV/EBITDA, but the price trend is broken and the outcome hinges on the Selic path.",
  "rationale": "Quality is outstanding and the multiples are below their 5-year ranges, but the fair value is flagged unreliable, the price sits well below its 200-day average, cash conversion is slipping and the thesis depends on Brazilian rates. The scorecard lands below the buy bar; cash is an acceptable outcome.",
  "price_at_decision": 25.81,
  "price_date": "2026-12-04",
  "research_note": "research/BVMF-CURY3/2026-12-07.md",
  "triggers": [
    {"text": "TTM ROIC falls below 60%, giving up the rise from 52.7% in FY2021 to 84.9%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
    {"text": "TTM gross margin falls below 35%, under the five-year low of 37.1%, showing pricing or cost pressure.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 35}},
    {"text": "TTM FCF margin falls below 8%, showing the cash-conversion slide is structural, not growth working capital.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA rises above 1.0x from net cash, signalling debt-funded land buying.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 39.3, "basis": "Selic cuts continue and P/E returns to its 5y median 10.2x [RA] on TTM EPS [IS]; below the DCF range because that fair value is flagged unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 32.6, "basis": "Earnings hold with ROIC at a 2-year high [RA-T] and P/E recovers halfway from 6.7x toward its 5y median 10.2x [RA]; well below the DCF base 53.67, which is flagged unreliable."},
    "bear": {"probability": 0.3, "target_price_12m": 19.5, "basis": "Selic stalls and credit frictions bite (Q3 call; macro overlay tilt toward bear, small, raises this probability), retesting the 52-week low 19.50 [HI]."}
  },
  "entry_price": 21.9,
  "entry_basis": "P/E falls to about 5.6x, the peer median [RA, peers], with earnings intact; the default (base fair value 53.67 x 0.85) is above the price and the fair value is flagged unreliable, so it is not used.",
  "replaces": null,
  "replacement_reason": null
}
```
