# Evaluation: Old National Bancorp (ONB) — 2026-12-21
## Bear case
ONB is an average regional bank priced as one: P/E 8.6x sits in line with the peer median of 8.8x, so the "below its 5y minimum" discount is sector-wide, not stock-specific [Certain]. Its best valuation method (P/B + ROE) gives a base of 20.19, below the 21.10 close; the 30.80 blend leans on an FCFE DCF the fact sheet flags unreliable (methods disagree 6.3x) [Certain]. Net interest margin fell year on year and loan growth is at the low end of guidance [Certain]. Net margin and FCF margin are down over five fiscal years; the last-12-month FCF rise (34.5% to 36.8%) is partly post-Bremer cost removal, a one-time lift [Likely]. Shares rose 10.97% YoY on the deal, and Piotroski F is 4 [Certain]. High-yield spreads widened 1.01pp in three months (overlay); further widening would hit both multiple and provisions [Likely]. The deposit franchise is replicable: no moat [Likely].
## Bull case
The recent fall has no company cause: the Q3 10-Q added no risk factors, provisions dipped versus Q2 and record Q3 EPS came with FY2026 guidance of EPS growth above 15% [Likely]. ROE is 11.5% TTM, above FY2025's 9.0%, as Bremer synergies come through [Certain]. FCF yield is 12.27% with FCF conversion near 100% [Certain]. The board expanded the buyback on 2026-12-17, which is accretive at a sub-9x P/E and roughly book value, and offsets the deal dilution [Likely]. P/B of 1.0x is 14% below the peer median of 1.2x [Certain]. If spreads (3.71%, far from the 7% stress anchor) stabilise, the multiple can return toward its 12.7x 5y median P/E [Guessing].
## Decision
```json
{
  "ticker": "ONB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A fairly run regional bank whose sell-off is sector-driven, but with no moat, a peer-level P/E and a best-method fair value near the price, the discount is not compelling.",
  "rationale": "The dip has no company cause, but ONB trades at the peer P/E and its P/B + ROE value is about the price; only the unreliable FCFE DCF shows big upside. ROE is improving, yet there is no moat and credit spreads are widening. Good but not compelling: AVOID.",
  "price_at_decision": 21.10,
  "price_date": "2026-12-18",
  "research_note": "research/ONB/2026-12-21.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE is flat over five years and up over the last year (11.5% TTM vs 9.0% FY2025) [RA]; FCF margin fell over five fiscal years but rose over the last 12 months (34.5% to 36.8%) and over three years [CF-T], helped by post-Bremer cost removal (note, sec.gov 10-Q).",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Credit-cost and margin pressure: widening spreads (HY +1.01pp in 3m, overlay) plus a falling net interest margin and low-end loan growth could cut ROE back toward 9%. Country risk is not adverse: ONB is US-only and the overlay records no currency, rate or regulatory action against it.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE falls below 9.0% (FY2025 level) on the statistics page", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 9.0}},
    {"text": "Net (profit) margin falls below 29.0%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 29.0}},
    {"text": "FCF margin falls below 30.0%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 30.0}},
    {"text": "Shares change YoY stays above 10% after the next two quarterly reports (buybacks not offsetting Bremer dilution)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 31.5, "basis": "Spreads stabilise and P/E returns toward its 12.7x 5y median [RA] on TTM earnings, helped by the expanded buyback (2026-12-17 release); set from P/E, not the unreliable blend."},
    "base": {"probability": 0.45, "target_price_12m": 22.0, "basis": "P/E holds near the 8.8x peer median [RA] and P/B near its 1.0x 5y median while ROE stays about 11.5% [RA]; reconciles with the P/B + ROE base of 20.19 plus a year of earnings retention, not the unreliable 30.80 blend."},
    "bear": {"probability": 0.30, "target_price_12m": 19.0, "basis": "P/B falls to its 0.9x 5y minimum [RA] as spreads widen and credit costs rise (overlay tilt toward bear, small, adds weight here); in line with the P/B + ROE bear of 19.44."}
  },
  "entry_price": 18.0,
  "entry_basis": "P/B well below its 0.9x 5y minimum [RA], under the P/B + ROE bear of 19.44, where the same evidence would give a real discount to the best method; the default (base 30.80 x 0.85) is above the price and the blend is unreliable.",
  "replaces": null,
  "replacement_reason": null
}
```
