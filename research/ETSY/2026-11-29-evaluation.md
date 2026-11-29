# Evaluation: Etsy, Inc. (ETSY) — 2026-11-29
## Bear case
Cash generation is weakening: FCF margin fell from 24.8% to 19.7% over the last 12 months and sits 6.6pp below its 2-year high, and operating margin slipped from 16.9% to 15.1% [Certain]. The ROIC rebound to 22.3% partly reflects the Depop sale and a smaller base, not a better business [Likely]. The DCF base of 33.98 and the reverse DCF (22.8% year-1 revenue growth implied) say the price already discounts far more than a Q4 GMS guide of mid single digits [Likely]. After a 46.8% 12-month run the stock is 12.0% above its 200-day average; if growth slows back, a de-rating is the obvious path [Likely]. Short interest of 29.32% (rising), beta 1.78, Altman Z 1.63, about $3.0 billion of convertibles [company-reported], AI-made listings and fraud as new risk factors, and a departing CFO add fragility [Certain].

## Bull case
A 71.4% gross-margin, two-sided marketplace is now a simpler pure-play after the Depop disposal [Certain]. Q3 showed a real turn: marketplace GMS rose 8.8%, revenue 10.9%, and active buyers grew, per the earnings call transcript [Likely]. On cash multiples it is cheap: P/FCF 11.6x near the bottom of its 5y range, EV/EBITDA 15.0x below its 5y minimum of 16.7x and 20% below peers, FCF yield 8.65% [Certain]. Shares fell 2.78% YoY with $398.0 million bought back in Q3 [company-reported], and the 12% staff cut should support margins as restructuring costs roll off [Likely]. Net debt / EBITDA improved to 1.51x [Certain]. The trend is healthy: above its 200-day average with the 50-day 14.9% above it [Certain].

## Decision
```json
{
  "ticker": "ETSY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating and FCF margin fell over the last 12 months while Q3 GMS rose 8.8% and revenue 10.9% with active buyers up (transcript /stocks/etsy/transcripts/726128-q3-2026/); the drop coincides with the Depop disposal and a Q3 restructuring (12% marketplace staff cut, 10-Q https://www.sec.gov/Archives/edgar/data/1370637/000137063726000092/etsy-20260930.htm), not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Growth fades back to low single digits (Q4 GMS guide mid single digit) while AI-made listings erode buyer trust, so the extended price de-rates and FCF margin keeps falling.",
    "veto": null
  },
  "thesis": "A cash-generative creative-goods marketplace whose buyer growth has turned, trading on low cash multiples but with falling FCF margin and a DCF that does not support the price.",
  "rationale": "Cheap on P/FCF and EV/EBITDA and the trend is working, but FCF margin is falling, the DCF and reverse DCF argue the price is full, short interest is high and the moat is only narrow. Good but not compelling: no position.",
  "price_at_decision": 79.49,
  "price_date": "2026-11-27",
  "research_note": "research/ETSY/2026-11-29.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 12%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12}},
    {"text": "FCF margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "Net debt / EBITDA (site definition, ratios page) rises above 3.0x"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 103.28, "basis": "GMS growth sustains near the Q3 8.8% pace (transcript) and the market pays the mechanical bull fair value of 103.28 [valuation file], still below the 5y median EV/Sales of 4.0x [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 80.0, "basis": "Mid-single-digit GMS per the Q4 guide (transcript) with EV/EBITDA holding near 15.0x [RA]; above the unreliable blended base of 53.97 because the EV/Revenue method at 93.94 and the 8.65% FCF yield [ST] support the current level."},
    "bear": {"probability": 0.3, "target_price_12m": 53.97, "basis": "Growth fades and FCF margin keeps falling from 19.7% [CF-T], so the price de-rates to the mechanical base fair value of 53.97 [valuation file], between the DCF base 33.98 and EV/Revenue bear 54.18."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: even full valuation points leave the scorecard short of conviction 4 because of the falling FCF margin, narrow moat and medium key risk, so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
