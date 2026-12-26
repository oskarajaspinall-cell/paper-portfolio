# Evaluation: CIE Automotive, S.A. (BME:CIE) — 2026-12-26
## Bear case
CIE is a cyclical auto-parts supplier whose earnings ride vehicle production and OEM pricing power; the moat is unproven [Guessing]. ROIC is 4.0pp below its 2-year high of 18.9% and down 2.1pp over three years, so returns on a bigger capital base have not kept pace [Certain]. Versus peers it is dearer on every multiple, e.g. EV/EBITDA +48% and P/B +113% [Certain], so a sector de-rating has room to run. The fair-value upside rests on the DCF leg (53.50) while EV/EBITDA gives only 32.34 [Certain]. After a +21.8% 3-month run the price sits 13.5% above its 200-day average with RSI 74.7 [Certain]: if tariffs or weak Europe/North America volumes slow growth, the recent gain can reverse [Likely]. Geographic mix is unsourced, so emerging-market currency risk is unmeasured [Certain].

## Bull case
The business keeps improving where it counts: operating margin 14.5% and FCF margin 10.6% are at 2-year highs, gross margin rose to 44.1% and net debt/EBITDA fell every year from 2.83x to 1.23x [Certain]. The ROIC gap to its peak reflects a larger capital base, not margin erosion, and ROIC was flat over the last year [Likely]. Q3 2026 reportedly reaffirmed guidance with cash conversion above target [Guessing]. Yet EV/EBITDA 5.7x sits below its 5-year minimum, P/FCF 8.3x near its low, FCF yield 11.98%, and the reverse DCF implies -7.9% year-1 revenue growth [Certain]. A business shrinking that fast is not what the cash flows show, so re-rating toward the base fair value of 46.45 is plausible while the uptrend confirms it is working [Likely].

## Decision
```json
{
  "ticker": "BME:CIE",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A deleveraged, high-margin auto-parts supplier with stable-to-improving margins and cash conversion trades below its own 5-year EV/EBITDA floor while the price implies a shrinking top line.",
  "rationale": "Margins and FCF are at 2-year highs, leverage keeps falling and multiples sit near 5-year lows; the ROIC gap to its peak is a capital-base effect. Nothing since the purchase breaks the thesis, so the position is held at its current size rather than added after a sharp run.",
  "price_at_decision": 30.75,
  "price_date": "2026-12-24",
  "research_note": "research/BME-CIE/2026-12-26.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC is 4.0pp below its 2-year high and -2.1pp over 3 years [RA-T], but flat over the last year while operating margin 14.5% and FCF margin 10.6% are at 2-year highs [IS-T, CF-T] and leverage fell to 1.23x [BS]: a larger capital base, not lost pricing or share (note section 2).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "An auto-production downturn or tariff hit to Europe/North America volumes that pushes margins and ROIC down and de-rates a stock already up sharply over 3 months. Country risk is not the key risk: Spain carries a 0.5% premium, the ECB deposit-rate rise is modest at 1.23x leverage, and no foreign market is verified at 10%+ (macro overlay).",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12%, showing returns eroding beyond a capital-base effect.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 12.5%, showing lost pricing power with OEMs.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12.5}},
    {"text": "TTM FCF margin falls below 7%, breaking the cash-conversion leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 7}},
    {"text": "Net debt/EBITDA rises above 2.5x, reversing the deleveraging.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 46.0, "basis": "Margins hold at 2-year highs and the market re-rates toward the DCF-led base fair value of 46.45 [IS-T, valuation file]."},
    "base": {"probability": 0.5, "target_price_12m": 36.0, "basis": "EV/EBITDA moves from 5.7x back toward its 5y median 6.2x [RA] with FCF margin near 10.6% [CF-T], between the EV/EBITDA leg 32.34 and the DCF leg 53.50."},
    "bear": {"probability": 0.25, "target_price_12m": 25.0, "basis": "A tariff/volume downturn in Europe and North America (Q2 2025 transcript, /quote/bme/CIE/transcripts/309658-q2-2025/) cuts EBITDA and the price returns to its 52-week low area of 24.80 [HI], below the bear fair value 30.40."}
  },
  "entry_price": null,
  "entry_basis": "Already at conviction 4 at the current price; no lower entry level is needed for a buy-bar holding.",
  "replaces": null,
  "replacement_reason": null
}
```
