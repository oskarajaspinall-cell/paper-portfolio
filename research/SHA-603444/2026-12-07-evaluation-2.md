# Evaluation: G-bits Network Technology (SHA:603444) — 2026-12-07
## Bear case
G-bits is a hit-driven game developer: fiscal ROIC swung from 145.3% (FY2022) to 63.8% (FY2024) and back, so today's TTM ROIC of 166.8% is near a cyclical high, not a floor [Certain]. Rolling ROIC is already 36.4pp below its 2-year high of 203.2% and FCF margin is down 2.9pp in a year to 39.5%, 6.1pp under its 2-year high: the current hits may be past peak monetisation [Likely]. No segment, title or pipeline data is available, so the next cycle cannot be underwritten [Certain]. The price is 13.7% below its 200-day average with 3-month momentum of -21.5%; the market is pricing decay (reverse DCF: -8.2% year-1 revenue) [Certain]. China games licensing and minors' playtime rules are a standing, unquantified regulatory risk [Guessing]. Dividend and buyback policy is [data unavailable], so the net cash may not reach minorities [Likely].
## Bull case
Even after the drawdown this is an exceptional franchise: 94.2% gross margin, 40.5% operating margin (up 1.6pp year on year), ROCE 40.7% and net cash (net debt/EBITDA -1.88x) [Certain]. FCF/NI of 131.8% shows earnings are cash-backed [Certain]. The stock trades at P/E 10.7x, EV/EBITDA 6.3x and P/FCF 8.1x, all below their 5-year minimums, at a 12.37% FCF yield and below the peer median on P/E and P/FCF [Certain]. The price already implies revenue falling 8.2% next year, while the mechanical bear fair value of 343.02 sits above the price and base is 461.14 [Certain]. The FCF-margin dip is from an unusually high level and still leaves it above FY2022-FY2024 [Certain]; with the balance sheet intact it looks like hit-cycle timing, not a broken model [Likely]. Insiders own 44.13%, aligning management [Certain].
## Decision
```json
{"ticker": "SHA:603444",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {"decline_cause": "temporary", "decline_evidence": "FCF margin fell 2.9pp in the last 12 months and ROIC sits below its 2-year high [CF-T, RA-T], but operating margin rose 1.6pp and ROIC rose 67.4pp year on year with net cash intact [IS-T, BS]; the dip is hit-cycle timing from a peak, not lost share or a price cap.", "moat": "narrow", "key_risk": "medium", "key_risk_text": "Hit decay: fiscal ROIC halved from FY2022 to FY2024 [RA] and no pipeline data exists, so the current titles fading without a replacement is the risk most likely to break the thesis; the price already implies an 8.2% revenue fall. China country risk is not the key risk: the overlay finds the yuan stable and no verified regulatory action, and the 3.5% premium is already in fair value (2026-12-07-macro.md).", "veto": null},
 "thesis": "A net-cash, very high-return game developer trades below its own 5-year minimum P/E, EV/EBITDA and P/FCF at a 12.37% FCF yield, pricing a revenue decline that rising operating margin does not yet show.",
 "rationale": "Scorecard total 9 gives conviction 4: exceptional returns, net cash and a price below every 5-year minimum multiple, with the bear fair value above the price. Hit decay is real but already priced. Python sizes it; with cash near the floor and China/HK near its cap it must replace a China/HK holding.",
 "price_at_decision": 314.00,
 "price_date": "2026-12-04",
 "research_note": "research/SHA-603444/2026-12-07.md",
 "triggers": [
  {"text": "TTM gross margin falls below 88%, back to the FY2024 level of 87.9%, showing monetisation of the core titles is fading.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 88}},
  {"text": "TTM ROIC falls below 60%, under the FY2024 trough of 63.8%, showing the hit cycle has rolled over without replacement.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
  {"text": "TTM operating margin falls below 30%, under the FY2024 five-year low of 31.9%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
  {"text": "TTM FCF margin falls below 25%, under the FY2023 five-year low of 27.0%, showing cash generation breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 560.44, "basis": "Current titles hold and multiples recover toward their 5y median P/E of 16.6x [RA], matching the mechanical bull fair value 560.44 [IS,CF,RA]."},
  "base": {"probability": 0.45, "target_price_12m": 410.00, "basis": "Earnings ease from the cyclical high but P/E re-rates toward its 5y minimum of 15.4x [RA]; set below the mechanical base 461.14 because rolling FCF margin and ROIC are already off their 2-year highs [RA-T, CF-T]."},
  "bear": {"probability": 0.30, "target_price_12m": 300.10, "basis": "Hit decay pulls margins back toward FY2024 levels (operating margin 31.9% [IS]) and the multiple stays below its 5y minimum, retesting the 52-week low of 300.10 [HI]; below the mechanical bear 343.02, which does not model a title fade."}
 },
 "replaces": "HKG:9999",
 "replacement_reason": "The buy breaches the 1.5% cash floor and the 25% China/HK cap, so it must replace a China/HK holding. Swapping one China games franchise for another keeps sector and country exposure steady while moving to higher returns on capital and a cheaper position in its own 5-year range (my judgement)."
}
```
