# Evaluation: Federated Hermes, Inc. (FHI) — 2026-12-12
## Bear case
FHI is an active manager whose largest pool, money-market funds, is rate- and allocation-sensitive: money-market assets fell $27B QoQ in Q3 and a $1.7B fixed-income redemption hits Q4 [Certain] (https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/). The Direction change is real: ROIC fell from 35.5% to 33.4% over the last 12 months, 6.1pp below its 2-year high [Certain]; with operating margin flat over five years, the 5y ROIC lift came mostly from buybacks and a smaller capital base, not a better business [Likely]. Active fee pressure and passive competition are structural, so the moat is modest [Likely]. The fair value is flagged unreliable (DCF 103.75 vs P/E 42.82) and the bear fair value 57.83 sits below the price [Certain]. Part of the valuation case rests on trend strength (above the 200-day, +17.4% over 12 months); if AUM growth slows, an extended price risks a de-rating towards the 5y P/E low of 9.7x [Likely].
## Bull case
A net-cash, high-return franchise priced as if it were shrinking: the reverse DCF implies -7.4% year-1 revenue growth, while Q3 beat with record equity AUM of $110.5B and $6.5B of institutional wins awaiting funding [Certain] (https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/). P/E 10.9x and EV/EBITDA 7.3x sit in the bottom third of their 5y ranges and below peers [Certain]. FCF yield 9.04% funds a dividend and buybacks that cut shares 5.11% YoY, accretive at this multiple [Likely]. The ROIC dip is modest and from a peak: TTM ROIC 33.4% is still up 5.1pp over three years, FCF margin rose to 19.6% from 14.9%, and operating margin is flat [Certain]. Private-markets build-out (new capital-formation head) adds optionality [Guessing]. Beta 0.63 and relative strength +9.3pp vs SPY over 3 months show it working in a falling market [Certain].
## Decision
```json
{
  "ticker": "FHI",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC fell 35.5% -> 33.4% over 12 months from a FY2025 peak of 39.5% [RA-T], but operating margin is flat (27.8% vs 28.2%) [IS-T], FCF margin rose to 19.6% [CF-T], the 3-year change is still +5.1pp and the balance sheet is net cash (-0.15x) [RA]; Q3 beat with record equity AUM (https://stockanalysis.com/stocks/fhi/transcripts/721370-q3-2026/). A cyclical money-market swing off a peak, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Money-market and fixed-income outflows (money-market assets down $27B QoQ, a $1.7B Q4 redemption) plus structural active-fee pressure erode AUM and fees, de-rating a price supported partly by trend strength. Medium likelihood: equity AUM is at a record and wins await funding. Macro overlay is context only; no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash, 30%+ ROIC asset manager priced for shrinking revenue, with equity AUM at a record and buybacks shrinking the share count.",
  "rationale": "Scorecard conviction 4: top-tier returns, net cash, a bottom-third P/E and EV/EBITDA with a 9.04% FCF yield and a working trend. Money-market outflows are the risk, not yet a break. Standard core size set by Python; cash is near the floor, so it replaces a below-bar holding.",
  "price_at_decision": 60.52,
  "price_date": "2026-12-11",
  "research_note": "research/FHI/2026-12-12.md",
  "triggers": [
    {"text": "TTM ROIC falls below 25% (ratios page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "TTM operating margin falls below 24%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 24}},
    {"text": "TTM FCF margin falls below 14%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Net debt/EBITDA rises above 1.0x (balance sheet loses its net cash)", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 83.44, "basis": "Institutional wins fund and equity AUM keeps growing, so the market reprices towards the mechanical base fair value 83.44 led by the DCF [Fair value section]."},
    "base": {"probability": 0.5, "target_price_12m": 69.0, "basis": "Earnings hold and P/E returns to its 5y median 12.5x from 10.9x [RA], below the unreliable blended base because the P/E method (42.82) pulls against the DCF."},
    "bear": {"probability": 0.25, "target_price_12m": 52.0, "basis": "Money-market outflows (down $27B QoQ, transcript) cut fees and P/E de-rates towards its 5y low 9.7x [RA], near the 52-week low 50.81 [HI] and below the bear fair value 57.83."}
  },
  "replaces": "ZTS",
  "replacement_reason": "Cash sits near the floor and the portfolio holds 14 names, so a full-size buy must be funded. ZTS is a conviction-3 CORE holding below the buy bar; FHI clears it at 4 on the scorecard with net cash and a bottom-third own-history valuation."
}
```
