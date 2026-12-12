# Evaluation: Tibet Rhodiola Pharmaceutical Holding Co. (SHA:600211) — 2026-12-12
## Bear case
The returns rest on a few China-only drugs, including a cardiovascular injectable, whose prices sit at the mercy of national procurement and regulators; the mix is undisclosed and the overlay could not verify any NHSA/NMPA action either way [Likely]. Operating margin is below its FY2023 peak of 33.1% and 2.6pp lower over three years; ROCE is 4.0pp under its 2-year high of 25.7%, so the 2023 step-up may already be past its best [Certain]. ROIC of 55.5% is inflated by a cash-heavy balance sheet [Likely]. With institutional ownership at 6.3% and insider data unavailable, the large net cash could leak into related-party deals or M&A [Guessing]. The price is below its 200-day average and down 10.4% over 12 months, so no trend support [Certain]. The DCF bear of 5.16 shows how fragile the model is to a margin reset [Certain].
## Bull case
A 93.3% gross margin held above 89% for five years, a 32.0% operating margin and a 35.1% FCF margin with 108.5% conversion point to real pricing power in niche Tibetan formulations [Likely]. The last 12 months are improving: ROIC +10.1pp, ROCE 18.1% to 21.7%, operating margin +2.5pp, FCF margin +1.0pp [Certain]. Net cash (net debt/EBITDA -2.38x), Altman Z 5.72 and a slightly shrinking share count [Certain]. The price is cheap on its own history and peers: P/E 12.2x near its 5y low, EV/EBITDA 9.2x and P/FCF 11.1x below their 5y minimums, an 8.97% FCF yield, and a steep discount to peers [Certain]. The reverse DCF implies -2.6% year-1 revenue growth even with a 3.5% country premium, so the price already assumes decline [Certain]. Base fair value 47.36 sits well above 37.68 [Certain].
## Decision
```json
{
  "ticker": "SHA:600211",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin is lower over 3 years only because FY2023 (33.1%) was a peak; the last 12 months rose +2.5pp to 32.0%, within 0.3pp of the 2-year high 32.3% [IS-T], and FCF margin and ROIC are rising [CF-T, RA-T]: a plateau after a step-up, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "China procurement or price-control action on its key injectable and proprietary medicines would compress the 93.3% gross margin; the product mix is undisclosed and no official source confirmed or ruled out a pending action (macro overlay: unverified). The overlay judges country risk not adverse (CNY stable, no verified PBoC change), so this sector-policy risk, not currency or rates, is the key risk.",
    "veto": null
  },
  "thesis": "A net-cash, very high-margin Chinese specialty drugmaker priced near its 5-year valuation lows, with the price implying revenue decline.",
  "rationale": "Scorecard total 9 gives conviction 4: top-tier quality, an improving last year, net cash and a price near 5-year valuation lows with the reverse DCF implying decline. Policy pricing is the risk, held at medium. Python sizes it; China/HK exposure and cash are full, so it must replace a China/HK holding.",
  "price_at_decision": 37.68,
  "price_date": "2026-12-11",
  "research_note": "research/SHA-600211/2026-12-12.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 26%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 26}},
    {"text": "ROIC (TTM) falls below 35%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 35}},
    {"text": "FCF margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Net cash exhausted: net debt/EBITDA (ratios page) rises above 0x, or a related-party acquisition uses a material share of the cash"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 60.98, "basis": "Margins hold at TTM levels and the market re-rates toward peers; matches the mechanical bull fair value 60.98 [fact sheet fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 46.53, "basis": "Earnings steady and P/E drifts back toward its 5y median 15.1x [RA]; the P/E method base 46.53, close to the blended base 47.36 [fact sheet fair value]."},
    "bear": {"probability": 0.25, "target_price_12m": 30.0, "basis": "A procurement price cut pushes operating margin back toward the FY2021 26.8% [IS] while P/E stays near its 5y low 11.3x [RA]; set above the DCF bear 5.16, which assumes a collapse the net cash (net debt/EBITDA -2.38x [BS]) makes unlikely within 12 months."}
  },
  "replaces": "HKG:3998",
  "replacement_reason": "The China/HK group is at its 25% cap and cash is near the floor, so only selling a China/HK holding makes room; this is the larger HKD position held over 30 days, and this idea offers net cash, a low beta of 0.24 and a price below its own 5-year valuation minimums. The swap guards should confirm it is clearly better."
}
```
