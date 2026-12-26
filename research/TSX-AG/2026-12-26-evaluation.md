# Evaluation: First Majestic Silver Corp. (TSX:AG) — 2026-12-26
## Bear case
Returns are a silver-price windfall, not a proven franchise: ROIC was -9.6% in FY2023 and only reached 17.1% TTM on a metal rally [Certain]; miners are price takers with no visible moat [Likely]. The macro overlay tilts toward bear: the real yield and the dollar both rose over ~3m, the chain that sets silver [Certain]. The FCF margin is already 4.8pp below its 2-year high of 37.4%, an early sign the margin peak is passing rather than a one-off [Likely]. The Endeavour acquisition adds dilution on top of 15.02% share growth and integration risk; the market sold the stock about 13% on the day [Certain]. Price is 33.7% below its 200-day average with no trend support, and no mechanical fair value is computable, so the cheapness rests on peak-ish TTM earnings [Certain]. Mexican operating risk is unquantified [Likely].
## Bull case
On trailing figures the stock is cheap: EV/EBITDA 5.0x vs a peer median of 6.9x, P/FCF 9.9x vs 12.7x, and a 10.05% FCF yield [Certain]. The balance sheet is net cash (net debt/EBITDA -0.90x), Altman Z 4.53, so a silver downturn is survivable [Certain]. Operating margin of 46.9% TTM vs 17.2% a year earlier shows strong operating leverage on a largely fixed cost base [Certain]. The Endeavour deal creates the leading primary silver producer, which could earn a scale premium once integrated [Guessing]. Per the macro overlay, a reversal in real yields and the dollar would lift silver and re-rate the multiple from depressed levels [Likely]. The FCF dip from its high is small, and FCF is still 16.9pp above a year ago, so the direction change is not yet a structural break [Likely].
## Decision
```json
{
  "ticker": "TSX:AG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash silver miner on low trailing multiples, but its returns are a commodity-price peak with no moat, an adverse macro tilt, no computable fair value and a dilutive pending acquisition.",
  "rationale": "Trailing multiples look cheap, but they rest on cyclical peak margins, the price is far below its 200-day average (no trend strength), fair value is unavailable and the Endeavour deal adds dilution and integration risk. The scorecard gives conviction 3, below the buy bar; cash is the better outcome.",
  "price_at_decision": 16.36,
  "price_date": "2026-12-24",
  "research_note": "research/TSX-AG/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; the FCF margin is only off its 2-year high (32.6% TTM vs 37.4% at 2026-06-30) while still 16.9pp above a year earlier [CF-T], and ROIC and operating margin are at their 2-year highs [RA-T, IS-T].",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Silver price reversal compressing peak margins (operating margin 46.9% TTM vs 29.2% FY2025 [IS]) while the Endeavour deal adds dilution and integration risk; the macro overlay's real yield and dollar trend is adverse. Mexico country risk is not the key risk: no verified decree, tax or rate event was found, and the weaker peso trims USD costs (macro overlay).",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "FCF margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "Net debt/EBITDA rises above 1.5x after the Endeavour deal funding"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 22.5, "basis": "Real yields and the dollar reverse (macro overlay), margins hold and EV/EBITDA re-rates from 5.0x to the 6.9x peer median [RA, P:PAAS, P:HL, P:CDE, P:EXK]."},
    "base": {"probability": 0.45, "target_price_12m": 16.5, "basis": "Silver range-bound; EV/EBITDA stays near 5.0x as some margin fade offsets deal synergies, with fair value [data unavailable] so the target is set from the current multiple [RA]."},
    "bear": {"probability": 0.3, "target_price_12m": 11.0, "basis": "Macro overlay tilts toward bear (moderate): silver weakens and operating margin falls back toward FY2025's 29.2% [IS], cutting EBITDA at a similar multiple, plus deal dilution."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: returns are a commodity-price peak with no moat and a pending dilutive acquisition, and no fair value is computable; a lower price alone would not lift this to conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
