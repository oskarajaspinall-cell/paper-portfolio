# Evaluation: TORM plc (CPH:TRMD.A) — 2026-12-07
## Bear case
TORM is a price-taker in a commodity freight market: returns swing with product-tanker rates, from ROIC 0.3% (FY2021) to 28.3% (FY2022) and back to 10.8% (FY2025) [Certain]. TTM ROIC 26.0% and operating margin 41.1% are near the cycle high, so a P/E of 5.2x flatters peak earnings [Likely]. On cash it is not cheap: P/FCF 11.9x sits above its 5y max of 10.6x and 46% above peers; P/B is at 98% of its range [Certain]. FCF margin fell from 19.1% to 17.1% over the last year, 7.5pp below its 2-year high, as fleet-renewal capex absorbs cash: investment, not lost share, but it thins payout cover (FCF conversion 43.8%) [Likely]. The price is 17.2% above its 200-day after a +81.3% year, so it risks a sharp de-rating once rates roll over [Likely]. Hafnia's stake distribution creates an overhang [Certain]. The DCF fair value is unreliable [Certain].
## Bull case
Q3 results beat a year earlier and lifted 2026 guidance floors, with strong Q4 coverage already booked (https://www.nasdaq.com/articles/torm-plc-reports-q3-2026-financial-results-declares-usd-135-dividend-and-raises-2026) [Likely]. The balance sheet is strong: net debt/EBITDA 0.66x, Altman Z 3.47, Piotroski 7 [Certain]. EV/EBITDA 4.4x sits at 14% of its 5y range and 19% below peers [Certain]; FCF yield 8.53% plus a USD 1.35 quarterly dividend returns cash fast [Likely]. The reverse DCF already prices a -5.8% revenue decline, so the market expects normalisation [Certain]. The chair bought shares on 30 November, and Hafnia's exit and rejected combination proposals keep bid optionality alive [Likely]. The trend is intact: +31.4% over 6 months, relative strength vs SPY +74.9pp over 12 months [Certain].
## Decision
```json
{
  "ticker": "CPH:TRMD.A",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year declines in ROIC, operating margin and FCF margin come from the FY2022-23 rate peak; TTM ROIC 26.0% and operating margin 41.1% rebounded over the last year [RA-T, IS-T]. The 1-year FCF margin dip (19.1% to 17.1%) reflects fleet-renewal capex with net debt/EBITDA 0.66x [CF-T, ST] and Q3 guidance raised (https://www.nasdaq.com/articles/torm-plc-reports-q3-2026-financial-results-declares-usd-135-dividend-and-raises-2026): cyclical and investment-driven, not lost share.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Product-tanker rates normalise from near-cycle-high levels, cutting earnings and payouts and de-rating an extended price (17.2% above the 200-day after +81.3% in a year); history shows ROIC can fall from 28.3% to 10.8% within three years [RA]. Country risk is not the key risk: USD reporter, overlay weight context.",
    "veto": null
  },
  "thesis": "A well-financed product-tanker operator earning near-peak returns at a low EV/EBITDA, but with no moat and earnings set by a freight cycle the price already discounts.",
  "rationale": "Strong balance sheet, raised guidance and cheap EV/EBITDA are offset by peak-cycle earnings, P/FCF above its 5y max, no moat and an unreliable fair value. The scorecard gives conviction below the buy bar; good but not compelling, so AVOID.",
  "price_at_decision": 245.60,
  "price_date": "2026-12-04",
  "research_note": "research/CPH-TRMD.A/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 25%, signalling the rate cycle has turned.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "ROIC (TTM) falls below 12%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Net debt/EBITDA rises above 2.0x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FCF margin (TTM) falls below 10%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 294.25, "basis": "Rates stay firm after the raised Q3 guidance and EV/EBITDA reaches the mechanical bull value 294.25 [IS,RA], near the 6-month high of 291.20 [HI]; DCF bull ignored as unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 256.00, "basis": "EV/EBITDA holds near its 5y median 4.4x [RA] on TTM EBITDA, the mechanical EV/EBITDA base of 256.00; the DCF base 435.68 is set aside because its range spans negative to 1,397.34 [IS,CF]."},
    "bear": {"probability": 0.30, "target_price_12m": 179.98, "basis": "Rates normalise as the reverse DCF's -5.8% growth implies and EV/EBITDA falls to the mechanical bear 179.98 [RA], with the Hafnia stake distribution adding supply (https://www.nasdaq.com/articles/torm-plc-rejects-hafnia-combination-proposals-board-responds-proposed-198-shareholding)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: valuation already scores near its maximum on the scorecard, while no moat and a high cycle risk (rates near peak, ROIC history 28.3% to 10.8% [RA]) keep the total below the buy line at any price; a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
