# Evaluation: Stock Yards Bancorp, Inc. (SYBT) — 2026-12-20
## Bear case
The discount is to SYBT's own past, not to its peers. P/E is 12.5x and P/B 1.6x, against peer medians of 10.7x and 1.3x [Certain]. If the old premium was a rate-cycle artefact, there is no re-rating left [Likely]. The best-fit method, P/B plus ROE, puts base value at 66.14, about the current price; only the FCFE DCF shows upside, and the fair value is flagged unreliable [Certain]. The price fell 18.2% in three months after a Q3 beat, with RSI at 20.9, and no headline explains it [Certain]. An unexplained fall in a bank can mean credit worries the filings don't yet show [Guessing]. The all-stock Field & Main deal raised the share count by 2.26% and the allowance for credit losses, and the efficiency ratio slipped [company-reported] [Certain]. The 5-year FCF-margin dip against its 12-month rise is working-capital noise [Likely]. Piotroski F is 4 [Certain].
## Bull case
ROE has held between 12.7% and 13.9% for five years, at 13.6% TTM, and net margin rose to 35.8% [Certain]. Q3 was a record quarter: net interest margin expanded and fee income hit a record [Likely]. Every multiple is below its own 5-year minimum, and the FCF yield is 9.62% [Certain]. The reverse DCF implies -2.4% year-1 revenue growth for a bank that is growing [Certain]. Beta is 0.76, and the dividend was raised to $0.33 [Certain]. A Kentucky deposit franchise with a wealth and trust fee mix gives a narrow but real moat [Likely]. If the sell-off is sector-wide rather than about SYBT, P/B could move back towards its 1.8x 5-year floor [Guessing].
## Decision
```json
{
  "ticker": "SYBT",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "ROE is flat over five years (13.4% to 13.6% TTM) and FCF margin is rising over 1 and 3 years (32.3% to 44.3%); the 5-year FCF-margin dip is bank working-capital noise [CF,IS].", "moat": "narrow", "key_risk": "medium", "key_risk_text": "Credit quality and dilution from the stock-funded Field & Main acquisition: a higher allowance and efficiency ratio [company-reported] (sec.gov 10-Q), plus an unexplained 18.2% three-month fall that could foreshadow credit costs. Macro overlay is context only; no adverse country risk.", "veto": null},
  "thesis": "A steady 13-14% ROE Kentucky bank trading below its own 5-year multiples, but still at a premium to peers, with the best-fit fair value near the price.",
  "rationale": "Quality is steady and the stock is cheap against its own history, but not against peers. The best-fit P/B plus ROE method shows little upside, the blended fair value is unreliable, and the trend is broken. Good but not compelling, so no position.",
  "price_at_decision": 64.91,
  "price_date": "2026-12-18",
  "research_note": "research/SYBT/2026-12-20.md",
  "triggers": [
    {"text": "ROE falls below 11% TTM (statistics page).", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 11}},
    {"text": "Net (profit) margin falls below 30% TTM (statistics page).", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 30}},
    {"text": "Shares change YoY rises above 5%, meaning further stock-funded deals dilute per-share returns (statistics page).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 5}},
    {"text": "Provision for credit losses in the next 10-Q exceeds 4 million USD in a quarter without matching loan growth (sec.gov)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 73.02, "basis": "P/B returns to its 5-year minimum of 1.8x from 1.6x [RA] as the record Q3 (margin expansion, record fee income) is recognised."},
    "base": {"probability": 0.5, "target_price_12m": 66.14, "basis": "The best-fit P/B plus sustainable ROE base value [fact sheet fair value], with ROE steady at 13.6% TTM [RA]; set from that method, not the unreliable blend."},
    "bear": {"probability": 0.25, "target_price_12m": 55.56, "basis": "P/E de-rates from 12.5x to the peer median of 10.7x [RA, peers] if credit costs from the acquisition or the unexplained fall erode the premium."}
  },
  "entry_price": 56.22,
  "entry_basis": "valuation file: P/B plus ROE base 66.14 x 0.85 [RA] (margin of safety on the best-fit method, since the blended fair value is flagged unreliable).",
  "replaces": null,
  "replacement_reason": null
}
```
