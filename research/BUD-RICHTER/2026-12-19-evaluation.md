# Evaluation: Gedeon Richter (BUD:RICHTER) — 2026-12-19
## Bear case
The re-rating has run ahead of the evidence [Certain]: 12-month change +61.5%, price +22.6% above its 200-day average, RSI 77.6, and P/E 11.6x and P/B 2.0x both sit above their own 5-year maxima [Certain]. Much of the valuation support now comes from trend strength rather than a discount; an extended price like this risks a de-rating if growth slows to the high single digits guided for 2026 [Likely]. The Direction change line is real: FCF margin fell from 29.3% to 26.8% over the last 12 months while operating margin rose, so cash is lagging profits [Certain]; if that is working capital in emerging-Europe or CIS receivables rather than timing, it is the first crack [Guessing]. Revenue by country is [data unavailable], the HUF move cannot be sized, and generic pricing plus patent expiries cap the moat [Guessing]. The mechanical bear fair value is 7,331.53 HUF [Likely].

## Bull case
This is a good business that is working [Certain]: TTM ROIC 22.2% (17.4% a year earlier), operating margin 34.5% (28.7% a year earlier), gross margin 67.8%, all at 2-year highs [Certain]. The FCF-margin dip looks like timing, not erosion: FCF conversion is 103.6% TTM and FCF margin remains far above FY2021-23 [Likely]. Net cash (net debt/EBITDA -0.61x), Altman Z 6.64 and a stable share count remove balance-sheet risk [Certain]. Despite the run, EV/EBITDA 6.7x is mid-range (44%) and P/FCF 11.2x low in its range (19%), with an 8.94% FCF yield [Certain]; peers trade far higher [Certain]. The reverse DCF prices -2.3% year-1 revenue growth against guided high single-digit growth [Likely]. Base fair value 18,482.11 HUF sits above the price [Certain]. Macro is context only per the overlay [Certain].

## Decision
```json
{
  "ticker": "BUD:RICHTER",
  "decision": "TRIM",
  "position_type": "CORE",
  "conviction": 3,
  "new_evidence": {"type": "price_move", "text": "The close rose to 15,500.00 HUF (2026-12-18) from the level at the 2026-11-23 HOLD; P/E is now above its 5y max and the base upside has narrowed (fact sheet HI, RA), which removes the trend-strength valuation points."},
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (29.3% to 26.8% over the last 12 months, fact sheet CF-T/IS-T) while operating margin (28.7% to 34.5%) and ROIC (17.4% to 22.2%) rose over the same window and FCF conversion is 103.6% TTM [CF,IS]: cash timing (working capital or capex), not weaker profitability.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating of an extended price (P/E above its 5y max, 12-month change +61.5%) if growth slows or the FCF-margin dip proves to be emerging-market receivables rather than timing. Hungarian country risk is not the key risk: the overlay finds no adverse currency, rate or regulatory event, only unmeasured HUF translation, and the 1.5% premium is already in fair value.",
    "veto": null
  },
  "thesis": "A net-cash pharma with rising returns and margins still compounds, but after the re-rating it trades above its own 5-year P/E range with limited upside to fair value.",
  "rationale": "The business strengthened; the only falling metric, FCF margin, is timing with conversion above 100%. But the price run has consumed most of the discount, so the scorecard gives conviction 3. The thesis has not broken, so TRIM to the smaller conviction-3 size rather than SELL.",
  "price_at_decision": 15500.00,
  "price_date": "2026-12-18",
  "research_note": "research/BUD-RICHTER/2026-12-19.md",
  "triggers": [
    {"text": "TTM operating margin falls below 28%, reversing most of the rise from 28.7% a year earlier to 34.5%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "TTM ROIC falls below 16%, back to the FY2021 level and erasing the returns improvement.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 16}},
    {"text": "TTM FCF margin falls below 18%, showing the rolling slide from 29.3% is structural, not timing.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}},
    {"text": "Net debt/EBITDA (ratios page) rises above 1.0x from -0.61x, signalling a debt-funded deal."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 20500, "basis": "EV/EBITDA moves toward its 5y max 9.1x [RA] on TTM EBITDA as operating margin holds near 34.5% [IS]; below the DCF bull 24,778.26 because guidance is high single-digit growth, not acceleration."},
    "base": {"probability": 0.5, "target_price_12m": 16500, "basis": "EV/EBITDA stays near 6.7x [RA] with EBITDA growing at the guided high single-digit rate (Q4 2025 call); between the EV/EBITDA base 14,574.46 and DCF base 20,435.93 since P/E already sits above its 5y max [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 11500, "basis": "Operating margin reverts toward FY2024 29.7% [IS] and EV/EBITDA to its 5y median 6.4x [RA], near the EV/EBITDA bear 11,141.92; above the DCF bear 5,426.34, which assumes a collapse no fundamental shows."}
  },
  "entry_price": 14800,
  "entry_basis": "Base fair value 18,482.11 x 0.85 is above the price, so anchored instead on EV/EBITDA back to its 5y median 6.4x [RA] from 6.7x today, where the discount points return.",
  "replaces": null,
  "replacement_reason": null
}
```
