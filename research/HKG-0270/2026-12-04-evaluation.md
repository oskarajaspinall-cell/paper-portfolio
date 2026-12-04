# Evaluation: Guangdong Investment (HKG:0270) — 2026-12-04
## Bear case
Returns are utility-like, not high quality: ROIC 8.3% TTM and ROE 9.2% in FY2025 sit below a 10% hurdle, so the stock is a bond proxy, not a compounder [Certain]. The fall has no identified cause: the Q3 2026 filings could not be read, so a tariff, impairment or parent-driven issue cannot be ruled out [Likely]. FCF margin fell from 46.8% to 41.6% over the last 12 months, 15.0pp below its 2-year high; FY2023-24 conversion above 300% was a working-capital or capex swing, so the cash yield overstates the run rate [Likely]. US 10y real yields rose 0.46pp in 3m and HKD rates follow the Fed under the peg, pressing the multiple of a long-duration yield stock (macro overlay) [Certain]. GDH parent control and low-return property, retail and hotel assets limit what minorities capture [Likely]. The dividend-discount value of 5.84 HKD sits below the close [Certain].
## Bull case
The price sits below its own 5-year minimum P/E (9.3x vs 9.5x) and EV/EBITDA (6.6x vs 7.0x), and 35% below peers on EV/EBITDA, while operating margin is flat at 38.0% and ROIC rose 1.7pp over the year [Certain]. Net debt/EBITDA fell from 3.96x to 0.60x, so the balance sheet is no longer a constraint [Certain]. The FCF yield is 17.75% even after the rolling decline, and the reverse DCF implies -21.6% year-1 revenue growth that contracted water supply does not suggest [Likely]. The stock is -22.6% in 3m against SPY -4.4% with no earnings-type reaction and RSI at 31.0, consistent with a rate-driven de-rating rather than a business break [Likely]. If real yields retrace, the P/E can recover toward its 11.9x 5y median on unchanged earnings (macro overlay) [Guessing].
## Decision
```json
{
 "ticker": "HKG:0270",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Only the rolling FCF margin is falling (46.8% to 41.6%, factsheet CF-T); FY2023-24 FCF conversion above 300% was a working-capital/capex swing, ROIC rose 1.7pp and operating margin is flat at 38.0% (IS-T, RA-T), and net debt/EBITDA is 0.60x, so the cash decline is normalisation, not lost business.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "The key risk is that the unexplained fall reflects a business event in the Q3 2026 filings we could not read (tariff, impairment or parent-driven transaction), leaving the low-return water earnings re-rated lower for good. Country risk is not the key risk: the HKD peg is intact and CNY slightly firmer (macro overlay), so there is no translation threat; the adverse element is HKD rates tracking a firmer Fed (fed funds +0.26pp in 3m), which pressures the multiple but not the earnings, and tariff or regulatory risk could not be verified.",
  "veto": null
 },
 "thesis": "A deleveraged Hong Kong/Guangdong water utility trades below its own 5-year minimum P/E and EV/EBITDA on stable margins, but single-digit ROIC and an unexplained fall keep it below the buy bar.",
 "rationale": "Cheap on its own history and peers with a strong balance sheet, but ROIC of 8.3% is below the quality bar, the dividend-discount value sits under the price, fair value is flagged unreliable and the cause of the fall is unidentified. A falling price alone is not a buy; conviction stays at 3, so AVOID.",
 "price_at_decision": 6.83,
 "price_date": "2026-12-03",
 "research_note": "research/HKG-0270/2026-12-04.md",
 "triggers": [
  {"text": "TTM ROIC falls below 6.0%, back under the FY2022-23 trough, showing returns are eroding.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 6}},
  {"text": "TTM operating margin falls below 33%, reversing most of the post-FY2023 expansion.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 33}},
  {"text": "Net debt/EBITDA on the ratios page rises above 2.0x, reversing the deleveraging (e.g. a parent-driven acquisition)."},
  {"text": "TTM FCF margin (cash-flow page) falls below 30%, showing the cash decline is structural rather than normalisation."}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 10.45, "basis": "Real yields retrace and the P/E recovers toward the bottom half of its 9.5x-11.9x 5y range on unchanged earnings, matching the P/E method's bull value of 10.45 [RA; macro overlay]."},
  "base": {"probability": 0.45, "target_price_12m": 7.22, "basis": "Earnings hold but the multiple stays near its 5y minimum, in line with the P/E method's bear value of 7.22; set below the unreliable DCF-led blend base of 13.12 because the dividend-discount value of 5.84 contradicts it [factsheet fair value]."},
  "bear": {"probability": 0.30, "target_price_12m": 5.18, "basis": "Real yields above 3.25% or a higher China/HK risk premium anchor the price to the dividend-discount bear value of 5.18; the macro overlay's small tilt toward bear raises this probability [2026-12-04-macro.md]."}
 },
 "entry_price": null,
 "entry_basis": "Price is not the obstacle: ROIC of 8.3% sits below the scorecard's quality bar, so a lower price would not lift conviction to 4; the cause of the fall is also unidentified.",
 "replaces": null,
 "replacement_reason": null
}
```
