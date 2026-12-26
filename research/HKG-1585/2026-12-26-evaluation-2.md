# Evaluation: Yadea Group Holdings (HKG:1585) — 2026-12-26
## Bear case
Yadea is a thin-margin hardware maker (operating margin 7.5% TTM [IS]) whose earnings already halved once: FY2024 ROIC fell to 11.7% and FCF margin to -4.2% [RA,CF] [Certain]. The FY2025 ROIC of 51.2% is a high-water mark, not a run-rate; TTM ROIC is 29.6pp below it [RA-T] [Likely]. FCF margin fell from 13.6% to 6.6% over the last 12 months [CF-T] [Certain], so the 9.48% FCF yield overstates steady cash generation [Likely]. Revenue mix is unverified and China dominant [Likely]; a domestic price war, a subsidy withdrawal or new e-bike safety rules could repeat FY2024 [Guessing]. Below-range multiples (P/E 10.2x vs 10.7x 5y min [RA]) may mark a lower plateau, not a discount: the reverse DCF prices -11.7% year-1 revenue growth, and the market may be right [Guessing]. The price is below its 200-day average and down 21.4% over 12 months [ST]: no trend support [Certain].

## Bull case
A net-cash balance sheet (net debt/EBITDA -3.34x [RA]), Piotroski 7 [ST] and ROIC above 20% in four of five years [RA] show a scale leader earning well above its cost of capital on thin margins [Likely]. The last year is improving, not breaking: TTM ROIC +3.5pp, ROCE +3.3pp and operating margin +0.9pp year on year [RA-T,IS-T] [Certain]; the FCF drop sits alongside 96.3% FCF/NI conversion, consistent with working-capital timing [Likely]. Valuation is below its own 5y range on P/E, EV/EBITDA and P/B and far below peers (-49% P/E, -65% EV/EBITDA [RA]) [Certain]. The mechanical base fair value is HKD 14.76 [FS], and the reverse DCF implies a revenue decline that steady sales would beat [Likely]. Three-month relative strength of +17.4pp vs SPY [HI] hints the trough is passing [Guessing].

## Decision
```json
{
  "ticker": "HKG:1585",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags FCF margin (13.6% -> 6.6% TTM [CF-T]); ROIC/ROCE also sit below their FY2025 high. But TTM ROIC (+3.5pp), ROCE (+3.3pp) and operating margin (+0.9pp) rose year on year [RA-T,IS-T] and FCF/NI conversion is 96.3% [CF,IS], consistent with working-capital timing after a one-off FY2025 peak, with net cash intact [RA].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A renewed Chinese price war or e-bike regulation/subsidy change repeating the FY2024 reset (ROIC 11.7%, FCF margin -4.2% [RA,CF]). This China business risk is the key risk; the overlay's country risk (CNY, policy rate) is not adverse, the CNY being stable, and no dated regulatory event was found.",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC electric two-wheeler leader priced below its own 5-year multiple range, where the market discounts a revenue decline the last 12 months do not show.",
  "rationale": "Scorecard conviction 4: high and rising TTM returns, net cash and multiples below the 5y range give a real discount; FY2024 showed how fragile thin margins are, so the key risk is medium. Python sizes it. Cash is near the floor and the China/HK and sector caps are nearly full, so it must replace a holding.",
  "price_at_decision": 9.46,
  "price_date": "2026-12-24",
  "research_note": "research/HKG-1585/2026-12-26.md",
  "triggers": [
    {"text": "TTM operating margin falls below 6.0% (statistics page).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 6.0}},
    {"text": "TTM ROIC falls below 15% (statistics page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 3% (statistics page).", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 3}},
    {"text": "Net cash is lost: net debt/EBITDA (debt less cash and short-term investments, ratios page) turns positive."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 14.6, "basis": "P/E re-rates to its 5y median 15.8x [RA] on TTM earnings as ROIC and operating margin keep rising year on year [RA-T,IS-T]; close to the mechanical base fair value of 14.76 [FS]."},
    "base": {"probability": 0.45, "target_price_12m": 10.4, "basis": "Earnings hold and P/E returns to around its 5y minimum 10.7x [RA]; below the mechanical base 14.76 [FS] because its through-cycle DCF spread (bear -3.05 to bull 28.51) is too wide to anchor on."},
    "bear": {"probability": 0.3, "target_price_12m": 6.5, "basis": "A FY2024-style reset (net margin back to 4.5% [IS]) at a P/E near the 5y minimum 10.7x [RA], below the 52-week low of 7.67 [HI]."}
  },
  "replaces": "HKG:3998",
  "replacement_reason": "Cash is near the floor and the China/HK country cap and Consumer Discretionary sector cap leave no room; HKG:3998 is the holding whose sale frees both (HKD reporter, same sector). Python's swap test decides whether the edge is large enough; if not, this BUY waits in the funding queue."
}
```
