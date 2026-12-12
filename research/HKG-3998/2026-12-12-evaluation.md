# Evaluation: Bosideng International Holdings Limited (HKG:3998) — 2026-12-12
## Bear case
Gross margin has slipped every year, from 60.1% in FY2022 to 56.9% TTM [Certain]: the brand may be buying volume with discounting while opex leverage, which cannot run forever, holds operating margin at 20.1% [Likely]. TTM ROIC of 48.3% sits 20.4pp below its 2-year high of 68.7% [Certain]; part of that is the September TTM catching pre-winter inventory, but a warm winter or a weak Chinese consumer would make it real [Guessing]. Piotroski F is 4 and FCF is lumpy (FCF conversion 90.1% to 220.5% across years) [Certain]. Shares rose 1.59% YoY, unexplained [Certain]. China risk is priced via a 3.5% premium, but the PBoC rate and any policy action are unverified in the overlay, so not adverse but not cleared [Certain]. The H1 2027 release (2026-11-25) was not read, so the newest half is unexamined [Certain]. A single-category, weather-exposed brand rarely re-rates fast [Likely].

## Bull case
A net-cash (-1.53x net debt/EBITDA) market leader earning ROIC of 48.3%, ROE of 24.7% and a 20.1% operating margin trades at 11.4x P/E and 5.9x EV/EBITDA, the bottom of its own 5-year ranges (13% and 4%) and below peer medians [Certain]. The price implies -2.6% revenue growth in year 1 while operating margin is flat at its 2-year high and ROIC is up 10.5pp YoY [Certain]. FCF margin recovered to 20.0% from 12.2% [Certain]. The mechanical bear fair value of 4.58 is about the price; base 6.23 [Certain]. The stock is also working: above its 200-day average, +14.4pp vs SPY over 6 months, with beta 0.49 [Certain]. The ROIC gap to the 2-year high compares a seasonal September TTM with a March fiscal-year figure, not a deteriorating business [Likely].

## Decision
```json
{
 "ticker": "HKG:3998",
 "decision": "HOLD",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "Python finds nothing falling over 1 or 3 years. The ROIC gap to the 2-year high compares a September TTM (pre-winter inventory build in a seasonal down-apparel business) with a March year-end; ROIC is +10.5pp YoY vs 37.8% [RA-T], operating margin is flat at its 2-year high 20.1% [IS-T], FCF margin rose to 20.0% from 12.2% [CF-T] and ROCE is +0.8pp YoY.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Brand discounting in a weak Chinese consumer or warm winter erodes gross margin (already down 2.8pp over 5 years to 56.9% [IS]) faster than opex leverage can offset. Country risk is not the key risk: the overlay finds CNY stable and HKD pegged, no verified decree or regulator action, and the 3.5% China premium is already in the fair value.",
  "veto": null
 },
 "thesis": "China's leading down-jacket brand, net cash with high ROIC and a flat 20% operating margin, trades at the bottom of its own 5-year P/E and EV/EBITDA ranges while the price implies shrinking revenue.",
 "rationale": "Quality, balance sheet and a discount to both own history and peers are intact; the ROIC gap to its high is a seasonal TTM effect, not a broken thesis. The position already sits at its target size, so HOLD rather than ADD; caps handle China concentration.",
 "price_at_decision": 4.61,
 "price_date": "2026-12-11",
 "research_note": "research/HKG-3998/2026-12-12.md",
 "triggers": [
  {"text": "Gross margin falls below 54% (brand discounting).", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 54}},
  {"text": "Operating margin falls below 17%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
  {"text": "ROIC falls below 30%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
  {"text": "FCF margin on the trailing cash-flow page falls below 10% for a reported period."}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 6.75, "basis": "Margins hold and the market accepts the DCF base of 6.75 [IS,CF,RA]; the mechanical bull of 12.92 is not used because it needs growth the flat-margin, falling-gross-margin record does not support."},
  "base": {"probability": 0.5, "target_price_12m": 5.2, "basis": "EV/EBITDA returns toward its 5y median 6.8x from 5.9x [RA], matching the EV/EBITDA base fair value of 5.20; below the blended base 6.23 because the DCF and multiple methods diverge and the DCF leans on the 3.5% premium-adjusted cash flows."},
  "bear": {"probability": 0.25, "target_price_12m": 4.45, "basis": "Gross margin keeps sliding and EV/EBITDA stays near its 5y low 5.6x [RA], the EV/EBITDA bear value 4.45, close to the mechanical bear 4.58."}
 },
 "entry_price": null,
 "entry_basis": "Held at conviction 4; no entry price needed while the holding stays at the buy bar."
}
```
