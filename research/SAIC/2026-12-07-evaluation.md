# Evaluation: Science Applications International Corporation (SAIC) — 2026-12-07
## Bear case
The re-rating is largely done: the stock is up 93.8% in twelve months, 45.1% above its 200-day average, RSI 75.4, and P/E 18.6x sits at 94% of its 5y range and above peers [Certain]. That price assumes growth, yet management guides only ~2% organic growth into FY2028 on the RITS headwind [Likely]; if growth slows the multiple can de-rate back toward its 14.6x median [Likely]. Returns are only adequate (ROIC 12.9%, gross margin 12.9%) and the moat is thin: recompetes are open to LDOS, CACI and BAH [Likely]. Leverage of 3.16x net debt/EBITDA is high for a services contractor, and a new senior notes issue was just priced [Certain]. Federal funding runs on a continuing resolution only through December 2026, with shutdown risk [Certain]. The mechanical bear value 101.07 shows how much rests on DCF margins holding [Certain]. Management churn in the CFO seat adds execution risk [Likely].
## Bull case
The business is working: operating margin 8.5% and FCF margin 8.8% are both at two-year highs and up 1.4pp and 3.0pp in a year, and ROIC has climbed from 9.4% to 12.9% [Certain]. Q3 FY2027 beat and lifted guidance, with adjusted EBITDA margin 10.5% [Likely]. On cash the stock is not expensive: P/FCF 10.8x, 27% below peers, FCF yield 9.26%, EV/EBITDA 10% below peers [Certain]. Shares are down 7.66% YoY, so buybacks compound per-share value [Certain]. The reverse DCF implies -5.4% revenue growth, a low bar for a contractor still growing organically [Certain]. Beta 0.27 and Piotroski F 7 make it a defensive, cash-generative compounder; base fair value 207.98 sits above the price [Certain].
## Decision
```json
{
  "ticker": "SAIC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "No ROIC, operating margin or FCF margin decline: rolling 12 months ROIC +0.7pp, operating margin +1.4pp, FCF margin +3.0pp [RA-T, IS-T, CF-T].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "De-rating of an extended price (P/E at 94% of its 5y range, 45.1% above the 200-day) if organic growth slows to the ~2% guided for FY2028 on the RITS headwind, compounded by continuing-resolution shutdown risk. Macro is context only (USD reporter, no adverse country risk).",
    "veto": null
  },
  "thesis": "A cash-generative federal IT integrator with improving margins and buybacks, but the price already reflects much of the improvement against low organic growth and a thin moat.",
  "rationale": "Margins, FCF and buybacks are improving and FCF yield is high, but returns are only adequate, the moat is thin, leverage is elevated and the stock has re-rated sharply on ~2% guided organic growth. Scorecard conviction below the buy bar: AVOID.",
  "price_at_decision": 169.67,
  "price_date": "2026-12-04",
  "research_note": "research/SAIC/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 7.0% [IS-T].", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 7.0}},
    {"text": "TTM FCF margin falls below 6.0% [CF-T].", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 6.0}},
    {"text": "Net debt/EBITDA rises above 4.0x [RA].", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 4.0}},
    {"text": "Organic revenue growth turns negative in a reported quarter (earnings release)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 211.86, "basis": "Margins keep expanding after the raised FY2027 guidance (transcript Q3 2027 [OV]) and the price reaches the mechanical bull fair value 211.86 [valuation file]."},
    "base": {"probability": 0.5, "target_price_12m": 175.0, "basis": "FCF margin holds near 8.8% [CF-T] but ~2% guided organic growth caps the P/E near its 5y max 19.0x [RA]; below the DCF-led base 207.98 because EV/EBITDA base 146.04 shows the multiple is already rich."},
    "bear": {"probability": 0.25, "target_price_12m": 131.51, "basis": "Growth slows on RITS and a shutdown, and EV/EBITDA reverts toward its 5y median 11.2x [RA], matching the EV/EBITDA bear value 131.51 [valuation file]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard cannot reach conviction 4 at any price (no moat, leverage above 3x scores zero on the balance sheet, quality level 1), so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
