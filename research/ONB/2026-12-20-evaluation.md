# Evaluation: Old National Bancorp (ONB) — 2026-12-20
## Bear case
The fall has no company-specific cause the note could find [Likely]; it looks like a regional-bank de-rating as high-yield spreads widened 1.01pp in three months (macro overlay) [Certain]. If that widening is the early sign of a credit cycle, the risk is in the loan book: the Q3 MD&A already shows a lower margin on lower loan yields and softer mortgage and capital-markets fees [company-reported] (https://www.sec.gov/Archives/edgar/data/707179/000070717926000067/onb-20260930.htm) [Certain]. Returns are ordinary: ROE 11.5% TTM, flat over five years [Certain]. The best valuation method (P/B + ROE, base 20.19) says the stock is fairly priced, not cheap, and the fair value is flagged unreliable [Certain]. The share count rose 10.97% on the Bremer deal, so the buyback mostly offsets dilution [Certain]. The FCF margin direction change (falling over five years, rising over the last 12 months) is bank working-capital noise, not evidence either way [Likely]. Piotroski F is 4 [Certain].

## Bull case
P/E of 8.6x is below its own five-year minimum of 8.7x and P/B of 1.0x is below the 1.2x peer median [Certain]. Q3 was a record EPS quarter with full-year EPS growth guided above 15%, strong deposit growth and stable credit (https://stockanalysis.com/stocks/onb/transcripts/712653-q3-2026/) [Likely]. TTM ROE of 11.5% is above the FY2025 9.0%, so Bremer is lifting returns [Certain]. The board raised the buyback to $700M on 17 December, buying at about book [Certain]. Spread levels near 3.7% are not stressed (macro overlay) [Certain]; if they retrace, the multiple can recover toward its 12.7x five-year median P/E with earnings unchanged [Guessing]. Short interest is falling [Certain].

## Decision
```json
{
  "ticker": "ONB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A fairly run Midwest regional bank de-rated with its sector; cheap on P/E but only fairly valued on book against ordinary returns.",
  "rationale": "The dip is a sector de-rating, not a broken business, but nothing makes it compelling: ROE is ordinary, the best method (P/B + ROE) says fairly valued, and the trend is down. Good but not compelling is an AVOID; cash is acceptable.",
  "price_at_decision": 21.10,
  "price_date": "2026-12-18",
  "research_note": "research/ONB/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE is flat over five years and up to 11.5% TTM [RA]; the FCF margin is rising over the last 12 months (34.5% -> 36.8%) and 3 years [CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A credit turn: widening spreads (macro overlay, HY +1.01pp in 3 months) feeding into higher non-accrual and criticized loans at the Jan 20, 2027 results, with the margin already lower on loan yields. The overlay's country risk is not adverse (US, no decree or policy shock); the credit channel is the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE TTM falls below 9% (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9}},
    {"text": "Net margin TTM falls below 28% (statistics page)", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "At the Jan 20, 2027 results the full-year EPS growth guidance is cut or withdrawn, or non-accrual and criticized loans rise (company filings)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 25.30, "basis": "Spreads retrace (macro overlay) and P/B re-rates to the 1.2x peer median [RA] on unchanged book value."},
    "base": {"probability": 0.5, "target_price_12m": 21.60, "basis": "P/E settles at the 8.8x peer median [RA] on TTM earnings, consistent with the P/B + ROE base of 20.19 [IS,BS] rather than the unreliable blend."},
    "bear": {"probability": 0.25, "target_price_12m": 19.00, "basis": "Credit costs rise as spreads widen (macro overlay bear case; its tilt is neutral, so weights are unchanged) and P/B falls to its 0.9x five-year minimum [RA]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard stays short of conviction 4 at any price because ROE of 11.5% earns only one quality point and the moat is narrow; a lower price would not change the decision.",
  "new_evidence": null,
  "replaces": null,
  "replacement_reason": null
}
```
