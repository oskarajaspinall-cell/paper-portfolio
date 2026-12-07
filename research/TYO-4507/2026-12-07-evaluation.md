# Evaluation: Shionogi & Co., Ltd. (TYO:4507) — 2026-12-07
## Bear case
[Certain] Profitability is eroding on the last year, not the 5-year view: TTM operating margin fell from 36.2% to 31.6%, FCF margin from 43.9% to 38.7%, and ROIC sits 2.8pp below its 2-year high of 14.8% [IS-T, CF-T, RA-T]. [Guessing] The cause is not established; erosion of patent-protected and royalty income would be structural, and no input shows a guided reset. [Certain] The balance sheet swung from net cash (-1.96x net debt/EBITDA in FY2025) to 1.18x TTM [RA]. [Likely] IntraBio closed 2026-11-17 and F2G was announced 2026-12-01, so leverage likely rises further on unproven deals. [Certain] The stock has already re-rated: +31.9% over 12 months, 11.8% above its 200-day average, RSI 73.2 [ST]; an extended price risks a de-rating if the margin slide continues. [Certain] Mechanical bear value is 2,081.13 JPY, with rNPV [data unavailable].
## Bull case
[Certain] Cash generation remains exceptional: FCF margin 38.7%, FCF conversion 102.3%, FCF yield 8.29% [CF, ST]. [Certain] P/E of 12.3x sits 27% up its 5y range and 37% below the peer median of 19.7x; P/FCF of 12.1x is at 8% of its range [RA]. [Certain] The reverse DCF implies only 0.6% year-1 revenue growth, and base fair value is 4,120.99 JPY [fact sheet]. [Likely] Rare-disease acquisitions (IntraBio's AQNEURSA, F2G) diversify away from anti-infectives and could rebuild growth. [Certain] Share count is stable (+0.02% YoY), Altman Z 3.12, and the trend is strong: relative strength vs SPY +25.4pp over 12 months [HI]. [Certain] TTM ROIC (12.0%) and ROCE (11.1%) edged up versus a year earlier [RA-T].
## Decision
```json
{
  "ticker": "TYO:4507",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "Operating margin fell 36.2% -> 31.6% and FCF margin 43.9% -> 38.7% in the last 12 months, ROIC -8.3pp over 3 years [IS-T, CF-T, RA-T]; gross margin also slid from 86.8% (FY2024) to 81.6% TTM [IS]. The note could not establish the cause and no input shows a guided, temporary reset; erosion of high-margin patent/royalty income is the likeliest reading, so the temporary credit is not claimed.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Continued margin erosion (patent/royalty income fading) while serial M&A (IntraBio, F2G) lifts leverage from net cash toward and beyond 1.18x net debt/EBITDA; with the stock up 31.9% in 12 months and RSI 73.2, a further margin miss would also de-rate the price. Macro weight is context only; no adverse country risk flagged.",
    "veto": null
  },
  "thesis": "A highly cash-generative Japanese anti-infective and rare-disease drugmaker trading below peers on earnings, but with margins sliding and leverage rising on acquisitions.",
  "rationale": "Cheap on P/E and P/FCF with an 8.29% FCF yield, but operating and FCF margins are falling for an unestablished cause, the balance sheet has turned to net debt on unproven deals, and the price has already re-rated. Good but not compelling: AVOID, watch for proof the margin reset is temporary.",
  "price_at_decision": 3441.0,
  "price_date": "2026-12-04",
  "research_note": "research/TYO-4507/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 28% (statistics page).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "TTM ROIC falls below 10% (statistics page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Debt / EBITDA (statistics page) rises above 3.5x after the IntraBio and F2G acquisitions.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.5}},
    {"text": "Company guidance or results show the operating-margin decline is a temporary, explained reset (acquisition costs, investment) with recovery guided: would raise conviction."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 4946.17, "basis": "Rare-disease deals rebuild growth and margins stabilise, matching the mechanical bull fair value of 4,946.17 JPY [fact sheet Fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 3841.65, "basis": "Margins stabilise near 31.6% TTM and P/E holds near its 5y median of 13.6x: the P/E method base of 3,841.65 JPY, below the DCF base because the DCF assumes FCF margins the last year no longer supports [IS-T, RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 2694.25, "basis": "Margin erosion continues and acquisition leverage rises, de-rating P/E toward its 5y low of 9.5x: the P/E method bear of 2,694.25 JPY, above the DCF-led blended bear of 2,081.13 because FCF conversion of 102.3% limits downside [RA, CF]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard is held back by falling ROIC, operating and FCF margins with an unestablished cause and by rising acquisition leverage; a lower price would not lift conviction to 4 until evidence shows the margin decline is temporary."
}
```
