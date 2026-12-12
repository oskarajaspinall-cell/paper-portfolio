# Evaluation: Sankyo Co., Ltd. (TYO:6417) — 2026-12-12
## Bear case
Sankyo is a hit-title-driven pachinko machine maker, and the cycle has turned: TTM ROIC fell to 52.0% from 90.9% a year earlier and a 2-year high of 139.6%; operating margin is 31.7% vs 37.9%; ROCE 18.6% vs 28.7% [Certain]. The 5-year "rising" trend is a peak now normalising, and nothing in the inputs shows a new title cycle to reverse it [Likely]. The 38.1% six-month rally has pushed P/E (11.6x) and EV/EBITDA (4.6x) above their own 5-year maxima, so the stock is re-rated on falling earnings; if the next results (Feb 5, 2027) show further margin slippage, the multiple can de-rate back toward its 8.2x P/E median [Likely]. The mechanical fair value is flagged unreliable (methods disagree 2.7x); the EV/EBITDA method's base of 1,688.28 sits below the price [Certain]. Moat is thin: a competitor with a better game takes share [Likely].
## Bull case
The balance sheet is fortress-grade: net cash (net debt/EBITDA -3.50x), Altman Z 9.11 [Certain]. Cash generation is improving, not falling: TTM FCF margin 26.1% vs 17.5% a year earlier, FCF conversion 108.6%, and FCF yield 9.54% [Certain]. Shares fell 8.23% YoY, so the cash is returned [Certain]. Gross margin is steady at 58.5%, suggesting pricing is intact and the margin decline is volume/title timing, not price erosion [Likely]. The reverse DCF implies year-1 revenue shrinking -17.6%, so a sharp decline is already priced [Likely]. The trend is constructive: price above both its 50-day and 200-day averages, not overextended (+14.0% over the 200-day), RSI 55.7 [Certain]. A beta of 0.23 makes it a diversifier [Certain].
## Decision
```json
{
  "ticker": "TYO:6417",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC, ROCE and operating margin are falling off a title-cycle peak (ROIC 90.9% -> 52.0%, RA-T) while gross margin is steady at 58.5% [IS], FCF margin rose to 26.1% [CF-T] and net cash is intact (-3.50x, RA): a cyclical normalisation with the balance sheet intact, not lost pricing; no evidence of lost share in the inputs.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Earnings keep normalising toward a title-cycle trough while P/E and EV/EBITDA sit above their own 5-year max after the six-month rally, so a weak Feb 5, 2027 result de-rates the stock. Macro overlay is context-only (no adverse country risk).",
    "veto": null
  },
  "thesis": "A net-cash, high-FCF pachinko maker returning cash via buybacks, but on fading peak-cycle returns and a multiple already above its own history.",
  "rationale": "Cash generation, net cash and buybacks are real, but returns and margins are falling off a cycle peak, the moat is thin, multiples are above their 5-year maxima and the fair value is unreliable. Scorecard conviction 2, below the buy bar: AVOID.",
  "price_at_decision": 2216.5,
  "price_date": "2026-12-11",
  "research_note": "research/TYO-6417/2026-12-12.md",
  "triggers": [
    {"text": "TTM operating margin falls below 25% (title-cycle decline turning structural).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "TTM ROIC falls below 30%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "TTM FCF margin falls below 15%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "Net debt/EBITDA (site definition) rises above 0x, i.e. net cash is lost.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3005, "basis": "Margins stabilise near the steady 58.5% gross margin [IS] with FCF yield 9.54% [ST] and buybacks (-8.23% shares [ST]); value reaches the DCF bear case of 3,005.91 (fact sheet fair value), below the unreliable DCF base."},
    "base": {"probability": 0.45, "target_price_12m": 2250, "basis": "Earnings keep normalising (operating margin 31.7% vs 37.9% [IS-T]) offset by buybacks; P/E stays near today's 11.6x [RA], so the price holds around current levels, well below the mechanical base 3,652.22 flagged unreliable."},
    "bear": {"probability": 0.30, "target_price_12m": 1690, "basis": "Further margin slippage and a de-rating toward the 5y median multiples (P/E 8.2x, EV/EBITDA 2.8x [RA]); the EV/EBITDA method base 1,688.28 (fact sheet fair value)."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
