# Evaluation: Ipsen S.A. (EPA:IPN) — 2026-11-29
## Bear case
Somatuline, the flagship, now faces a U.S. generic that the FDA approved earlier than expected, and management itself flagged generics and launch spending as future margin pressure (Q3 call) [Certain]. The TTM ROIC of 23.0% and FCF margin of 28.6% are therefore likely a peak before erosion, not a new base [Likely]. The 5-year record already shows the moat is patent-based: operating margin fell from 32.2% to 26.1% and ROIC from 26.5% to 20.2% [Certain]. P/E of 27.4x sits above its 5y max and EV/Sales and P/B are also above range [Certain]; after a +35.4% year the price is extended, so any slowdown as generics bite risks a de-rating [Likely]. The fair value is flagged unreliable (methods disagree 3.1x), so the discount is not dependable [Certain]. Late-stage pipeline (Kartos) is unproven and segment mix is unavailable [Guessing].

## Bull case
A net-cash (net debt/EBITDA -0.68x), high-return business: ROIC 23.0%, FCF margin 28.6%, gross margin 81.0% [Certain]. The 5-year decline is a 2023-24 step-down that has reversed in the last 12 months (ROIC +2.2pp, FCF margin +7.1pp), so the direction change is a recovery, not erosion [Likely]. Q3 lifted FY sales and margin guidance on core-portfolio momentum [Likely]. On cash multiples the stock is not stretched: P/FCF 11.3x and an 8.84% FCF yield, EV/EBITDA below the peer median; P/E is inflated by non-cash charges [Likely]. The reverse DCF already prices -6.1% year-1 revenue growth, i.e. a generic decline is in the price [Likely]. The trend is healthy: above the 200-day average and beating SPY by +28.2pp over 12 months [Certain]. Net cash funds bolt-ons like Kartos [Certain].

## Decision
```json
{
  "ticker": "EPA:IPN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1y or 3y: the 5y fall in ROIC/operating margin was a 2023-24 step-down that the last 12 months reversed (ROIC 20.9% -> 23.0%, FCF margin 21.5% -> 28.6% [RA-T, CF-T]); Q3 2026 raised FY guidance (https://stockanalysis.com/quote/epa/IPN/transcripts/651774-q3-2026-tu/).",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Early U.S. Somatuline generic (https://www.wsj.com/health/pharma/ipsen-shares-fall-after-early-launch-of-u-s-generic-rival-2a892a5a) and management-flagged margin pressure erode peak returns while the price, above its 200-day after a +35.4% year, de-rates.",
    "veto": null
  },
  "thesis": "A net-cash, high-return specialty pharma whose recovery in returns must outrun Somatuline generic erosion that management has already flagged.",
  "rationale": "Quality and balance sheet are strong and cash multiples are reasonable, but the flagship faces an early U.S. generic and guided margin pressure, the fair value is unreliable and the scorecard earns no valuation points. Good but not compelling at this price: AVOID.",
  "price_at_decision": 169.20,
  "price_date": "2026-11-27",
  "research_note": "research/EPA-IPN/2026-11-29.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 22%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "FCF margin (TTM) falls below 20%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}},
    {"text": "Gross margin (TTM) falls below 78%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 78}},
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 230.0, "basis": "Generic erosion is slower than feared and guidance raises stick, so the market closes part of the gap to the DCF base of 268.60 [IS,CF,RA]; set below the unreliable fair-value bull of 262.43."},
    "base": {"probability": 0.45, "target_price_12m": 175.0, "basis": "Somatuline generics offset core-portfolio growth (Q3 call), so P/FCF holds near today's 11.3x, around its 5y range [RA]; below the unreliable base fair value of 207.51 because the P/E method gives only 85.33."},
    "bear": {"probability": 0.30, "target_price_12m": 136.77, "basis": "The early U.S. generic (WSJ headline [OV]) compresses margins and the multiple de-rates from above its 5y P/E max toward the fair-value bear of 136.77."}
  },
  "entry_price": 142.25,
  "entry_basis": "P/FCF back at its 5y median of 9.5x [RA] from 11.3x today; base fair value less margin of safety is not used because the fair value is flagged unreliable.",
  "replaces": null,
  "replacement_reason": null
}
```
