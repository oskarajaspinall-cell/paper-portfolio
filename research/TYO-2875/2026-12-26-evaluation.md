# Evaluation: Toyo Suisan Kaisha (TYO:2875) — 2026-12-26
## Bear case
Margins sit at a peak: operating margin 16.6% TTM against 8.2% in FY2022 and ROIC 24.4% against 11.4% [Certain]. Part of that lift is probably input costs and a weak yen flattering translated US (Maruchan) earnings, which can reverse [Likely]. The US revenue share is [data unavailable], so the foreign exposure can't be sized [Certain]. Cash conversion is uneven: FCF/NI fell to 61.7% in FY2026 before recovering to 86.1% TTM [Certain]. P/B (2.0x, 93% of its 5y range) and EV/Sales (1.5x, 82%) are near their highs, so the low P/E only holds if peak margins persist [Certain]. A giveback toward FY2023 margins would make the bear fair value of 8,283.82 JPY realistic [Likely]. ROIC was flat over the last year (+0.6pp) and below its 2-year high of 25.6%, so the improvement may be maturing [Certain]. Results are due 2027-01-29 [Certain].

## Bull case
A net-cash staple (net debt/EBITDA -2.22x, Altman Z 9.36, Piotroski F 7) with ROIC 24.4% trades at 14.4x P/E, 7% of its 5y range, and a peer median of 21.3x [Certain]. P/FCF of 16.3x is below its 5y minimum and the FCF yield is 6.12% [Certain]. The rolling year confirms the business is still working: operating margin +1.7pp, ROCE +1.8pp and FCF margin +5.4pp to 11.5% [Certain]. The reverse DCF prices only 1.5% year-one revenue growth, so holding margins is enough [Likely]. Shares outstanding fell 2.66% year on year, a modest buyback [Certain]. Beta of 0.25 and strong brand scale in instant noodles give durability [Likely]. Base fair value of 12,730.41 JPY sits above the 10,985.00 JPY close, and the price is above its 200-day average with RSI 44.5, not overextended [Certain].

## Decision
```json
{
  "ticker": "TYO:2875",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "No Python-listed decline: rolling 12 months ROIC +0.6pp (flat), operating margin +1.7pp and FCF margin +5.4pp, all at or near 2-year highs [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Margin normalisation: operating margin of 16.6% and ROIC of 24.4% sit about double FY2022 levels; an input-cost or yen reversal pulling them back toward the 13% / 18% triggers would break the cheap-P/E case. Country risk (US exposure, a rising US fed funds rate per the macro overlay) is not the key risk: the overlay judges it a developed-market, net yen-translation positive that does not move the odds.",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC Japanese noodle and food maker with still-rising rolling margins trades below its 5-year minimum P/FCF, low in its P/E range and well below peers, pricing little growth.",
  "rationale": "Nothing has changed since the HOLD at conviction 4 a week ago: quality is high and stable, the balance sheet is net cash, and the price sits below base fair value at a discount to peers. The main risk is peak margins, watched by the triggers. Keep the existing size.",
  "price_at_decision": 10985.0,
  "price_date": "2026-12-25",
  "research_note": "research/TYO-2875/2026-12-26.md",
  "triggers": [
    {"text": "TTM ROIC falls below 18%, giving up most of the rise from 11.4% in FY2022 to 24.4%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 18}},
    {"text": "TTM operating margin falls below 13%, a giveback toward FY2023-FY2024 levels.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 13}},
    {"text": "TTM gross margin falls below 28%, showing input-cost pressure the brand cannot pass on.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 28}},
    {"text": "Net debt/EBITDA rises above 0x on the ratios page, ending the net cash position."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 14000, "basis": "Margins hold and P/E moves toward its 5y median 17.1x [RA], consistent with the bull fair value of 14,211.42 JPY (DCF 14,673.34, P/E 13,287.57) [IS,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 12400, "basis": "Rolling margins stay near 16.6% [IS-T] and P/E re-rates partly toward its 5y median, just below the base fair value of 12,730.41 JPY [IS,RA] as the peak-margin doubt caps the multiple."},
    "bear": {"probability": 0.25, "target_price_12m": 8800, "basis": "Operating margin gives back toward FY2023's 9.2% [IS] as input costs or the yen reverse; between the DCF bear 7,100.62 and P/E bear 10,650.23 JPY, near the blended bear 8,283.82 [IS,RA]."}
  },
  "entry_price": 10820.85,
  "entry_basis": "valuation file: base 12,730.41 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
