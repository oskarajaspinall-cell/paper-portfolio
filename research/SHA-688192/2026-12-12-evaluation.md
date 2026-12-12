# Evaluation: Dizal (Jiangsu) Pharmaceutical Co., Ltd. (SHA:688192) — 2026-12-12
## Bear case
The profit is probably not recurring. Operating margin went from -102.4% in FY2025 to 68.4% TTM, on a 99.1% gross margin. That pattern fits a one-off licence upfront or milestone payment better than product sales [Likely]. Nobody could verify the cause, because the company site was blocked [Certain]. If the payment does not repeat, the 11.81% FCF yield and the 59.1% ROCE disappear [Likely]. Fair value is [data unavailable], so no model supports the price [Certain]. The stock trades 13.4% above its 200-day average, so the valuation points come from trend strength. An extended price risks a sharp de-rating if the next results (est. Apr 26, 2027) show the revenue base was licensing [Likely]. Shares rose 7.35% YoY, which is dilution [Certain]. The macro overlay found no confirmed China pricing or reimbursement action, but a single-product oncology seller is exposed to one [Guessing].
## Bull case
The balance sheet is strong: net debt/EBITDA is -1.24x, Altman Z is 12.56 and Piotroski F is 7 [Certain]. ZEGFROVY is marketed, and ASH 2026 oral presentations for golidocitinib and birelentinib point to more products [Likely]. FCF conversion of 98.8% shows the TTM profit is real cash, not accruals [Certain]. EV/Sales of 4.9x sits below the peer median of 8.1x [Certain]. The trend is healthy: 6-month momentum is +67.5%, the stock sits above its 200-day average, and RSI is 51.2 [Certain]. If product revenue recurs, the price is undemanding for a profitable innovative-drug company [Guessing].
## Decision
```json
{
  "ticker": "SHA:688192",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over the last year. TTM operating margin, FCF margin, ROIC and ROCE are all at their 2-year highs [IS-T, CF-T, RA-T]. The 5-year ROCE decline reflects earlier pre-profit losses.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "The TTM profit is likely a one-off licence or milestone payment and not recurring product sales; nobody could verify the cause (note section 2). China country risk is not the key risk: the overlay found the CNY stable and no confirmed pricing or reimbursement action.",
    "veto": {"code": "data_conflict", "reason": "The 2025 revenue on the overview is far below TTM revenue, with no explanation, and the cause could not be checked. Fair value cannot be computed, so the quality and trend points rest on a possibly non-recurring year."}
  },
  "thesis": "This is a commercial-stage Chinese oncology developer whose sudden profitability may be a one-off licensing event, not a durable earnings base.",
  "rationale": "The balance sheet and trend are strong, but the entire quality signal rests on one unexplained TTM swing from heavy losses to a 68.4% operating margin, and there is no computable fair value. Until results show the revenue recurs, the evidence does not support high conviction, so I take no position.",
  "price_at_decision": 62.17,
  "price_date": "2026-12-11",
  "research_note": "research/SHA-688192/2026-12-12.md",
  "triggers": [
    {"text": "TTM operating margin falls below 30%, showing the profit was a one-off", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM FCF margin falls below 25%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Net debt/EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}},
    {"text": "FY2026 company-reported product sales (excluding licensing) show growth, which would confirm the revenue recurs (a positive trigger for re-research)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 71.26, "basis": "Product revenue proves recurring at FY2026 results, and the stock retests its 52-week high of 71.26 [HI] with EV/Sales still below the peer median of 8.1x [RA]."},
    "base": {"probability": 0.40, "target_price_12m": 61.02, "basis": "Revenue mix stays unclear and the price drifts around its 50-day average of 61.02 [ST,HI], with P/B near the peer median of 5.7x [RA]; there is no mechanical fair value [data unavailable] to anchor it."},
    "bear": {"probability": 0.35, "target_price_12m": 35.73, "basis": "Results show the TTM profit was a one-off licence payment (note section 2), and the stock returns to its 52-week low of 35.73 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: nobody knows whether the TTM profit recurs, and fair value is [data unavailable]. A lower price would not change the decision. Company-reported revenue split by product and licensing would.",
  "replaces": null,
  "replacement_reason": null
}
```
