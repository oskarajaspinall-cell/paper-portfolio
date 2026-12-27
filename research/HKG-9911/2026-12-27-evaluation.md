# Evaluation: Newborn Town Inc. (HKG:9911) — 2026-12-27
## Bear case
Returns are fading fast, not just off a peak. TTM ROIC fell from 52.6% to 31.7% in a year and sits far below its 2-year high of 102.0%; operating margin slipped from 13.8% to 11.8% and FCF margin from 20.9% to 19.3% [RA-T, IS-T, CF-T] [Certain]. Gross margin still rising while operating margin falls points to cost growth outrunning revenue, such as user acquisition, which in consumer social apps with low switching costs can be structural competitive pressure rather than investment [Guessing]. Shares outstanding rose 11.04% YoY, so per-share value lags [ST] [Certain]. P/E of 15.7x sits above its 5y max of 15.2x [RA] [Certain]. The price is below both its 50-day and 200-day averages and down 31.2% over 12 months: not a business that is working on trend [Certain]. No fair value is computable and revenue geography is unverified [Certain].
## Bull case
The cash engine is intact. FCF yield is 16.32% at P/FCF 6.1x, EV/EBITDA is 5.0x against a peer median of 10.9x, and the balance sheet is net cash (net debt/EBITDA -3.17x) [RA, ST] [Certain]. FCF conversion of 134.9% says earnings are real [Certain]. Even after the fade, ROIC of 31.7% and ROE of 44.1% are high, gross margin is at a 5-year best of 56.9%, Piotroski F is 7 and Altman Z 7.83 [Certain]. Insiders own 31.32%, aligning management [Certain]. If the margin dip is investment rather than lost share, a stabilisation at the March 2027 results could re-rate the multiple toward its own history [Guessing]. Beta of 0.49 and a pegged HKD limit macro drag (macro overlay) [Likely].
## Decision
```json
{
  "ticker": "HKG:9911",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A cash-generative, net-cash consumer app business on a high FCF yield whose returns and margins are fading, with dilution and a broken trend and no moat evidence.",
  "rationale": "Cheap on cash flow, but ROIC and operating margin are falling with an unexplained cause, shares are diluting, the price is below its 200-day average and no fair value is computable. Not compelling: AVOID.",
  "price_at_decision": 7.83,
  "price_date": "2026-12-24",
  "research_note": "research/HKG-9911/2026-12-27.md",
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "TTM ROIC fell 52.6% -> 31.7% and operating margin 13.8% -> 11.8% while gross margin rose to 56.9% [RA-T, IS-T, IS]; operating costs outgrowing revenue, with no primary source (guidance or investment plan) showing it is a temporary reset, so in a low-switching-cost app market it is treated as competitive pressure.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Continued erosion of operating margin and ROIC from rising acquisition costs and competition, compounded by ~11% annual dilution, would shrink per-share FCF and remove the cash-yield case. Country risk is not the key risk: the overlay finds the HKD peg stable and no confirmed foreign exposure, though revenue geography remains unverified.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 20%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 9%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 9}},
    {"text": "TTM FCF margin falls below 14%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Share count growth exceeds 15% YoY", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 15}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 12.07, "basis": "Margins stabilise at the March 2027 results and P/FCF re-rates to its 5y max of 9.4x [RA] on TTM FCF [CF]."},
    "base": {"probability": 0.45, "target_price_12m": 8.47, "basis": "FCF holds and P/FCF returns to its 5y median of 6.6x [RA]; no fair value is computable on the fact sheet, so the target rests on own-history multiples."},
    "bear": {"probability": 0.30, "target_price_12m": 6.13, "basis": "Earnings hold but P/E falls from above its 5y max back to its 5y median of 12.3x [RA] as the ROIC fade [RA-T] and dilution [ST] continue."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the decline in ROIC and operating margin has no evidenced temporary cause, there is no moat and no computable fair value; a lower price would not change the decision until margins stabilise.",
  "replaces": null,
  "replacement_reason": null
}
```
