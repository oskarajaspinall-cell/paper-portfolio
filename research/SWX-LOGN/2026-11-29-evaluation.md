# Evaluation: Logitech International (SWX:LOGN) — 2026-11-29
## Bear case
Peripherals are discretionary, copyable hardware; brand and distribution are the only barrier, and returns this high invite competition [Likely]. The price already sits above the mechanical base fair value of 80.18 CHF, with the DCF at 78.03, so there is no discount; the valuation support is trend strength, and a stock 7.0% above its 200-day average risks a de-rating if growth slows [Likely]. The 12-month change is -3.8%, so the uptrend is young [Certain]. ROIC is 8.4pp below its 2-year high and FCF margin 2.5pp below its 2024 peak; both are still higher than a year earlier, so this reads as normalisation from peaks, but a chip-supply disruption, rising component costs and weak European demand could turn it into a margin reset [Likely]. Regional revenue mix is [data unavailable], so country exposure is unchecked [Certain]. P/B sits above its 5y max [Certain].
## Bull case
An exceptional, net-cash franchise: ROIC 98.1%, ROCE 35.4% and operating margin 18.0% at its 2-year high, all rising over the last 12 months [Certain]. Gross margin expanded to 45.6% from 41.5% in FY2022, evidence of premiumisation and share gains [Likely]. FCF yield is 6.68% with FCF conversion above net income, and shares fell 2.63% year on year on buybacks [Certain]. P/E of 18.7x sits at the bottom of its own 5y range and below the peer median of 26.1x; EV/EBITDA is at 11% of its range [Certain]. The reverse DCF implies only 3.8% year-1 revenue growth, undemanding for a business shifting toward B2B [Likely]. Management expects the chip disruption to clear by the end of its third quarter [Likely]. Net debt/EBITDA of -1.46x and Altman Z of 8.83 make the downside a de-rating, not a solvency event [Certain].
## Decision
```json
{
  "ticker": "SWX:LOGN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC is 8.4pp below its 2-year high and FCF margin 2.5pp below its 2024 peak, yet both are up year on year (+20.7pp, +2.3pp) [RA-T, CF-T]; the near-term drag is a chip-supply disruption management expects to clear by the end of its third quarter (https://www.marketbeat.com/instant-alerts/event-logitech-international-sees-chip-supply-recovery-as-sales-hit-shrinks-to-70-million80-million-2026-11-22/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Component-cost inflation, supply disruption and weak European demand compress margins from their highs while the price, above base fair value and supported by trend rather than discount, de-rates if growth slows.",
    "veto": null
  },
  "thesis": "A net-cash, very high-return peripherals franchise with rising margins trades at the bottom of its own P/E range but above its mechanical base fair value, so the upside rests on margins holding at their highs.",
  "rationale": "Quality, direction and balance sheet are strong, but the price sits above base fair value and the valuation support is only modest trend strength with a negative 12-month change; the scorecard lands below the buy bar. Good but not compelling: AVOID, watch the entry price.",
  "price_at_decision": 86.56,
  "price_date": "2026-11-27",
  "research_note": "research/SWX-LOGN/2026-11-29.md",
  "triggers": [
    {"text": "TTM gross margin falls below 41%, back under the FY2022 level of 41.5%, showing premiumisation has reversed.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 41}},
    {"text": "TTM operating margin falls below 14%, giving up the expansion from 14.3% in FY2022 to 18.0%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 14}},
    {"text": "TTM ROIC falls below 60%, back toward the FY2024 level of 59.8%, showing the returns step-up was not durable.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
    {"text": "Net debt/EBITDA on the ratios page rises above 0x (net cash used up), or the chip-supply disruption is still unresolved after the January 2027 results."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 102.97, "basis": "Supply clears and operating margin holds at its 18.0% high [IS-T], lifting the price to the mechanical bull fair value of 102.97 CHF [fair value section], near the 52-week high of 102.80 [HI]."},
    "base": {"probability": 0.5, "target_price_12m": 84.48, "basis": "Margins hold and EV/EBITDA stays near its 5y median of 13.8x [RA], matching the EV/EBITDA fair value of 84.48 CHF, a touch above the blended base of 80.18 CHF [fair value section]."},
    "bear": {"probability": 0.25, "target_price_12m": 65.0, "basis": "Component costs and weak European demand compress margins from their highs and the multiple de-rates toward the 52-week low of 65.00 CHF [HI]; the mechanical bear of 35.86 CHF is DCF-driven and too severe for a net-cash business with ROIC of 98.1% [RA]."}
  },
  "entry_price": 68.15,
  "entry_basis": "valuation file: base 80.18 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
