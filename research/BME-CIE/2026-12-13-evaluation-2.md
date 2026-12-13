# Evaluation: CIE Automotive, S.A. (BME:CIE) — 2026-12-13
## Bear case
CIE is a cyclical supplier to vehicle makers, and the cheapness is partly illusory: P/E of 10.0x sits near its 5y median of 9.6x, and the stock is dearer than peers on EV/EBITDA (+31%), P/FCF (+42%) and P/B (+29%) [Certain]. The base fair value of 47.06 leans on the DCF leg (54.42); the EV/EBITDA leg is only 32.34, so most of the upside is model-dependent [Certain]. ROIC is 4.0pp below its 2-year high of 18.9% and down over three years; if a heavier capital base earns less, returns could keep sliding in a downturn [Likely]. The Q2 2025 call cited declines in Europe and North America from tariffs and currency [Certain]. Geographic mix is unverified, so emerging-market or tariff exposure cannot be sized [Certain]. After a 3-month gain of 12.5% and RSI 69.5, the price is near overbought; slower auto volumes would de-rate it [Likely]. Moat evidence is unconfirmed [Guessing].
## Bull case
Five years of steady improvement: ROIC from 11.2% to 14.9%, gross margin from 37.1% to 44.1%, and net debt/EBITDA cut from 2.83x to 1.23x [Certain]. Over the last year operating margin (14.5%) and FCF margin (10.6%) are at 2-year highs, so the ROIC gap to its peak is not margin erosion [Certain]. FCF conversion of 126.9% and a 12.75% FCF yield fund continued deleveraging and give a cash cushion through a cycle [Certain]. EV/EBITDA 5.4x, P/FCF 7.8x and P/B 1.6x sit below their 5y minima, and the reverse DCF prices a -9.3% revenue decline while the Q3 2026 call reported nine-month sales growth at constant currency and reaffirmed guidance [Likely]. The price is above its 200-day average with positive relative strength vs SPY over 3 and 6 months [Certain]. Sustained mid-teens operating margins through the cost shock of FY2022 suggest a process or niche advantage [Likely].
## Decision
```json
{
  "ticker": "BME:CIE",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags ROIC down over three years (-2.1pp) and 4.0pp below its 2-year high, but it is flat over the last year (14.9% vs 14.9%) while operating margin (14.5%) and FCF margin (10.6%) sit at their 2-year highs and leverage fell to 1.23x [RA-T, IS-T, CF-T]: a capital-base effect, not lost share or pricing.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "An auto-production downturn or tariff hit in Europe/North America (flagged on the Q2 2025 call) compresses volumes and margins for an OEM supplier with limited pricing power, while the near-overbought price de-rates. The euro's slide is not the key risk: CIE reports in EUR, its foreign mix is unverified and the overlay finds the 0.5% home premium below the bar.",
    "veto": null
  },
  "thesis": "A deleveraging auto-parts supplier with rising five-year returns and margins at 2-year highs trades below its own 5-year EV/EBITDA, P/FCF and P/B minima, pricing a revenue decline the latest results do not show.",
  "rationale": "Scorecard 4: rising returns, low leverage and cash multiples below own-history floors with the price in an uptrend; the risks are cyclicality, a DCF-dependent upside and an unverified moat. Python sizes it; cash is near the floor, so it replaces ZTS.",
  "price_at_decision": 28.90,
  "price_date": "2026-12-11",
  "research_note": "research/BME-CIE/2026-12-13.md",
  "triggers": [
    {"text": "TTM ROIC falls below 12%, giving up most of the rise from 11.2% in FY2021 to 14.9%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 12.5%, near the FY2022 low of 12.0%, showing OEM pricing or volume pressure.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12.5}},
    {"text": "TTM FCF margin falls below 7%, under the FY2024 low of 7.3%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 7}},
    {"text": "Net debt/EBITDA (ratios page) rises above 2.5x from 1.23x, e.g. a debt-funded acquisition."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 42.0, "basis": "Margins hold at 2-year highs and the market moves toward the DCF base (54.42) as P/E re-rates toward its 5y max of 12.5x [RA], below the 54.81 bull fair value because auto cyclicality caps the multiple."},
    "base": {"probability": 0.5, "target_price_12m": 33.0, "basis": "EV/EBITDA returns toward its 5y median of 6.2x [RA], in line with the EV/EBITDA leg base of 32.34; below the 47.06 blended base because the DCF leg assumes growth a cyclical supplier rarely sustains."},
    "bear": {"probability": 0.25, "target_price_12m": 25.0, "basis": "An auto downturn or tariffs (Q2 2025 call cited Europe/North America declines, /quote/bme/CIE/transcripts/309658-q2-2025/) take the price back to the 52-week low of 24.80 [HI], below the 30.77 bear fair value."}
  },
  "replaces": "ZTS",
  "replacement_reason": "Cash sits near the floor, so a core buy cannot be funded otherwise. ZTS is held at conviction 3, below the buy bar, and its own thesis concedes companion-animal competition keeps the upside uncertain; CIE scores at the buy bar with cash multiples below its 5-year minima."
}
```
