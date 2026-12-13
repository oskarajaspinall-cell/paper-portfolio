# Evaluation: CIE Automotive (BME:CIE) — 2026-12-13
## Bear case
CIE is a supplier to vehicle makers, so OEM pricing power and the auto cycle cap its returns [Likely]. ROIC is 4.0pp below its 2-year high of 18.9% and down 2.1pp over three years [Certain]; if that reflects capital that earns less, not a temporary build-up, the DCF-led base fair value of 47.06 overstates value. The EV/EBITDA leg alone gives 32.34, not far above the price [Certain]. Against peers it is dearer on EV/EBITDA, P/FCF and P/B; the discount is only on P/E [Certain]. The geographic mix is unverified, so tariff and regional demand exposure cannot be sized; the Q3 call cited uneven regional markets and trade uncertainty [Guessing]. RSI 69.5 after a 3-month gain of 12.5% and a 50-day still below the 200-day mean the price is extended short term with no confirmed uptrend [Certain]. No moat is confirmed by a primary source [Certain].
## Bull case
Quality is improving on every measure that matters: ROIC 14.9% vs 11.2% in FY2021, operating margin 14.5% and FCF margin 10.6% both at 2-year highs, FCF/net income 126.9% [Certain]. The ROIC gap to its 2-year high comes with flat ROIC over the last year and rising margins, so it reads as a larger capital base rather than erosion [Likely]. Net debt/EBITDA has fallen every year from 2.83x to 1.23x [Certain]. The stock is cheap on its own history: EV/EBITDA 5.4x, P/FCF 7.8x and P/B 1.6x are all below their 5-year minima, FCF yield 12.75%, and the reverse DCF prices in -9.3% revenue growth while nine-month sales grew at constant currency and guidance was reaffirmed [Likely]. The bear fair value of 30.77 is still above the 28.90 close [Certain].
## Decision
```json
{
 "ticker": "BME:CIE",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "thesis": "A deleveraged, high-margin auto-parts supplier with improving returns trades below its own 5-year valuation floors while the price implies a shrinking top line.",
 "rationale": "Scorecard conviction 4: improving margins and cash conversion, low leverage, and multiples below their own 5-year floors with the price implying shrinking revenue. Risks are cyclical and the moat unconfirmed, so the standard conviction-4 size, set by Python. Cash is near the floor, so it replaces JKHY, a conviction-3 hold.",
 "price_at_decision": 28.9,
 "price_date": "2026-12-11",
 "research_note": "research/BME-CIE/2026-12-13.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC is 2.1pp lower over 3 years and 4.0pp below its 2-year high, but flat over the last year (14.9% vs 14.9%) while operating margin 14.5% and FCF margin 10.6% sit at 2-year highs and net debt/EBITDA fell to 1.23x [RA-T, IS-T, CF-T]: a larger capital base, not margin erosion.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "An auto-production downturn or OEM price pressure (tariffs, uneven regional markets cited on the Q3 2026 call) cutting margins; exposure cannot be sized as the geographic mix is unverified. Country risk is not the key risk: the overlay finds the 0.5% home premium below the 1% bar and no foreign market shown at 10%+; the weaker euro is a translation question, not a policy action.",
  "veto": null
 },
 "triggers": [
  {
   "text": "ROIC (TTM) falls below 12%",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 12
   }
  },
  {
   "text": "Operating margin (TTM) falls below 12.5%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 12.5
   }
  },
  {
   "text": "FCF margin (TTM) falls below 7%",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 7
   }
  },
  {
   "text": "Net debt / EBITDA (ratios page) rises above 2.5x"
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 37.68,
   "basis": "Margins hold at 2-year highs and EV/EBITDA re-rates toward its 5y range, matching the EV/EBITDA bull leg 37.68 [fair value, RA]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 32.34,
   "basis": "Guidance reaffirmed on the Q3 2026 call [OV transcript] and EV/EBITDA moves back from below its 5y minimum, the EV/EBITDA base leg 32.34; below the DCF-led blend 47.06 because peers trade cheaper on EV/EBITDA [RA, P]."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 24.8,
   "basis": "An auto downturn or tariff hit to margins sends the price back to its 52-week low 24.80 [HI], below the bear fair value 30.77 as the cycle overrides the DCF."
  }
 },
 "replaces": "JKHY",
 "replacement_reason": "JKHY is held at conviction 3 (HOLD 2026-12-05) with a price that already implies growth above its own framework; CIE scores 4 with multiples below their 5-year floors. Cash is near the floor, so a full-size buy needs the sale.",
 "second_opinion": {
  "file": "research/BME-CIE/2026-12-13-evaluation-2.md",
  "conviction": 4
 }
}
```
