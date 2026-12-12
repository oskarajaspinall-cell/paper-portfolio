# Evaluation: East West Bancorp, Inc. (EWBC) — 2026-12-12
## Bear case
The fall has no stock-specific cause: no company news since the 20 October results [Likely], so it is a macro de-rating of a rate- and credit-sensitive bank. The Fed resumed hiking in September [company-reported], the 2y sits above fed funds (more hikes priced) and the HY spread widened 1.06pp in 3 months (macro overlay) [Certain]. That hits deposit costs, provisions and the multiple; Q3 NIM was already down 4 bps [company-reported] [Certain]. Even after the drop, P/E 10.6x and P/B 1.7x sit mid their 5y ranges and above the peer medians of 9.3x and 1.3x [Certain]; the 8.2x P/E low is the bear anchor [Likely]. Fair value is flagged unreliable (methods disagree 3.8x); the best-fit P/B + ROE base of 119.87 is little above the price [Certain]. China exposure is unsized [Certain]. The **Direction change** in FCF margin is bank cash-flow timing, not quality [Likely].

## Bull case
Nothing in the business broke: Q3 was a record for revenue, NII and EPS, with FY NII growth guided to 9%-10% and charge-off guidance lowered [Likely]. ROE is 16.6% TTM, flat over five years and above peers, and the 34.40% efficiency ratio [company-reported] is a durable cost edge [Likely]. The stock has de-rated from P/B 2.0x to 1.7x, removing the stretched-valuation obstacle of the 9 November AVOID [Certain]. RSI 21.4 is deeply oversold, short interest only 3.05% [Certain]. The reverse DCF implies -4.0% year-1 revenue growth, pessimistic against record revenue [Likely]. Shares are shrinking (-0.45% YoY) and the FCF yield is 13.69% [Certain]. If hikes pause, P/E recovering toward its 11.4x median restores the price [Likely].

## Decision
```json
{
  "ticker": "EWBC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROE is flat at 16.6% TTM [RA] and the FCF margin rose from 49.9% to 71.5% over the last 12 months, a 2-year high [CF-T]; the five-year FCF margin fall reflects bank deposit and loan timing, not a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A renewed Fed hiking cycle with widening credit spreads (macro overlay) lifts deposit costs and CRE/C&I provisions and compresses the bank multiple toward its 5y P/E low. Country risk (China cross-border) is unsized and unverified in the overlay, so it is a secondary sentiment risk, not the key risk: no current figure shows it.",
    "veto": null
  },
  "new_evidence": {"type": "price_move", "text": "The price fell from 128.84 (2026-11-06) to 111.20 (2026-12-11), de-rating P/B from 2.0x to 1.7x [RA] on macro, not company news."},
  "thesis": "A high-ROE, low-cost cross-border bank whose business is intact, de-rated by a macro rate and credit-spread shock that may not yet be over.",
  "rationale": "The dip is macro, not a broken business, and it removed the stretched-valuation obstacle, but the price is still mid its own 5y ranges and above peers, the fair value is unreliable, the trend is down and the macro tilt is toward bear. Not compelling: AVOID.",
  "price_at_decision": 111.20,
  "price_date": "2026-12-11",
  "research_note": "research/EWBC/2026-12-12.md",
  "triggers": [
    {"text": "TTM ROE falls below 13%, under the five-year range (15.7%-19.1%), showing the return premium is eroding.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 13}},
    {"text": "TTM net margin falls below 45%, under the five-year low of 48.9%, signalling funding-cost or provision pressure.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 45}},
    {"text": "Provisions or net charge-offs in the Q4 release (est. Jan 21, 2027) rise materially above the lowered guidance, or the NII growth guide is cut."},
    {"text": "The company discloses a material US-China regulatory or trade action affecting its cross-border business, or the TCE ratio falls below 9%."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 145.0, "basis": "Hikes pause, guided 9%-10% NII growth lands [OV transcript] and P/E recovers toward its 5y median 11.4x [RA], below the fair-value bull 165.51."},
    "base": {"probability": 0.45, "target_price_12m": 124.0, "basis": "ROE holds near 16.6% [RA] with P/B near its 1.7x median, landing near the P/B + ROE base 119.87 and below the blended base 136.22, which is flagged unreliable."},
    "bear": {"probability": 0.30, "target_price_12m": 95.0, "basis": "Per the macro overlay (tilt toward bear, small; probability moved toward bear), further hikes and wider spreads lift provisions and push P/E toward its 8.2x 5y low [RA]."}
  },
  "entry_price": 101.89,
  "entry_basis": "P/B + ROE best-method base 119.87 x 0.85 (valuation file), used instead of the blended base 136.22 because the fact sheet flags the blend unreliable.",
  "replaces": null,
  "replacement_reason": null
}
```
