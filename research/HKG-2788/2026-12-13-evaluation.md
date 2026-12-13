# Evaluation: Chuangxin Industries Holdings Limited (HKG:2788) — 2026-12-13
## Bear case
A commodity smelter at a cycle high in margins, not a compounder [Likely]. Operating margin went from 13.6% (FY2022) to 30.1% TTM [IS]; smelters have no pricing power, so mean reversion is the base expectation [Likely]. P/E 4.9x matches peers while EV/EBITDA 4.7x and P/B 2.2x sit above the peer medians of 3.2x and 1.3x [RA]: no relative discount [Certain]. The reverse DCF implies -6.1% year-1 revenue growth: the market prices peak earnings [Likely]. The Direction change is real: ROIC fell from 23.7% to 20.7% and ROCE from 41.8% to 37.3% while margins rose, as the capital base outgrew profit, helped by 22.90% share dilution [ST] [Likely]. The price is 32.0% below its 200-day average [HI]; the trend is broken [Certain]. Insiders own 72.29%: a controlled company with related-party risk [Likely]. The fair value is flagged unreliable [Certain].
## Bull case
Integrated alumina-to-smelting with own power and coal trading may give a cost position the peers lack [Guessing]. Leverage has fallen from 5.08x to 1.62x net debt/EBITDA [BS,IS] and the Altman Z is 2.75 [ST], so the balance sheet can survive a downturn [Likely]. FCF yield is 19.89% and FCF margin 21.2% TTM with conversion of 109.2% [CF,ST], so at the current price two or three years of this cash would repay much of the market cap [Likely]. Margins are still rising over the last 12 months (operating margin +3.6pp, FCF margin +18.8pp) [IS-T,CF-T] [Certain]. If PRC capacity caps keep aluminum supply tight, the earnings could prove less cyclical than the price implies and the through-cycle DCF base of 27.49 HKD is above the price [Guessing]. CNY is steady per the macro overlay [Certain].
## Decision
```json
{
  "ticker": "HKG:2788",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags ROIC falling over the last year (23.7% -> 20.7% [RA-T]) while operating margin (+3.6pp [IS-T]) and FCF margin (+18.8pp [CF-T]) rose: the drop comes from a capital base enlarged by 22.90% share issuance [ST] and deleveraging, not lost share or a broken model. The bigger risk, a cyclical margin reversal, has not started yet.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Aluminum margins at a cycle high (operating margin 30.1% TTM vs 13.6% in FY2022 [IS]) revert as the commodity cycle turns; the market already prices peak earnings. PRC country risk is not the key risk: the macro overlay finds CNY steady and no verified adverse decree, so the cycle dominates; unverified capacity or power-tariff policy remains a secondary risk.",
    "veto": null
  },
  "thesis": "A low-multiple PRC aluminum smelter on cycle-high margins with no moat, a broken price trend and heavy dilution: cheap for a reason.",
  "rationale": "No moat, commodity margins at a cycle high, no discount to peers on EV/EBITDA or P/B, an unreliable fair value, a falling trend and 22.90% dilution. The scorecard does not reach the buy bar; a lower price would not fix a cyclical-peak earnings base, so no entry price.",
  "price_at_decision": 12.74,
  "price_date": "2026-12-11",
  "research_note": "research/HKG-2788/2026-12-13.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%: the cycle has turned against the returns.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 22%: margin mean reversion under way.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "Net debt / EBITDA rises above 3.0x: deleveraging reversed.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
    {"text": "FCF margin (TTM) falls below 5%: cash generation has collapsed.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 17.19, "basis": "Margins hold near 30.1% TTM [IS] and the stock re-tests its September swing high of 17.19 [HI]; well below the unreliable DCF base of 27.49 because the fact sheet flags it as unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 12.5, "basis": "Earnings ease from the cycle high while P/E stays near the 4.9x peer median [RA], consistent with the reverse DCF's -6.1% implied growth; the DCF base is set aside as flagged unreliable."},
    "bear": {"probability": 0.35, "target_price_12m": 7.5, "basis": "Operating margin reverts toward the 13.6% to 15.6% of FY2022-FY2023 [IS] at a similar multiple, between the DCF bear of 4.65 and the November low of 11.33 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: earnings are at a cycle high with no moat, so a lower price on the same peak earnings would not justify conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
