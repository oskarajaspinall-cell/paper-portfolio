# Evaluation: Dunelm Group plc (LON:DNLM) — 2026-12-20
## Bear case
Profits are going sideways while costs climb. ROIC fell 2.3pp in the last 12 months to 33.9% and sits 7.6pp below its 2-year high; ROCE is 9.6pp and FCF margin 4.5pp below their highs [Certain]. Operating margin slid from 13.8% to 12.3% over five years [Certain] on wage and cost inflation against low volume growth [Likely]. The new three-year plan raises capex and management expects roughly flat profit near term, so FCF should fall [Likely]. It is a single-market UK consumer business exposed to wage regulation and weather [Likely]. The moat is scale and own-brand in a fragmented market, not a barrier [Likely]. The stock is down 29.0% over 12 months and below its 50-day and 200-day averages: no trend support [Certain]. The mechanical fair value is flagged unreliable, so the discount is weaker evidence than it looks [Certain].

## Bull case
A very high-return retailer priced like a declining one. P/E is 10.2x, at 8% of its 5y range; EV/EBITDA 6.3x and P/FCF 6.6x are both below their 5-year minimums and well below the four UK peers [Certain]. FCF yield is 15.06% and FCF conversion 153.5% of net income [Certain]. The reverse DCF implies -27.1% year-1 revenue growth, while sales grew 3.1% last year and Q1 sales rose on a curtains and kitchenware rebound [Likely]. The decline is shallow and explained: operating margin is flat (-0.2pp) over the last 12 months and FCF margin rose 0.6pp, gross margin is at a 5-year high of 52.5% [Certain], and the dip in returns tracks a guided investment phase toward a 30% ROCE target, still far below today's 46.8% [Likely]. Net debt/EBITDA is a modest 1.42x lease-inclusive, the share count is shrinking and insiders own 18.83% [Certain].

## Decision
```json
{
  "ticker": "LON:DNLM",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and the 5y operating and FCF margins are falling, but over the last 12 months operating margin is flat (-0.2pp) and FCF margin rose (+0.6pp) [IS-T, CF-T]; gross margin is at a 5y high of 52.5% [IS]; the ROIC dip tracks a guided three-year investment plan with roughly flat near-term profit (https://www.reuters.com/business/retail-consumer/uk-retailer-dunelm-launches-new-growth-plan-trading-hit-by-unusually-hot-weather-2026-09-08/) and Q1 sales rose (https://www.reuters.com/business/retail-consumer/uk-retailer-dunelms-quarterly-sales-rise-demand-curtains-kitchenware-rebounds-2026-10-15/), with net debt/EBITDA a modest 1.42x [BS,IS].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "UK wage and cost inflation outpaces low volume growth while the investment plan lifts capex, so operating margin keeps sliding below 12.3% and FCF falls, turning a cheap multiple into a value trap. Macro overlay is context weight with no adverse country-risk finding, so country risk is not separately the key risk; the UK consumer exposure is captured here.",
    "veto": null
  },
  "thesis": "A high-ROIC UK homewares leader trades below its own 5-year minimum EV/EBITDA and P/FCF while the price implies a revenue collapse that growing sales do not show.",
  "rationale": "Scorecard conviction 4: top-tier returns, low leverage and multiples below their own 5-year floors, with the latest-year decline explained by a guided investment phase. A narrow moat and UK cost risk keep it at the standard size, set by Python. Cash is at the floor, so it is funded from BUD:RICHTER, already below the bar.",
  "price_at_decision": 785.50,
  "price_date": "2026-12-18",
  "research_note": "research/LON-DNLM/2026-12-20.md",
  "triggers": [
    {"text": "Gross margin (TTM) falls below 50%, showing own-brand pricing power eroding.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 50}},
    {"text": "ROIC (TTM) falls below 25%, showing the investment plan is destroying returns.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "FCF margin (TTM) falls below 10%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Operating margin (TTM) falls below 10.5%, showing cost inflation is structural.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 10.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 1090, "basis": "P/E returns to its 5y median 14.2x [RA] on TTM earnings as Q1's sales rebound holds; the DCF-driven blended fair value is flagged unreliable, so this uses the P/E multiple alone."},
    "base": {"probability": 0.50, "target_price_12m": 940, "basis": "EV/EBITDA re-rates from 6.3x back to its 5y minimum 7.4x [RA] on flat TTM EBITDA [IS], below the EV/EBITDA method's 1,077.92 because profits are guided flat during the investment plan."},
    "bear": {"probability": 0.25, "target_price_12m": 680, "basis": "Cost inflation and higher capex cut earnings and the P/E settles at its 5y minimum 9.8x [RA], taking the price below the 52-week low of 707.00 [HI]."}
  },
  "replaces": "BUD:RICHTER",
  "replacement_reason": "BUD:RICHTER was re-scored to conviction 3 on 2026-12-19 (a pending TRIM that executes as a SELL), so it is below the buy bar; DNLM is at conviction 4 and cash sits at the floor."
}
```
