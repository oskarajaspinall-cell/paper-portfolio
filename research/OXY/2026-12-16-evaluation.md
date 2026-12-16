# Evaluation: Occidental Petroleum Corporation (OXY) — 2026-12-16

## Bear case
OXY is a price-taker with no structural moat [Likely]; its TTM recovery (ROIC 3.6% -> 9.9%, operating margin 16.9% -> 29.3%) is crude-driven, not self-help [Likely]. Q3 WTI already fell to $85.79 from $92.79 [company-reported] [Certain], so trailing EBITDA flatters and the EV/EBITDA-only fair value (NAV [data unavailable]) overstates value [Likely]. The Direction change on FCF margin (27.5% -> 22.3%, 8.0pp below its 2-year high) and FCF conversion falling to 67.7% show cash not following earnings [Certain]; it looks like a cyclical working-capital/price effect rather than lost share, but it is unexplained in the sources [Guessing]. On fiscal years ROIC fell from 26.1% (FY2022) to 4.3% (FY2025): through-cycle returns are below the cost of capital [Likely]. The price sits 16.5% below its 200-day average with 3-month momentum of -24.7% and no stock-specific cause found [Certain]; a falling price alone is not a reason to buy.

## Bull case
The balance sheet is repaired: net debt/EBITDA 0.59x vs 1.90x in FY2025, with about $10.4 billion of debt repaid in nine months [company-reported] and a tender offer upsized in December [Certain]. The stock is cheap on every lens: P/E 6.4x (9% of its 5y range), EV/EBITDA 3.8x below its 5y minimum, FCF yield 11.65%, and peer discounts of -50% on P/E and -30% on EV/EBITDA [Certain]. Q3 beat with production above guidance [Likely], so the fall has no thesis-breaking cause; even the mechanical bear fair value of 53.11 sits above the price [Certain]. Freed of debt, cash flow can move to shareholders, and beta 0.20 limits market drag [Likely]. If crude merely holds, the base fair value of 82.01 is reachable [Guessing].

## Decision
```json
{
  "ticker": "OXY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC fell over five fiscal years (26.1% FY2022 to 4.3% FY2025) with crude and is rising over the last 12 months (3.6% -> 9.9%) [RA-T]; the FCF margin dip (27.5% -> 22.3%) came with higher operating margins and a repaired balance sheet (0.59x net debt/EBITDA [RA]), a cyclical/cash-conversion effect, not lost share.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "A crude-price reversal: earnings sit near a cyclical high (Q3 WTI $85.79 vs $92.79 in Q2 [company-reported], sec.gov 10-Q), so EBITDA and the EV/EBITDA fair value would fall together. Macro overlay weight is context and records no adverse country risk.",
    "veto": null
  },
  "thesis": "A deleveraged, cheap oil producer whose value depends on crude holding near cyclical highs rather than on any durable competitive edge.",
  "rationale": "Cheap on multiples with a repaired balance sheet, but no moat, through-cycle ROIC below the cost of capital and earnings near a crude peak; the fall since October has no company-specific cause that makes it an overreaction. Good but not compelling: AVOID.",
  "price_at_decision": 47.85,
  "price_date": "2026-12-15",
  "research_note": "research/OXY/2026-12-16.md",
  "triggers": [
    {"text": "ROIC TTM falls below 6% (ratios page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 6}},
    {"text": "Net debt/EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}},
    {"text": "FCF margin TTM falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "Shares outstanding growth exceeds 3% year on year", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 82.01, "basis": "Crude holds and TTM EBITDA is sustained, so EV/EBITDA re-rates toward its 5y median of 6.2x [RA], matching the mechanical base fair value of 82.01 [fact sheet]."},
    "base": {"probability": 0.5, "target_price_12m": 53.11, "basis": "Crude eases from the Q3 level (WTI $85.79 [company-reported], sec.gov 10-Q), so trailing EBITDA flatters and the realistic value is the mechanical bear EV/EBITDA case of 53.11 rather than the base, which assumes peak EBITDA persists [fact sheet]."},
    "bear": {"probability": 0.25, "target_price_12m": 38.8, "basis": "Crude reverts and returns slide back toward FY2025 levels (ROIC 4.3% [RA]), taking the price back to its 52-week low of 38.80 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades below even its mechanical bear fair value; the obstacle is no moat, sub-par through-cycle returns and dependence on crude, which a lower price would not change."
}
```
