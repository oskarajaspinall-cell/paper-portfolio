# Evaluation: NBT Bancorp Inc. (NBTB) — 2026-12-26
## Bear case
ROE is 11.5% TTM, but the five-year trend is falling from 12.7% in FY2021, and net margin 29.7% is still below FY2021's 31.8% [Certain]. This is a solid but unremarkable regional bank with a modest local-deposit moat [Likely]. Shares outstanding rose 5.47% YoY, consistent with acquisition issuance, so per-share growth is diluted [Likely]. The macro overlay tilts toward bear (small): fed funds +0.26pp in a month, a flattening curve and HY spreads +0.82pp over 3 months point to higher deposit costs and provisions, pressing ROE toward the 9% trigger [Likely]. The price sits below both its 50-day and 200-day averages after a -12.1% three-month move, so there is no trend support [Certain]. Fair value is flagged unreliable (methods disagree 3.0x); the best-fit P/B + ROE method gives a base of 42.39, below the price [Certain]. Piotroski F of 4 is middling [Certain].
## Bull case
The stock is cheap on its own history: P/E 10.8x at its 5y minimum, P/FCF 9.5x below its 5y minimum, P/B 1.2x at 13% of its range, and an FCF yield of 10.55% [Certain]. The reverse DCF implies -6.3% revenue growth while Q3 2026 was a record quarter for net interest income with broad loan growth [Likely]. FCF margin is rising (33.6% TTM, +1.4pp on a year) with FCF conversion of 112.8% [Certain]. ROE recovered from 9.9% in FY2025 to 11.5% TTM [Certain]. Beta 0.50 and a deposit franchise in upstate New York limit downside [Likely]. If hikes pause and the curve re-steepens, P/E could re-rate toward its 12.8x median (macro overlay) [Guessing].
## Decision
```json
{
  "ticker": "NBTB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap, cash-generative regional bank whose mid-range ROE, narrow moat and margin headwinds from a flattening curve make it fairly rather than compellingly priced.",
  "rationale": "Cheap on own-history multiples, but ROE is only 11.5%, fair value is unreliable with the best-fit P/B + ROE method below the price, no trend support, and macro tilts toward bear. Good but not compelling: AVOID.",
  "price_at_decision": 44.92,
  "price_date": "2026-12-24",
  "research_note": "research/NBTB/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROE recovered from 9.1% (FY2023) to 11.5% TTM [RA] and FCF margin is rising to 33.6% [CF-T]; Q3 2026 reported record net interest income (https://stockanalysis.com/news/pr/131598-nbt-bancorp-inc-announces-record-third-quarter-2026-results-and-declares-cash-dividend/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Deposit-cost and credit squeeze: a further rise in the 2y yield and HY spreads past 4.5% (macro overlay) compress NIM and lift provisions, taking ROE toward 9%. US-only business, so there is no adverse country risk beyond this rate cycle.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 9%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9}},
    {"text": "FCF margin (TTM) falls below 30%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 30}},
    {"text": "Net margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 25}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 52.4, "basis": "P/B re-rates from 1.2x to its 5y median 1.4x [RA] as hikes pause and the curve re-steepens (macro overlay macro_bull); set from P/B, not the unreliable blend."},
    "base": {"probability": 0.45, "target_price_12m": 46.2, "basis": "P/E moves from 10.8x to the peer median 11.1x [RA] on flat earnings; below the unreliable blended base because the best-fit P/B + ROE base is 42.39."},
    "bear": {"probability": 0.30, "target_price_12m": 41.2, "basis": "P/B falls to its 5y minimum 1.1x [RA] as deposit costs and provisions press ROE toward 9%; probability raised for the macro overlay's small tilt toward bear (research/NBTB/2026-12-26-macro.md)."}
  },
  "entry_price": 38.1,
  "entry_basis": "P/B + ROE (best method) bear value 38.09 (valuation file, P/B + ROE bear) [RA]: the blended fair value is unreliable, so the anchor is the best-fit method's bear case, where the discount would be clear.",
  "replaces": null,
  "replacement_reason": null
}
```
