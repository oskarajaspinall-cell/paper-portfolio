# Evaluation: BANDAI NAMCO Holdings Inc. (TYO:7832) — 2026-12-07
## Bear case
The price has outrun every own-history yardstick [Certain]: P/E 28.5x against a 5y max of 25.3x, EV/EBITDA 15.2x against 12.9x, P/FCF 32.3x against 29.1x [RA]. Even the mechanical bull fair value of 6,095.50 JPY sits 14.6% below the 7,135 close, and the reverse DCF needs 20.6% year-one revenue growth [Certain]. The stock is 48.3% above its 200-day average after a 91.9% six-month run [HI]: an extended price risks a sharp de-rating if the hit slate merely normalises [Likely]. Earnings are hit-driven; operating margin fell to 8.6% in FY2024 [IS] [Certain]. ROIC is 3.5pp below its 2-year high and FCF margin fell over five fiscal years with conversion at 88.4% versus 118.9% in FY2025, cause untested [Likely]. Overseas revenue mix is unsized, so yen and US-demand exposure cannot be judged [Certain].
## Bull case
A high-return, net-cash IP owner [Certain]: TTM ROIC 31.7%, ROE 18.2%, net debt/EBITDA -1.61x, Altman Z 7.75 [RA, ST]. The last 12 months are improving: operating margin 15.2% (+1.7pp), ROIC +3.6pp, FCF margin 8.8% to 9.9% [IS-T, RA-T] [Certain]; the ROIC gap to its peak is a modest retreat, not a break [Likely]. Franchises (Gundam, Dragon Ball, Digimon) are monetised across games, toys, film and venues, with a steady global launch slate in the headlines [OV] [Likely]. Against Japanese entertainment peers it is roughly in line (EV/EBITDA -2%, P/FCF -1%) [Certain], so the market may be re-rating a durable IP compounder that the history-based fair value cannot see [Guessing]. Shares outstanding fell 0.95% YoY [ST].
## Decision
```json
{
  "ticker": "TYO:7832",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. The fact sheet's direction lines (5y FY FCF-margin decline 11.5% to 9.6%, ROIC 3.5pp below its 2-year high) are hit-cycle swings with net cash intact; the last 12 months are rising (FCF margin 8.8% to 9.9%, ROIC +3.6pp, operating margin +1.7pp) [RA-T, CF-T, IS-T].",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "De-rating: P/E, EV/EBITDA, P/FCF and P/B all sit above their 5y max and the price is 48.3% above its 200-day after a 91.9% six-month run; any slowdown in hits would compress the multiple. Country risk is not the key risk: the overlay finds no adverse Japan shift (premium 0.5%, a weaker yen helps translation).",
    "veto": null
  },
  "thesis": "An excellent net-cash IP franchise whose price already discounts growth well beyond its history, leaving no valuation margin for a hit-driven business.",
  "rationale": "Quality and the 12-month trend are strong, but every multiple is above its 5y max and even the bull fair value is below the price, so the valuation pillar gives no support. Good business, not a compelling buy at 7,135 JPY: AVOID.",
  "price_at_decision": 7135.0,
  "price_date": "2026-12-04",
  "research_note": "research/TYO-7832/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 22%: the IP returns are fading, not cycling.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 22}},
    {"text": "Operating margin (TTM) falls below 11%: a FY2024-style hit drought.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 11}},
    {"text": "FCF margin (TTM) falls below 7%: cash conversion breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 7}},
    {"text": "Net debt/EBITDA rises above 0x: net cash is gone.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 7558, "basis": "Hit slate sustains the 12-month margin gains and the peer-level multiple (EV/EBITDA in line with the 15.5x peer median) holds, retesting the 52-week high of 7,558 JPY [HI, RA]."},
    "base": {"probability": 0.45, "target_price_12m": 6095.5, "basis": "Earnings keep growing but the multiple drifts back toward its own 5y max (P/E 25.3x), landing at the mechanical bull fair value of 6,095.50 JPY; above the base fair value because the model's own-history assumptions miss the recent margin step-up [IS-T]."},
    "bear": {"probability": 0.3, "target_price_12m": 4272.1, "basis": "Hit cycle normalises as in FY2024 (operating margin 8.6%) and the multiple reverts to its 5y median (P/E 20.8x), consistent with the base fair value of 4,272.10 JPY [IS, RA]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
