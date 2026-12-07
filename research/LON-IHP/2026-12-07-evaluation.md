# Evaluation: IntegraFin Holdings (LON:IHP) — 2026-12-07
## Bear case
There is no mechanical fair value: both methods are [data unavailable], so the discount case rests on multiples alone [Certain]. P/E 19.2x is a premium to peers at 17.2x, and P/B 5.2x is far above peers [Certain]. Fiscal-year ROIC fell from 23.5% to 18.1% and operating margin from 76.6% to 64.0% over five years [Certain]. The TTM rebound to 78.5% comes with gross margin above 100%, so part may be interest on client cash rather than durable operating gains; if rates fall, that income fades [Guessing]. Management flagged platform revenue margin attrition [Likely]. Revenue follows UK market levels with beta 1.28 [Likely]. FCF yield 42.02% is a client-money distortion [Likely]. Results land on 9 Dec [Certain]. The price is only +2.5% over its 200-day average, so trend support is thin, and if inflows slow the shares could de-rate toward the 5-year low P/E of 15.7x [Likely].

## Bull case
Transact is a capital-light adviser platform with switching costs and scale: TTM ROIC 22.6%, ROCE 43.5%, ROE 28.9% [Certain] with net cash (net debt/EBITDA -2.13x) and Piotroski F 7 [Certain]. The last 12 months reversed the fiscal-year slide (ROIC 18.6% to 22.6%), consistent with FY2022 being a market-driven trough rather than lost share, with the balance sheet intact [Likely]. Management reported record net inflows, platform revenue up 11% and a dividend raised 15% at H1 2026 [Likely]. P/E 19.2x sits at the 19% position of its 5-year range, below the 22.4x median, and EV/EBITDA 7.1x is below its 5-year minimum of 8.8x [Certain]. A return to the median P/E on steady earnings would re-rate the shares [Guessing]. The macro overlay is context only [Likely].

## Decision
```json
{
  "ticker": "LON:IHP",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. The fiscal-year slide traces to the FY2022 market trough (ROIC 7.5%, operating margin 12.0% [RA,IS]) and the rolling 12 months recovered (ROIC 18.6% -> 22.6%, operating margin 45.3% -> 78.5% [RA-T,IS-T]) with net cash intact (https://stockanalysis.com/quote/lon/IHP/transcripts/422530-h1-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Fee and client-cash income fall with UK market levels and rates while platform revenue margin attrition continues (https://stockanalysis.com/quote/lon/IHP/transcripts/349147-h2-2025/); the TTM margin peak may not hold and the shares could de-rate. Macro overlay is context only; no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash, high-return UK adviser platform with recovering rolling returns trades low in its own P/E range, but with no computable fair value and a premium to peers the discount is not proven.",
  "rationale": "Quality and balance sheet are strong and the fiscal-year dip looks cyclical, but valuation evidence is thin: no fair value, P/E above peers, weak trend support and results imminent. The scorecard gives 3; good but not compelling is an AVOID.",
  "price_at_decision": 365.5,
  "price_date": "2026-12-04",
  "research_note": "research/LON-IHP/2026-12-07.md",
  "triggers": [
    {"text": "TTM ROIC falls below 15%, showing the rolling recovery has reversed beyond a market dip.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM operating margin falls below 55%, under the FY2025 level of 64.0%, showing fee attrition or lost cash income is structural.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 55}},
    {"text": "TTM net margin falls below 28%, under the five-year low of 32.9%.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Net debt/EBITDA on the ratios page (site definition) rises above 0x from -2.13x, i.e. the net cash position is gone."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 426, "basis": "P/E returns to its 5y median 22.4x [RA] on TTM earnings as record net inflows continue (H1 2026 transcript)."},
    "base": {"probability": 0.5, "target_price_12m": 370, "basis": "P/E holds near 19.2x [RA] with modest earnings growth offset by platform revenue margin attrition (H2 2025 transcript); no fair value is computable to reconcile against."},
    "bear": {"probability": 0.25, "target_price_12m": 299, "basis": "P/E falls to its 5y low 15.7x [RA] as lower UK markets and rates cut fee and client-cash income (beta 1.28 [ST])."}
  },
  "entry_price": 299,
  "entry_basis": "No fair value is computable, so anchored on P/E back at its 5y low of 15.7x [RA] on TTM earnings, where the discount would be proven.",
  "replaces": null,
  "replacement_reason": null
}
```
