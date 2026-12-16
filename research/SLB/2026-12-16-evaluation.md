# Evaluation: SLB N.V. (SLB) — 2026-12-16
## Bear case
Returns are rolling over: over the last 12 months ROIC fell from 13.6% to 11.3% and operating margin from 16.3% to 13.8%, against 5-year rises [Certain]. That is the Direction change the fact sheet flags. The 10-Q blames Middle East disruption and pricing headwinds in select markets, with Well Construction margin down 346 bps [company-reported] [Certain]. Pricing pressure may mean the upstream cycle is turning, not a one-off [Likely]. The stock is cheap on cash multiples (P/FCF at 6% of its 5y range), but P/E of 20.4x sits at 81% of its range and 23% above peers on depressed earnings [Certain]. Shares rose 6.38% after ChampionX, so per-share returns are diluted [Certain]. The note confirms no cause for the fall beyond the region and sector sentiment [Guessing]. The mechanical bear fair value of 21.98 shows how wide the cyclical range is [Certain].

## Bull case
The decline looks cyclical and partly regional rather than structural. Q3 revenue rose 5% sequentially and Middle East revenue 13% [company-reported], so the trough may already be behind it [Likely]. Cash held up: FCF margin is 11.1%, above a year ago, FCF conversion is 132.5%, and net debt/EBITDA is a modest 1.25x [Certain]. The fall left EV/EBITDA at 9.6x (27% of its 5y range), EV/Sales and P/B near their lows, a 6.65% FCF yield, and a reverse DCF implying only 2.7% year-1 revenue growth [Certain]. Base fair value is 50.00 [Certain]. Recent awards (Chevron in Venezuela, Exxon in Guyana, Petrobras, Vår Energi) show international and offshore share holding up [Likely]. Scale and technology give SLB a narrow moat [Likely].

## Decision
```json
{
  "ticker": "SLB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 10-Q (https://www.sec.gov/Archives/edgar/data/87347/000119312526435577/slb-20260930.htm) attributes the ROIC and operating-margin fall to Middle East conflict disruption and pricing headwinds in select markets. Q3 recovered sequentially (Middle East up 13% [company-reported]), FCF margin is above a year ago [CF-T] and net debt/EBITDA is 1.25x [RA]: a cyclical/regional trough with the balance sheet intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "The pricing headwinds spread as oil-company capex turns down, so the margin fall extends instead of reversing. The overlay's Middle East country risk is conflict disruption, not a currency slide, rate rise or government action, and it is part of this same risk: the overlay says it does not change the odds (research/SLB/2026-12-16-macro.md).",
    "veto": null
  },
  "thesis": "A global oilfield-services leader with intact cash generation and modest leverage trades near the bottom of its own cash-multiple ranges while earnings are depressed by Middle East disruption and pricing pressure.",
  "rationale": "Python scorecard sets the conviction. Cash multiples are cheap and the balance sheet is sound, but returns and margins are still falling on pricing pressure that may be cyclical rather than regional, and P/E is high on depressed earnings. Without evidence the margin decline has stopped, it is good but not compelling.",
  "price_at_decision": 41.79,
  "price_date": "2026-12-15",
  "research_note": "research/SLB/2026-12-16.md",
  "triggers": [
    {"text": "TTM ROIC falls below 9%, showing the decline is more than a regional trough.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 9}},
    {"text": "TTM operating margin falls below 11.5%, showing pricing pressure is spreading.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 11.5}},
    {"text": "TTM FCF margin falls below 8%, losing the cash-generation leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA (ratios page) rises above 2.0x, e.g. a debt-funded deal into a downturn."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 60.46, "basis": "Middle East recovery seen in Q3 [company-reported] restores margins and the stock re-tests its 6-month high of 60.46 [HI], still below the bull fair value of 71.25."},
    "base": {"probability": 0.5, "target_price_12m": 50.0, "basis": "Margins stabilise and EV/EBITDA recovers toward its 5y median of 11.6x [RA], in line with the base fair value of 50.00 (EV/EBITDA method 50.86) [IS,RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 31.84, "basis": "Pricing headwinds deepen into an upstream capex downturn and EV/EBITDA falls to the bear multiple, the EV/EBITDA bear value of 31.84 [RA]; the DCF bear of 17.05 is set aside as it extrapolates trough margins."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard is three points short of the buy line and a deeper discount can add at most two valuation points, so no lower price reaches conviction 4 while ROIC and operating margin are still falling. Evidence that the margin decline has stopped in the next results is what would change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
