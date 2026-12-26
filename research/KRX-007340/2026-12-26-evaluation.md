# Evaluation: DN Automotive Corporation (KRX:007340) — 2026-12-26
## Bear case
The cash surge rests on one year: FCF margin went from -0.4% to 9.4% TTM, against 2.0% and 2.5% in FY2024-25, and the note judges it may be working-capital timing [Likely]. Strip it out and the stock is not cheap on its own history: P/E 6.7x sits at 83% of its 5y range, EV/EBITDA 5.9x at 80% and 11% above peers, P/B and EV/Sales above their 5y maxima [Certain]. EV/EBITDA fair value of 49,353.08 KRW is roughly the 49,900 KRW price [Certain]. The price is up 95.3% in 12 months with RSI 69.6 and the 50-day below the 200-day; a cash-flow fade or weaker auto volumes would de-rate an extended price [Likely]. ROCE fell from 19.6% to 15.4% while ROIC rose: a larger capital base, not lost margin [Likely]. No moat is evidenced; insiders hold 59.37% [Certain]. The BoK hike to 3.25% is a mild headwind [Likely].
## Bull case
Margins have stepped up structurally over five years: gross margin from 16.1% to 29.0% and operating margin from 9.6% to 15.0%, with ROIC up 2.3pp to 11.9% in the last year [Certain]. If cash conversion holds near the TTM 107.6%, a 15.97% FCF yield and P/FCF of 6.3x (4% of its 5y range) are cheap, and P/E 6.7x is 46% below the peer median [Certain]. Leverage is falling, net debt/EBITDA from 4.19x to 2.00x, Piotroski F 7 [Certain]. The reverse DCF implies -17.8% revenue growth, an undemanding bar [Certain]. Price is 19.2% above its 200-day average, a business that is working [Certain].
## Decision
```json
{
  "ticker": "KRX:007340",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A higher-margin, deleveraging Korean auto-parts maker whose cheapness depends on a single year of strong cash conversion and that trades near its EV/EBITDA fair value with no evidenced moat.",
  "rationale": "Quality and balance sheet are adequate, but the price already reflects the margin step-up on EV/EBITDA, P/E and P/B sit high in their own ranges, the FCF spike is unproven, and there is no evidenced moat. Good but not compelling: AVOID.",
  "price_at_decision": 49900,
  "price_date": "2026-12-24",
  "research_note": "research/KRX-007340/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin all rose over the last 12 months (fact sheet Recent direction, RA-T/IS-T/CF-T); only ROCE fell, consistent with a larger capital base rather than margin loss (note section 2).",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "The TTM FCF surge proves to be working-capital timing and margins slip with auto volumes, de-rating a price that has nearly doubled in 12 months. Korea's BoK hike is adverse but not the key risk: the overlay rates it a mild headwind already in the price, and the revenue split is unpublished.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin TTM falls below 12%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12}},
    {"text": "ROIC TTM falls below 9%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 9}},
    {"text": "FCF margin TTM falls below 3%, showing the spike was timing", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 3}},
    {"text": "Net debt / EBITDA rises above 3.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 60000, "basis": "FCF conversion holds near the TTM 107.6% [CF,IS] and P/E moves part way toward the 12.4x peer median [RA,P], above the EV/EBITDA bull of 51,719.26 because the DCF is unreliable and ignored."},
    "base": {"probability": 0.5, "target_price_12m": 50000, "basis": "EV/EBITDA stays near its current 5.9x, in line with the EV/EBITDA base fair value of 49,353.08 KRW [IS,BS,RA]; the DCF-driven blend is flagged unreliable and not used."},
    "bear": {"probability": 0.25, "target_price_12m": 40000, "basis": "Cash conversion reverts toward FY2025's 32.5% [CF,IS] and EV/EBITDA falls to its 5y median 5.3x [RA], near the EV/EBITDA bear of 40,095.38 KRW."}
  },
  "entry_price": 42000,
  "entry_basis": "valuation file: EV/EBITDA base 49,353.08 x 0.85 [IS,BS,RA] (the blended fair value is flagged unreliable, so the EV/EBITDA method is the anchor).",
  "replaces": null,
  "replacement_reason": null
}
```
