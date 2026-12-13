# Evaluation: Gentex Corporation (GNTX) — 2026-12-13
## Bear case
The core mirror franchise is shrinking, not pausing: Q3 automotive sales fell on China and a lost Volkswagen program, and mirror unit shipments fell 15% [company-reported] [Likely]. ROIC has slid from 22.3% in FY2021 to 17.6% TTM and operating margin from 23.7% to 18.8%, 2.5pp below its 2-year high; FCF margin fell 2.2pp in the last 12 months [Certain]. Precious-metal and DRAM cost inflation squeeze gross margin [company-reported] [Likely]. Q3 missed and FY26 revenue guidance was narrowed [Likely]. Growth is migrating to lower-moat lines (VOXX audio, helmets) [Guessing]. The loan-book allowance rose to $20.0m with a $4.7m investment impairment [company-reported] [Certain]. Short interest is 9.67% and rising [Certain]. The price is 10.7% below its 200-day average with negative 6- and 12-month momentum, so cheap can stay cheap until earnings stabilise; results on Jan 29, 2027 are the next test [Likely].
## Bull case
The price already discounts decline: the reverse DCF implies revenue falling 7.3% in year 1, while management still guides revenue growth next year from new technology and content [Likely]. Every multiple sits below its 5y minimum (P/E 10.8x, P/FCF 9.2x) and FCF yield is 10.91% [Certain]. Returns remain good: ROIC 17.6%, flat over the last year, ROCE up 0.9pp, FCF conversion 113.3% [Certain]. Balance sheet is net cash (net debt/EBITDA -0.23x), Altman Z 9.13 [Certain]. Shares fell 5.04% YoY, with $270.2m bought back in nine months [company-reported], accretive at these multiples [Likely]. Mechanical base fair value is 35.17 and the bear only 18.95, an asymmetric skew [Certain]. Margin pressure is largely input costs and weak operating leverage on a light-vehicle production dip, which reverse with volume [Likely]. New lines (dimmable visor, in-cabin sensing, aerospace, a 2029 OEM award) diversify the base [Likely].
## Decision
```json
{
 "ticker": "GNTX",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "thesis": "A net-cash, high-FCF auto-electronics leader with ROIC still in the high teens trades below its 5y minimum on every multiple, pricing a revenue decline that its guidance for growth does not show.",
 "rationale": "Scorecard conviction 4: top quality level, net cash and a deep discount to fair value and own history outweigh a medium risk of structural mirror share loss. Cash is near the floor, so the buy replaces conviction-3 ZTS; Python sizes the position.",
 "price_at_decision": 20.06,
 "price_date": "2026-12-11",
 "research_note": "research/GNTX/2026-12-13.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC is flat over the last 12 months (17.6% vs 17.5%) and ROCE rose 0.9pp [RA-T]; the margin squeeze is attributed to precious-metal costs, DRAM inflation and weak operating leverage on lower light-vehicle production, with the balance sheet net cash and growth guided for next year (Q3 10-Q https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm; Q3 call /stocks/gntx/transcripts/715210-q3-2026/ [OV]). The lost Volkswagen program is a real but partial share loss.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Structural share loss in auto-dimming mirrors (China, the lost Volkswagen program, mirror units down 15% [company-reported]) that keeps margins falling rather than recovering with volume; next tested at the Jan 29, 2027 results. Macro is context only; no adverse country risk is recorded in the overlay.",
  "veto": null
 },
 "triggers": [
  {
   "text": "ROIC (TTM) falls below 15%",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 15
   }
  },
  {
   "text": "Operating margin (TTM) falls below 17%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 17
   }
  },
  {
   "text": "FCF margin (TTM) falls below 14%",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 14
   }
  },
  {
   "text": "Gross margin (TTM) falls below 31%",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 31
   }
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 35.17,
   "basis": "Margins stabilise with volume and FY27 growth guidance is met, so the price re-rates to the mechanical base fair value of 35.17 [IS,BS,CF,RA,ST,HI]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 26.0,
   "basis": "Earnings hold near TTM and P/E recovers partly toward, but stays below, its 5y minimum of 13.4x [RA]; below the mechanical base because that DCF assumes margins hold while mirror units are falling [company-reported, 10-Q]."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 16.36,
   "basis": "Mirror share loss continues and margins keep sliding, valuing the stock at the DCF bear of 16.36 [IS,BS,CF,RA,ST]."
  }
 },
 "replaces": "ZTS",
 "replacement_reason": "Cash is near the floor, so the buy needs a funding sale. ZTS is a conviction-3 holding whose own thesis concedes uncertain upside from companion-animal competition; GNTX scores conviction 4 with net cash, ROIC in the high teens and every multiple below its 5y minimum.",
 "second_opinion": {
  "file": "research/GNTX/2026-12-13-evaluation-2.md",
  "conviction": 4
 }
}
```
