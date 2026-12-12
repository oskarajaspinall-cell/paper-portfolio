# Evaluation: Tibet Rhodiola Pharmaceutical Holding Co. (SHA:600211) — 2026-12-12
## Bear case
The returns may not be durable. ROIC of 55.5% is flattered by a cash-heavy balance sheet, and the margin step-up dates only from FY2023; ROCE is 4.0pp below its 2-year high, and operating margin is down 2.6pp over three years [Certain]. The moat (proprietary Tibetan formulations, the brain natriuretic peptide injectable) is unconfirmed, and no product mix is disclosed, so one injectable exposed to China's volume-based procurement or NHSA price cuts could carry a large share of profit [Guessing]. The price already implies -2.6% revenue growth, which suggests the market expects exactly this fade [Likely]. Governance is opaque: institutional ownership is 6.3%, insider ownership is unknown, and large net cash invites related-party deals [Likely]. The DCF bear value of 5.16 shows how sensitive value is to the margin assumption [Certain]. The price sits 3.3% below its 200-day average with a -10.4% 12-month change, so trend gives no support [Certain].
## Bull case
This is a net-cash business (net debt/EBITDA -2.38x) with a 93.3% gross margin, a 32.0% operating margin and a 35.1% FCF margin; FCF conversion of 108.5% shows the earnings are real cash [Certain]. The last 12 months improved on every measure: ROIC +10.1pp, operating margin +2.5pp, and ROCE back up from 18.1% to 21.7%. The 5-year ROCE decline is a dip from the FY2023 peak that is now reversing, not an erosion [Certain]. Valuation sits at the floor of its own history: EV/EBITDA 9.2x and P/FCF 11.1x are below their 5y minimums, P/E is 12.2x against a 15.1x median, and the FCF yield is 8.97% [Certain]. It also trades at a deep discount to China pharma peers [Certain]. Base fair value of 47.36 sits above the price even with the 3.5% country premium [Certain]. With a beta of 0.24 and a slight net buyback, it is a low-risk compounder if margins hold [Likely].
## Decision
```json
{
 "ticker": "SHA:600211",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Operating margin is below its FY2023 / 2024 highs over three years, but the last 12 months rose on every measure (operating margin 29.6% -> 32.0%, ROCE 18.1% -> 21.7%, ROIC +10.1pp) with net cash intact [IS-T, RA-T].",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "China procurement or price-cap action on an undisclosed key product (the BNP injectable) compressing the 32.0% operating margin. Country risk is adverse only in this policy sense; the overlay found CNY stable and no verified regulatory event, so this policy risk is the key risk, not currency or rates.",
  "veto": null
 },
 "thesis": "A net-cash, 93% gross-margin Chinese specialty drugmaker trades below its own 5-year EV/EBITDA and P/FCF floors while its rolling returns and margins are rising again.",
 "rationale": "Scorecard conviction 4: top quality, net cash, rolling direction up and a real discount to fair value and own history. China/HK exposure is at its 25% cap and cash is near the floor, so the buy swaps out the same-country, same-sector SHA:603939, keeping both caps neutral; Python sizes the position.",
 "price_at_decision": 37.68,
 "price_date": "2026-12-11",
 "research_note": "research/SHA-600211/2026-12-12.md",
 "triggers": [
  {
   "text": "Operating margin (TTM) falls below 26%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 26
   }
  },
  {
   "text": "ROIC (TTM) falls below 35%",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 35
   }
  },
  {
   "text": "FCF margin (TTM) falls below 25%",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 25
   }
  },
  {
   "text": "Net cash exhausted: net debt / EBITDA rises above 0x on the ratios page"
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 60.98,
   "basis": "Margins hold and the P/E re-rates towards the bull fair value of 60.98 [IS,RA], helped by a 35.1% FCF margin and net cash [CF,BS]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 46.53,
   "basis": "P/E returns towards its 5y median of 15.1x on TTM earnings, matching the P/E-method base of 46.53 [RA]; close to the blended base of 47.36."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 30.0,
   "basis": "Procurement or price pressure fades the margin step-up, which the reverse DCF's -2.6% growth only partly prices; below the P/E-method bear of 34.88 [RA] for a further de-rating, but well above the DCF bear of 5.16 because net cash floors value."
  }
 },
 "replaces": "SHA:603939",
 "replacement_reason": "The China/HK group is at its 25% cap and cash is near the floor. SHA:603939 is the only holding whose sale frees both China/HK and Healthcare room. SHA:600211 has much higher ROIC, net cash and multiples below its own 5-year floors, while 603939's own thesis concedes regulation caps its margins and peers are cheaper.",
 "second_opinion": {
  "file": "research/SHA-600211/2026-12-12-evaluation-2.md",
  "conviction": 4
 }
}
```
