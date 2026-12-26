# Evaluation: Höegh Autoliners ASA (OSL:HAUTO) — 2026-12-26
## Bear case
This is a cyclical earner past its peak, priced as if the peak lasts. Over the last 12 months ROIC fell from 30.3% to 20.4% and operating margin from 36.7% to 27.0%, well below the 2-year highs of 38.4% and 41.3% [Certain]. The Direction change comes from normalising RoRo rates, higher fuel costs and Middle East disruption, not from investment, and newbuild deliveries can loosen capacity further, so we judge the decline more structural (the cycle turning) than a one-off [Likely]. Every multiple sits above its own 5-year maximum: P/E 9.1x against a 4.2x max, P/B 2.3x against 1.6x [Certain]. FCF conversion is 56.6% against 96.3% in FY2023, and working-capital build cut the dividend [Likely]. No mechanical fair value can be computed, so the discount can't be shown [Certain]. Trend strength (+4.2% above the 200-day) gives no protection: if rates normalise, a de-rating toward historical multiples follows [Likely].
## Bull case
The balance sheet is sound: net debt/EBITDA 1.23x, Altman Z 3.16, Piotroski F 6 [Certain]. Returns remain high even off peak, with ROIC 20.4% and ROE 27.3% [Certain]. Chinese vehicle exports keep demand strong in a capacity-constrained RoRo market, and the Q3 call guided Q4 EBITDA above Q3 [Likely]. FCF margin is rising over the last year (12.4% to 13.9%) and the FCF yield is 5.98% [Certain]. On earnings the stock is in line with peers (P/E -8%, EV/EBITDA -3% vs the peer median) [Certain]. The price sits above a rising 200-day average with a 75.6% 12-month gain [Certain]. Contract renewals and a tight fleet support pricing into 2027 [Guessing].
## Decision
```json
{
  "ticker": "OSL:HAUTO",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 1,
  "thesis": "A sound-balance-sheet RoRo carrier whose returns are falling off a cyclical peak while every multiple sits above its 5-year maximum, so the price already assumes the upcycle lasts.",
  "rationale": "Returns and margins fell sharply over the last 12 months as the RoRo cycle normalises; valuation is above its own 5-year range on every multiple and no fair value is computable. A good balance sheet and peer-level P/E do not offset peak-cycle pricing. Not compelling; cash is acceptable.",
  "price_at_decision": 166.80,
  "price_date": "2026-12-23",
  "research_note": "research/OSL-HAUTO/2026-12-26.md",
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "ROIC 30.3% -> 20.4% and operating margin 36.7% -> 27.0% over 12 months [RA-T, IS-T]; the note ties earnings to tight capacity and disruption-driven rates that can reverse as newbuilds deliver (https://stockanalysis.com/quote/osl/HAUTO/transcripts/423284-q3-2026/), a cycle turn rather than a guided one-off.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "RoRo rates normalise as newbuild capacity arrives, taking earnings and the above-history multiples down together (a de-rating toward the 5-year median P/E of 3.6x [RA]). Country risk is not adverse in the overlay (USD reporter, context weight), so it is not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%, showing the cycle turn is deepening.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 20%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "Net debt/EBITDA rises above 2.5x as newbuild capex is debt-funded.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}},
    {"text": "FCF margin (TTM) falls below 8%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 190, "basis": "Q4 EBITDA above Q3 as guided on the Q3 call (https://stockanalysis.com/quote/osl/HAUTO/transcripts/423284-q3-2026/) and P/E moves to the 9.9x peer median [RA], retesting the 195.90 52-week high [HI]."},
    "base": {"probability": 0.45, "target_price_12m": 160, "basis": "Earnings ease further as ROIC keeps drifting off its 38.4% 2-year high [RA-T] while P/E holds near the current 9.1x, near the 160.04 200-day average [ST]; no mechanical fair value exists to anchor it [fact sheet]."},
    "bear": {"probability": 0.30, "target_price_12m": 100, "basis": "Rates normalise and EV/EBITDA de-rates from 8.0x toward its 4.2x 5y median [RA], near the 94.35 52-week low [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the only obstacle: returns are falling off a cyclical peak and no fair value is computable; a lower price would not change the decision until the earnings decline stabilises.",
  "replaces": null,
  "replacement_reason": null
}
```
