# Evaluation: Slide Insurance Holdings (SLDE) — 2026-12-07
## Bear case
The returns are a product of a benign catastrophe window, not a proven franchise. ROIC of 49.9% and ROE of 51.4% [RA] come from a Florida-concentrated book that no hurricane has tested since the IPO [Likely]. Q3 combined ratio already rose to 59.3% from 48.5% on convective storms and weaker prior-year development, with no named storm [company-reported] (https://www.sec.gov/Archives/edgar/data/1886428/000119312526437802/slde-20260930.htm) [Certain]; ROIC sits 7.0pp below its 2-year high [RA-T] [Certain]. One landfall would hit capital just as the company pays a special dividend and scales headcount and new states [Likely]. Growth leans on Citizens takeouts and regulator goodwill [Likely]. The fair value rests on a single P/B + ROE method with no own-history range [Certain]. After a +50.1% year the price sits 15.2% above its 200-day [ST]; any slowing would de-rate it, and short interest of 11.75% is rising [Certain].
## Bull case
At 5.6x P/E and 2.9x EV/EBITDA versus peer medians of 13.1x and 8.2x [RA], the market prices these earnings as transient [Certain]. Yet Q3 net income guidance for FY2026 was raised (https://stockanalysis.com/stocks/slde/transcripts/718298-q3-2026/) [Likely], the expense ratio is falling with scale [company-reported] [Likely], and ROIC has been flat, not falling, over the last year (49.9% vs 49.3%) [RA-T] [Certain]. Leverage is negligible at 0.05x net debt/EBITDA [BS,IS] [Certain]. Expansion into Texas, Rhode Island, South Carolina and California diversifies the cat exposure [Likely]. The mechanical fair value of 32.96 sits well above the 24.52 close [Certain], insiders own 35.29% [ST] [Certain], and the 2026 hurricane season passed without a named-storm loss [Likely]. Even a partial normalisation of returns leaves a high-return insurer at a deep discount [Guessing].
## Decision
```json
{
  "ticker": "SLDE",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC is flat over the last year (49.9% vs 49.3%, RA-T); it sits 7.0pp below its 2-year high as Q3 losses normalised from a very low-loss period on convective storms and prior-year development, not lost share (10-Q).",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "A Florida landfall hurricane on an untested, concentrated book would cut earnings and capital while the company is returning cash and expanding; within a 12-month window that spans a hurricane season this is a material probability, and the price after a +50.1% year would de-rate on it.",
    "veto": null
  },
  "thesis": "A very high-return, cheaply valued Florida homeowners insurer whose earnings have never been tested by a major hurricane.",
  "rationale": "Valuation is deeply discounted, but the returns rest on a benign catastrophe period, the moat is thin in a cyclical reinsurance-dependent line, and fair value rests on one method. The scorecard does not reach the buy bar; good but not compelling.",
  "price_at_decision": 24.52,
  "price_date": "2026-12-04",
  "research_note": "research/SLDE/2026-12-07.md",
  "triggers": [
    {"text": "ROIC TTM falls below 30% (statistics page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "ROE TTM falls below 30% (statistics page).", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 30}},
    {"text": "Quarterly combined ratio (10-Q MD&A) exceeds 85% in a quarter without a named-storm loss."},
    {"text": "Gross premiums written (10-Q) fall year on year for two consecutive quarters."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 32.96, "basis": "Earnings hold through the 2027 season and the price reaches the P/B + sustainable ROE fair value of 32.96 [IS,BS,RA,ST]."},
    "base": {"probability": 0.5, "target_price_12m": 29.14, "basis": "Raised FY2026 guidance (Q3 transcript) and flat ROIC [RA-T] lift the price back to its 52-week high of 29.14 [HI], short of fair value because the P/E discount to peers [RA] persists on cat risk."},
    "bear": {"probability": 0.25, "target_price_12m": 15.72, "basis": "A Florida landfall hurricane tests the untested book (note section 6) and the price falls back to its 52-week low of 15.72 [HI]."}
  },
  "entry_price": 21.29,
  "entry_basis": "Valuation file base 32.96 x 0.85 sits above the price, so price alone is not the main obstacle; level set at the 200-day average of 21.29 [ST,HI] as a placeholder; the watch uses the scorecard re-score.",
  "replaces": null,
  "replacement_reason": null
}
```
