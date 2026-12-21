# Evaluation: Commerce Bancshares, Inc. (CBSH) — 2026-12-21
## Bear case
The fall has no identified company cause, which is not the same as no cause: short interest rose 15.8% on the month to 6.36% of float [Certain], and the 10-Q books purchased-loan credit allowances on FineMark [company-reported], so credit marks may surface at the Jan 21, 2027 results [Guessing]. ROE has slipped to 15.1% TTM from 16.0% in FY2025 and net margin is 2.5pp lower over five years [Certain]; integration and the 2.07% share growth dilute returns [Likely]. The stock is cheap only against its own history: P/E and P/B are both above the peer median [Certain], so a sector de-rating could take it toward peers. The FCF-margin direction change (11.2% to 67.3%) is bank cash-flow timing, not earnings power, so it offers no support [Likely]. Price is below both moving averages with no turn yet [Certain]; there is no trend strength to lean on.
## Bull case
A conservative, 0.60-beta Midwest franchise earning a mid-teens ROE (15.8%-17.8% over five years) now trades at 11.3x earnings and 1.6x book, below its five-year minimums of 13.0x and 1.9x [Certain]. Q3 EPS was up year on year and in line, with net interest income up 11.5% largely from FineMark [company-reported], and no filing change or earnings reaction explains the drop [Likely]. The board reauthorised a buyback of up to 7,500,000 shares while paying the dividend [Certain], so capital return can exploit the discount. The P/B + ROE method values it at 62.05 base [Certain]; even a partial return toward the historical multiple range is upside [Likely]. RSI of 20.2 marks an oversold, likely sector-driven sell-off [Guessing].
## Decision
```json
{
  "ticker": "CBSH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists no metric falling over 1 or 3 years; the slip in ROE to 15.1% TTM from 16.0% in FY2025 follows the FineMark acquisition (purchased-loan allowances, shares +2.07% YoY) [company-reported] https://www.sec.gov/Archives/edgar/data/22356/000002235626000213/cbsh-20260930.htm.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit or integration losses on the acquired FineMark book at the Jan 21, 2027 results, which would confirm the unexplained sell-off and push the multiple toward the cheaper peer median; the macro overlay is context only and shows no adverse country risk.",
    "veto": null
  },
  "thesis": "A mid-teens-ROE conservative regional bank trading below its own five-year P/E and P/B minimums after an unexplained, likely sector-wide sell-off.",
  "rationale": "Cheap against its own history but not peers, below both moving averages, and the fall's cause is unknown before January results; the scorecard does not reach the buy bar, so cash is the better outcome.",
  "price_at_decision": 45.15,
  "price_date": "2026-12-18",
  "research_note": "research/CBSH/2026-12-21.md",
  "triggers": [
    {"text": "ROE falls below 12% TTM (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net margin falls below 27% TTM", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 27}},
    {"text": "Shares change YoY above 4%: dilution beyond the acquisition", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 4}},
    {"text": "Efficiency ratio in the 10-Q MD&A above 62% for a full year [company-reported]"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 62.05, "basis": "Clean January results restore the franchise multiple: the P/B + ROE method base value of 62.05 on a mid-teens ROE [RA,BS] (a single method used because the blended fair value is flagged unreliable)."},
    "base": {"probability": 0.5, "target_price_12m": 51.94, "basis": "P/E recovers only to its five-year minimum of 13.0x [RA] on current TTM earnings, as the sell-off fades but the discount to its own history persists."},
    "bear": {"probability": 0.25, "target_price_12m": 39.56, "basis": "FineMark credit marks or sector stress de-rate P/E to the peer median of 9.9x [RA, peers] on current TTM earnings."}
  },
  "entry_price": 39.5,
  "entry_basis": "The level at which the scenario-weighted 12-month value sits at least 30% above the price, the scorecard's top valuation band ([scorecard] upside_bands), which lifts the same evidence to conviction 4; close to the bear case at the peer-median P/E of 9.9x [RA]. Not base fair value x 0.85, which is above the price and flagged unreliable."
}
```
