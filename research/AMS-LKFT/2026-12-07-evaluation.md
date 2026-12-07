# Evaluation: Lakefront Biotherapeutics (AMS:LKFT) — 2026-12-07
## Bear case
TTM ROIC of 28.0% and operating margin of 63.6% sit beside an FCF margin of -21.7% and FCF conversion of -25.3% [IS, CF]: profit is collaboration income, while cash still burns [Likely]. FY2021-24 were loss years, so there is no record of recurring returns [Certain]. ROIC is already 4.6pp below its 2-year high of 32.6%; that slippage reflects lumpy income, not a cyclical trough, and could deepen when the income stops [Likely]. P/E of 3.0x is below its 5y minimum because the earnings are likely non-recurring, not because the stock is cheap [Likely]. Fair value is [data unavailable] and FCF yield is -8.73%, so there is neither a measurable discount nor a cash yield [Certain]. The price is 36.9% above its 200-day average with RSI 81.7 into a binary ASH readout on December 12-15: an extended price that de-rates hard on any disappointing data [Likely].
## Bull case
The company is net cash (net debt/EBITDA -3.51x, Altman Z 18.57) and trades at P/B 0.7x against a peer median of 4.5x, so the market values the pipeline at little more than the balance sheet [Likely]. Gilead cost-sharing and €2.2bn of cash, per the Jefferies transcript headline, fund development without dilution; shares changed only 0.53% YoY while a second EUR 50M buyback started [Likely]. Gamgertamig Phase 1b data suggest remission retained after B-cell reconstitution, with ITP and wAIHA registrational studies planned for 2027 [Guessing]; success would re-rate book value toward the peer range [Guessing]. Beta of -0.04 makes it a diversifier [Certain]. Momentum is strong: +45.8% over 3 months and +51.2pp ahead of SPY [Certain].
## Decision
```json
{
  "ticker": "AMS:LKFT",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin are all rising over 1 and 3 years [RA-T, IS-T, CF-T]; ROIC sits 4.6pp below its 2-year high, which reflects lumpy collaboration income rather than a trend reversal.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Reported profit is collaboration income with negative FCF (FCF margin -21.7%); value hinges on binary gamgertamig trial outcomes (ASH data December 12-15, registrational studies in 2027) after a run that left the price 36.9% above its 200-day average. Country risk is not the key risk: the overlay finds no adverse country risk (Belgium, 0.5% premium).",
    "veto": {"code": "binary_event", "reason": "A clinical-stage biotech whose value rests on trial readouts (ASH poster December 12-15, registrational studies planned for 2027); the scorecard cannot see that binary outcome risk."}
  },
  "thesis": "A net-cash clinical-stage biotech whose reported profits are non-cash collaboration income, with value hinging on binary trial outcomes rather than a working business.",
  "rationale": "Not a good business that is working: TTM profits come with negative free cash flow, there is no moat or recurring revenue, fair value cannot be computed and the stock is extended into a binary data readout. The low P/B is a cash-backed floor, not a thesis. AVOID; no size.",
  "price_at_decision": 35.86,
  "price_date": "2026-12-04",
  "research_note": "research/AMS-LKFT/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 20%, showing the collaboration income was one-off.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin worsens below -50%, i.e. the cash burn accelerates.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": -50}},
    {"text": "Shares change YoY exceeds 3%, i.e. buybacks no longer offset dilution.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Gamgertamig registrational studies in ITP or wAIHA are delayed beyond 2027 or the ASH data disappoint, per a company release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 46.1, "basis": "Positive ASH data and registrational progress lift P/B to its 5y median of 0.9x [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 34.0, "basis": "P/B holds near today's 0.7x [RA] while cash burn (FCF margin -21.7% [CF]) slowly erodes book and the post-run extension (RSI 81.7 [ST]) cools."},
    "bear": {"probability": 0.30, "target_price_12m": 30.7, "basis": "Disappointing trial data send P/B back to its 5y low of 0.6x [RA], the net-cash balance sheet setting the floor."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: there is no recurring cash-generating business and value rests on binary trial outcomes, so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
