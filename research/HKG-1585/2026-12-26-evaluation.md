# Evaluation: Yadea Group Holdings Ltd. (HKG:1585) — 2026-12-26
## Bear case
Yadea sells consumer hardware at a 7.5% TTM operating margin, so returns swing hard: ROIC fell to 11.7% in FY2024, spiked to 51.2% in FY2025 and is 21.6% TTM, 29.6pp below that peak [Certain]. The FY2025 figure is a high-water mark, not a run-rate [Likely]. FCF margin halved over the last 12 months (13.6% to 6.6%) after a negative FY2024, so cash generation depends on working capital, not a steady engine [Certain]. A moat is unevidenced: no primary source on share, dealers or pricing was fetched [Certain], and the FY2024 trough shows rivals or regulation can compress returns quickly [Likely]. China is the dominant market [Likely]; an e-bike rule, subsidy change or price war would hit the whole business, and the overlay could verify neither policy nor regulation [Certain]. The price is below its 200-day average and down 21.4% over 12 months [Certain].
## Bull case
The balance sheet is net cash (net debt/EBITDA -3.34x), Piotroski 7 [Certain]. P/E 10.2x, EV/EBITDA 4.5x and P/B 2.4x all sit below their 5-year minimums, at a 9.48% FCF yield and well below peers [Certain]. The reverse DCF implies -11.7% year-1 revenue growth, pessimistic if sales merely hold [Likely]. Rolling ROIC (+3.5pp) and ROCE (+3.3pp) rose year on year and operating margin is flat, so the FCF dip looks like working-capital timing rather than lost economics [Likely]. Mechanical base fair value HKD 14.76 sits well above the price [Certain], and 3-month relative strength is +17.4pp vs SPY [Certain]. ROIC stayed above 11% even in the FY2024 trough, suggesting scale advantages in a fragmented market [Guessing].
## Decision
```json
{
 "ticker": "HKG:1585",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "thesis": "A net-cash electric two-wheeler leader with rising rolling ROIC trades below its own 5-year minimum P/E, EV/EBITDA and P/B at a 9.48% FCF yield, while the price implies a revenue fall the results do not show.",
 "rationale": "Scorecard conviction 4: high returns, net cash and a deep discount to its own history, held back by a high China regulation risk. Python sizes it. Cash is at the floor and it would breach the China/HK and Consumer Discretionary caps, so it names HKG:3998, the one holding whose sale clears both.",
 "price_at_decision": 9.46,
 "price_date": "2026-12-24",
 "research_note": "research/HKG-1585/2026-12-26.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Only the rolling FCF margin is falling (13.6% to 6.6%) [CF-T,IS-T], while rolling ROIC (+3.5pp) and ROCE (+3.3pp) rose and operating margin is flat [RA-T,IS-T], and FCF/NI is 96.3% TTM [CF,IS]: consistent with working-capital timing with the net-cash balance sheet intact, as after the FY2024 dip (note section 5).",
  "moat": "narrow",
  "key_risk": "high",
  "key_risk_text": "A Chinese e-bike regulation, subsidy withdrawal or price war that pushes margins back to the FY2024 trough (ROIC 11.7%, FCF margin -4.2%) [RA,CF]. This China country risk is the key risk: the overlay found the CNY stable but could not verify policy or regulation, and the thin margin leaves little buffer.",
  "veto": null
 },
 "triggers": [
  {
   "text": "TTM operating margin falls below 6.0%, back toward the FY2024 trough of 4.9%.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 6.0
   }
  },
  {
   "text": "TTM ROIC falls below 15%, showing returns reverting to the FY2024 level.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 15
   }
  },
  {
   "text": "TTM FCF margin falls below 4% on the trailing cash-flow page.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 4
   }
  },
  {
   "text": "Net debt/EBITDA (ratios page, debt less cash and short-term investments) turns positive, i.e. the net cash position is lost."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 14.6,
   "basis": "P/E returns to its 5y median 15.8x [RA] on TTM earnings as rolling ROIC keeps rising [RA-T], near the mechanical base fair value HKD 14.76."
  },
  "base": {
   "probability": 0.45,
   "target_price_12m": 11.0,
   "basis": "EV/EBITDA recovers only to its 5y minimum 5.7x [RA] on TTM EBITDA, as the FCF dip proves working-capital timing but returns stay volatile; below the mechanical base because of the unevidenced moat."
  },
  "bear": {
   "probability": 0.3,
   "target_price_12m": 7.0,
   "basis": "A regulation or price-war shock returns margins toward FY2024 (operating margin 4.9%, FCF margin -4.2%) [IS,CF] and the price revisits below its 52-week low of 7.67 [HI]; well above the mechanical bear of 1.57 given the net cash [BS]."
  }
 },
 "replaces": "HKG:3998",
 "replacement_reason": "Cash is at the floor and this BUY would breach the China/HK cap and the Consumer Discretionary sector cap; HKG:3998 is the only holding in both groups, so its sale is the only single swap that clears every limit. Python's swap test decides whether this idea's upside beats it by enough; if not, the idea waits in the funding queue.",
 "second_opinion": {
  "file": "research/HKG-1585/2026-12-26-evaluation-2.md",
  "conviction": 4
 }
}
```
