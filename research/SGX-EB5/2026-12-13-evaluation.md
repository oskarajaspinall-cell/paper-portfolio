# Evaluation: First Resources Limited (SGX:EB5) — 2026-12-13
## Bear case
The share has fallen 45.4% in 3 months to 2.36 SGD, below its 200-day average by 30.6%, and nobody has explained why: the Q3 2026 release was not read and the macro overlay could not verify Indonesian levy, biodiesel or land-permit policy [Certain]. A fall this large in a stock with a 5y beta of 0.06 usually means stock-specific or country news, and the overlay names Indonesian policy as a plausible driver [Likely]. The multiples look cheap only on near-peak returns: ROIC 19.4% and operating margin 30.5% are cyclical, and FY2023 showed ROIC dropping to 11.0% [Certain]. Operating margin has already slipped over the last 12 months (32.0% to 30.5%) [Certain]. P/B 1.8x sits above its 5y maximum [Certain]. FCF conversion is erratic (16.3% in FY2025) and net debt/EBITDA rose to 1.10x from 0.08x [Certain]. With no computable fair value there is no independent anchor [Certain].
## Bull case
On TTM figures this is a high-return producer at a low price: P/E 6.4x sits at 17% of its 5y range and below the peer median of 9.5x; EV/EBITDA 5.2x is below the peer median of 8.6x; FCF yield 8.65% [Certain]. ROIC 19.4% and ROCE 23.5% are at their 2-year highs and rising over the last year [Certain]. The operating-margin slip is small and commodity-driven, not lost share [Likely]. FCF margin recovered to 12.5% from -1.8% a year earlier as plantation capex swung back [Certain]. The balance sheet is intact: net debt/EBITDA 1.10x, Altman Z 3.94, Piotroski F 7, share count stable [Certain]. If the fall reflects general risk-off and a commodity-price dip rather than a policy shock, the price already discounts a mid-cycle trough [Guessing].
## Decision
```json
{
  "ticker": "SGX:EB5",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin slipped to 30.5% from 32.0% over the last 12 months [IS-T] while ROIC rose to 19.4% and FCF margin recovered to 12.5% [RA-T, CF-T]; a small cyclical palm-oil price move with the balance sheet intact (net debt/EBITDA 1.10x, Altman Z 3.94 [ST]), not lost share.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "The unexplained 45.4% three-month fall [HI]: Indonesian country risk (export levies, biodiesel mandates, land permits) is the key risk because the overlay could verify neither policy, currency nor rates and names it the plausible driver (research/SGX-EB5/2026-12-13-macro.md); a policy shock would cap margins structurally.",
    "veto": null
  },
  "thesis": "A low-cost, high-return palm oil producer trading at a low P/E, but the cause of a 45.4% three-month collapse is unknown and returns are cyclical.",
  "rationale": "Quality and multiples are attractive, but returns are commodity-cyclical with no moat, there is no fair value anchor, and the steep fall is unexplained with unverified Indonesian policy risk. Conviction 3 from the scorecard is below the buy bar, so AVOID.",
  "price_at_decision": 2.36,
  "price_date": "2026-12-11",
  "research_note": "research/SGX-EB5/2026-12-13.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 12%, back toward the FY2023 trough", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Operating margin (TTM) falls below 22%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "FCF margin (TTM) turns negative again", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 0}},
    {"text": "Net debt/EBITDA rises above 2.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3.5, "basis": "The fall proves to be risk-off and a commodity dip; P/E re-rates toward the peer median 9.5x [P:SGX:E5H,P:KLSE:KLK] on TTM earnings with ROIC holding at 19.4% [RA-T]."},
    "base": {"probability": 0.45, "target_price_12m": 2.6, "basis": "P/E returns to its 5y median 7.1x [RA] on TTM earnings, with operating margin drifting from 30.5% as in the last year [IS-T]."},
    "bear": {"probability": 0.3, "target_price_12m": 1.6, "basis": "An Indonesian policy shock or cyclical downturn cuts earnings toward the FY2023 trough (ROIC 11.0%, operating margin 20.2% [RA,IS]) at the 5y-low P/E 5.3x [RA]; the overlay flags this as unverified (research/SGX-EB5/2026-12-13-macro.md)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the cause of the 45.4% fall and Indonesian policy risk are unverified and there is no computable fair value; a lower price would not change the decision until the cause is known.",
  "replaces": null,
  "replacement_reason": null
}
```
