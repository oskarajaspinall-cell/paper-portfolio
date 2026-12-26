# Evaluation: Zhejiang Jingxin Pharmaceutical (SHE:002020) — 2026-12-26
## Bear case
Gross margin has fallen every fiscal year, from 55.4% in FY2021 to 49.3% in FY2025 (49.9% TTM) [IS] [Certain]: the generic/API pricing pressure that competitors and procurement keep pushing down [Likely]. Operating-margin gains while gross margin shrinks rest on cost control, which has a limit [Likely]. ROIC fell from 19.7% to 13.0% over five fiscal years [RA]; the last-12-month rebound to 15.2% [RA-T] may be a one-year cost and working-capital swing, not a reset of returns [Guessing]. FCF conversion of 103.9% TTM is above anything in its five-year history, so part of the cash surge may reverse [Likely]. The stock is down 42.5% in 12 months with no verified cause [ST] [Certain], trades 12.5% below its 200-day average, and the mechanical base fair value of 11.97 is only 3.7% above the price, with a bear DCF far below it [Certain]. Drug-pricing policy is unverified this week (macro overlay) [Certain].

## Bull case
The business is improving on every trailing measure: operating margin 20.4% TTM vs 17.9% a year earlier, FCF margin 18.2% vs 12.5%, ROIC 15.2% vs 11.9% [IS-T, CF-T, RA-T] [Certain]. It is net cash (net debt/EBITDA -1.71x), Altman Z 5.57, Piotroski F 7 [ST] [Certain], and the share count fell 1.86% YoY [Certain]. On its own history it is cheap: P/E 13.3x is below its 5y minimum of 13.4x, EV/EBITDA 6.9x against a 5y median of 11.7x, P/FCF 12.7x against 28.8x, FCF yield 7.85% [RA, ST] [Certain]. The reverse DCF implies only 4.3% year-1 revenue growth [Certain], so expectations are low after the 42.5% fall [Likely]. Insiders own 27.09%, aligning management [Likely]. A P/E back toward its 5y median would re-rate the shares without any growth [Guessing].

## Decision
```json
{
  "ticker": "SHE:002020",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash Chinese generics/API maker with improving trailing margins and cash conversion, cheap on its own multiples but only fairly priced on DCF, with no moat against continuing gross-margin erosion.",
  "rationale": "Quality and balance sheet score well and the trailing trend is improving, but the value blend gives little upside, the price is below its 200-day average (no trend strength) and gross margin keeps eroding with no moat. Good but not compelling: AVOID; cash is acceptable.",
  "price_at_decision": 11.55,
  "price_date": "2026-12-25",
  "research_note": "research/SHE-002020/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC 11.9% -> 15.2%, operating margin 17.9% -> 20.4%, FCF margin 12.5% -> 18.2% over the last 12 months [RA-T, IS-T, CF-T]. The 5-year ROIC fall (19.7% -> 13.0%) has reversed in the last year.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Further price cuts in Chinese generic/API procurement extending the gross-margin slide (55.4% FY2021 to 49.9% TTM) faster than cost savings can offset. Country risk is not adverse per the macro overlay (yuan stable, no rate change); the pricing policy itself is the key risk and is unverified this week.",
    "veto": null
  },
  "triggers": [
    {"text": "Gross margin (TTM) falls below 46%: generic/API pricing erosion accelerating.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 46}},
    {"text": "ROIC (TTM) falls back below 11%: the return recovery reverses.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 11}},
    {"text": "FCF margin (TTM) falls below 8%: the cash-conversion gain was a one-off.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Operating margin (TTM) falls below 15%: cost control no longer offsets price pressure.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 13.78, "basis": "Trailing margin and FCF gains hold and the P/E re-rates toward its 5y median of 15.8x [RA], matching the P/E method's base value of 13.78 in the fair-value table."},
    "base": {"probability": 0.5, "target_price_12m": 11.97, "basis": "Margins hold near TTM but gross-margin erosion continues, so the stock trades at the mechanical base fair value of 11.97 (DCF 67% + P/E 33%) from the fact sheet."},
    "bear": {"probability": 0.25, "target_price_12m": 10.5, "basis": "Procurement price cuts push gross margin lower and the FCF surge reverses (conversion 103.9% TTM vs 76.3% FY2025 [CF,IS]); the stock revisits its 52-week low of 10.50 [HI], above the DCF bear because the net-cash balance sheet and 7.85% FCF yield [ST] limit the downside."}
  },
  "entry_price": 10.17,
  "entry_basis": "valuation file: base 11.97 x 0.85; at that price the discount to fair value would supply the valuation points this evidence lacks today.",
  "replaces": null,
  "replacement_reason": null
}
```
