# Evaluation: Koei Tecmo Holdings (TYO:3635) — 2026-12-26
## Bear case
The price has run ahead of the cash-flow model: the close of 2,126.00 sits above even the mechanical bull fair value (2,093.82) [Certain], and the reverse DCF needs 11.7% year-1 revenue growth from a hit-driven publisher [Likely]. After a 41.4% six-month rise, 26.1% above the 200-day and RSI 68.3 into Jan 25, 2027 results, any slip in the release slate risks a de-rating [Likely]. The Direction change lines show a sharp last-year recovery (operating margin 37.2% to 43.4%, FCF margin 7.7% to 42.7%), but margins already reverted once (FY2024 operating margin 33.7%) and ROCE remains below its 2-year high of 16.8%: release timing, not a structural break, drives the swings, yet they can recur [Likely]. Net margin of 50.8% above operating margin implies non-operating income flatters EPS, so P/E 14.8x overstates cheapness [Likely]. Shares rose 4.65% YoY, unexplained [Certain].
## Bull case
A net-cash (net debt/EBITDA -3.03x, Altman Z 6.72), high-return business: TTM ROIC 16.6% and operating margin 43.4%, both up over the last year [Certain]. Multiples sit low in their own 5y range (P/E at 19%, EV/EBITDA 22%, P/FCF 6%) and well below the Japanese gaming peer median on P/E and P/B [Certain]. FCF yield is 5.67% with TTM FCF/NI conversion back to 84.1% after a lumpy FY2026 [Certain]. Owned long-running franchises give a narrow but real edge [Guessing]. The uptrend (above the 200-day, beating SPY by 30.7pp over 3 months) says the business is working, and a weaker yen may help overseas translation (macro overlay, context only) [Likely]. Low beta 0.25 [Certain].
## Decision
```json
{
  "ticker": "TYO:3635",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-margin franchise publisher cheap on its own multiples, but priced above its cash-flow fair value after a strong run, with hit-driven margins that have reverted before.",
  "rationale": "Quality and balance sheet are strong and multiples sit low in their 5y range, but the price already exceeds the mechanical bull fair value and needs double-digit growth; the scorecard does not reach the buy bar. Good but not compelling: AVOID, watch the entry price.",
  "price_at_decision": 2126.00,
  "price_date": "2026-12-25",
  "research_note": "research/TYO-3635/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Over the last 1 and 3 years ROIC is flat (-0.5pp 3y, +4.3pp 1y), operating margin and FCF margin are rising [RA-T, IS-T, CF-T]; the 5y fiscal declines reflect the FY2024 and FY2026 release-timing dips, since recovered.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Hit-driven release slate: a weak title or delay could revert operating margin toward the FY2024 33.7% [IS] while the price, above its 200-day and its bull fair value, de-rates. Macro weight is context and the overlay records no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12% (ratios trailing page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 35%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 35}},
    {"text": "TTM FCF margin falls below 25%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Net cash is lost: net debt/EBITDA (site definition, ratios page) rises above 0x."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 2400, "basis": "P/E re-rates toward its 5y median 16.5x [RA] on TTM earnings as the margin recovery to 43.4% [IS-T] holds, between the EV/Revenue base and bull fair values."},
    "base": {"probability": 0.5, "target_price_12m": 2100, "basis": "Earnings hold and P/E stays near 14.8x [RA]; target sits between the DCF base 1,633.81 and EV/Revenue base 2,410.83 fair values, slightly above the blended base 1,892.82 because the multiple is already low in its 5y range."},
    "bear": {"probability": 0.25, "target_price_12m": 1550, "basis": "A weak release reverts operating margin toward FY2024's 33.7% [IS] and P/E falls to its 5y low 12.5x [RA], below the blended base fair value 1,892.82."}
  },
  "entry_price": 1608.90,
  "entry_basis": "valuation file: base 1,892.82 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
