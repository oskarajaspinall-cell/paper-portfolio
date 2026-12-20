# Evaluation: Dunelm Group plc (DNLM) — 2026-12-20
## Bear case
Returns are drifting down, not bouncing: ROIC fell 2.3pp in the last 12 months to 33.9%, 7.6pp below its 2-year high; ROCE is 9.6pp and FCF margin 4.5pp below their highs [Certain]. Operating margin slipped from 13.8% to 12.3% over five years as wage and cost inflation outran low volume growth [Certain], a feature of UK retail rather than a one-off [Likely]. The new three-year plan raises capex and management guides profit roughly flat near term, so the 15.06% FCF yield overstates the run-rate [Likely]. All sales sit in one market exposed to the UK consumer, weather and wage regulation [Likely]. The moat is scale and own-brand in a fragmented market, which rivals can contest [Likely]. The stock is below its 50- and 200-day averages with no trend support, and the cheap multiples may be a value trap if earnings stay flat [Likely].

## Bull case
This is a high-return retailer at a trough multiple: ROIC 33.9% and ROCE 46.8% with gross margin rising to 52.5% [Certain]. EV/EBITDA of 6.3x and P/FCF of 6.6x sit below their own 5-year minimums, and P/E of 10.2x is at 8% of its range and well below the UK peer median of 18.2x [Certain]. The reverse DCF implies -27.1% year-1 revenue while sales are still growing and Q1 sales rose [Likely]. The decline is margin investment and cost inflation with the balance sheet intact (net debt/EBITDA 1.42x, Altman Z 5.59), and the rolling FCF margin is flat to up over the last year [Certain]. Cash conversion of 153.5% funds ordinary and special dividends, and insiders own 18.83% [Certain]. RSI of 27.3 after a 29.0% fall shows washed-out sentiment; a modest re-rating toward the 5-year median P/E of 14.2x on flat earnings is a large gain [Likely].

## Decision
```json
{
 "ticker": "LON:DNLM",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC and operating margin are slipping on cost inflation and a new three-year investment plan that management says holds profit roughly flat near term (https://www.reuters.com/business/retail-consumer/uk-retailer-dunelm-launches-new-growth-plan-trading-hit-by-unusually-hot-weather-2026-09-08/); gross margin is still rising to 52.5% [IS], rolling FCF margin is flat at 13.1% [CF-T], Q1 sales rose (https://www.reuters.com/business/retail-consumer/uk-retailer-dunelms-quarterly-sales-rise-demand-curtains-kitchenware-rebounds-2026-10-15/) and net debt/EBITDA is 1.42x [RA]: investment and cost pressure, not lost share.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "UK wage and cost inflation keeps outrunning sales growth while the investment plan lifts capex, so margins and FCF keep sliding and the low multiple proves a value trap. The macro overlay is context weight with no adverse country-risk finding.",
  "veto": null
 },
 "thesis": "A high-return UK homewares leader trades below its own 5-year minimum EV/EBITDA and P/FCF while the price implies a revenue collapse its growing sales do not show, with the return slippage explained by a margin-investment phase.",
 "rationale": "Scorecard conviction 4: very high returns, a sound balance sheet and multiples below their own 5-year floors, with the ROIC slip explained by investment and cost inflation. Margin risk and an unreliable fair value keep it at the standard size, set by Python. Cash is at the floor, so it replaces BUD:RICHTER, a conviction-3 holding.",
 "price_at_decision": 785.5,
 "price_date": "2026-12-18",
 "research_note": "research/LON-DNLM/2026-12-20.md",
 "triggers": [
  {
   "text": "TTM gross margin falls below 50%, showing own-brand pricing power is eroding.",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 50
   }
  },
  {
   "text": "TTM ROIC falls below 25%, showing the return decline is structural rather than an investment phase.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 25
   }
  },
  {
   "text": "TTM FCF margin falls below 10%, showing the cash engine is breaking.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 10
   }
  },
  {
   "text": "TTM operating margin falls below 10.5%, showing cost inflation is overwhelming the cost-saving plan.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 10.5
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 1098.83,
   "basis": "Sales growth resumes under the plan and EV/EBITDA re-rates to the second method's bull value of 1,098.83 GBX [IS,RA], still below the 5y median 10.0x; the DCF blend is ignored as unreliable."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 950,
   "basis": "Profit stays flat as guided (Reuters 2026-09-08) and P/E re-rates partway from 10.2x toward its 5y median 14.2x [RA], below the EV/EBITDA method base of 1,077.92 GBX because returns are still falling."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 700,
   "basis": "Cost inflation and higher capex cut earnings and FCF further [Bear case], with P/E held near its 5y minimum 9.8x [RA] on lower earnings, close to the EV/EBITDA method bear of 749.75 GBX."
  }
 },
 "replaces": "BUD:RICHTER",
 "replacement_reason": "BUD:RICHTER was re-scored at conviction 3 on 2026-12-19 (below the buy bar, TRIM pending, executed as a sale); DNLM is at conviction 4 with a larger discount to its own valuation history, and cash is at the floor.",
 "second_opinion": {
  "file": "research/LON-DNLM/2026-12-20-evaluation-2.md",
  "conviction": 4
 }
}
```
