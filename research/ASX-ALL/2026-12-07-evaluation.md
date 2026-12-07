# Evaluation: Aristocrat Leisure Limited (ASX:ALL) — 2026-12-07
## Bear case
The business is fine; the price is the problem. P/E is 30.1x, above its 5y max of 28.3x, and P/B 7.1x is also above its max [Certain]. The price sits above even the mechanical bull fair value of 44.02 AUD, and the reverse DCF needs 18.7% year-1 revenue growth, far above what the FY26 headline describes as low-single-digit constant-currency growth [Likely]. The stock is 18.3% above its 200-day average with RSI 67.2 after a 30.4% six-month run [Certain]: an extended price like this risks a de-rating toward the 5y median multiples if growth slows [Likely]. ROIC fell from 24.3% in FY2023 to 16.7%, and net debt/EBITDA moved from net cash to 0.63x, so incremental capital earns less than before [Certain]. A CEO handover in April 2027 adds execution risk [Likely]. US gaming-licence and regulatory risk is ever-present [Guessing].

## Bull case
Aristocrat is a high-quality, working business: operating margin 30.4%, FCF margin 24.6%, FCF conversion 109.4%, ROCE 24.5% and rising [Certain]. Operating margin and ROIC held flat over the last year rather than slipping [Certain]. Proven game brands, regulatory approvals and installed-base lock-in plausibly give a narrow moat [Likely], and the push of Lightning Link titles into North American online casinos extends that franchise into a growing channel [Likely]. Shares fell 2.97% YoY via buybacks, Altman Z is 8.33 and Piotroski F 7, so the balance sheet carries no stress [Certain]. Beta of 0.34 and relative strength of +34.2pp vs SPY over six months show a stock that is working [Certain]. Management guided to FY27 NPATA growth in constant currency [Likely].

## Decision
```json
{
  "ticker": "ASX:ALL",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: TTM ROIC is flat (+0.1pp) and operating margin flat over the last year [RA-T, IS-T], ROCE rising. The older ROIC step-down from FY2023 coincided with net debt/EBITDA moving from -0.26x to 0.68x in FY2024 [BS,IS], i.e. capital deployed, with operating margin rising over the same period.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Valuation de-rating: P/E 30.1x sits above its 5y max of 28.3x [RA] and the price implies 18.7% year-1 revenue growth (reverse DCF) against modest reported growth; a growth slowdown would compress the multiple. Country risk is not adverse per the macro overlay (developed-market US exposure, USD strength a mild tailwind), so it is not the key risk.",
    "veto": null
  },
  "thesis": "A high-quality, cash-generative slot and digital-gaming franchise whose price already sits above its own 5-year multiple range and every mechanical fair-value case.",
  "rationale": "Quality and balance sheet are strong, but the valuation gives no discount and the price is too far above the value blend for trend-strength points; the scorecard lands below the buy line. Good but not compelling at 30.1x earnings: AVOID, watch the entry price.",
  "price_at_decision": 67.43,
  "price_date": "2026-12-04",
  "research_note": "research/ASX-ALL/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 14%, showing acquired capital is not earning its keep", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 14}},
    {"text": "Operating margin falls below 27%, breaking the product-leadership pricing case", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 27}},
    {"text": "Net debt/EBITDA rises above 2.0x (debt-funded M&A changing the risk profile)", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FY27 results show NPATA decline in constant currency, contradicting guided growth"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 72.03, "basis": "Online expansion and FY27 NPATA growth push EV/EBITDA to its 5y max 18.8x [RA] on TTM EBITDA [IS]; above the mechanical bull 44.02 because the DCF ignores the uptrend and moat the market is paying for."},
    "base": {"probability": 0.5, "target_price_12m": 63.40, "basis": "P/E settles back to its 5y max of 28.3x [RA] on TTM earnings as the 30.4% operating margin holds flat [IS-T]; still well above base fair value 40.94 since own-history DCF growth understates a franchise compounding via buybacks."},
    "bear": {"probability": 0.25, "target_price_12m": 48.66, "basis": "Growth disappoints versus the 18.7% the reverse DCF implies and EV/EBITDA de-rates to its 5y min 12.7x [RA]; between the mechanical base 40.94 and the price, as cash conversion of 109.4% [CF] limits downside."}
  },
  "entry_price": 34.80,
  "entry_basis": "valuation file: base 40.94 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
