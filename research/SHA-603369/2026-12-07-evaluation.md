# Evaluation: Jiangsu King's Luck Brewery (SHA:603369) — 2026-12-07
## Bear case
Returns on capital are in a multi-year slide and have not stopped: ROIC fell from 67.8% (FY2022) to 20.4% TTM, and is still down 5.9pp over the last 12 months, 25.7pp below its 2-year high [RA-T] [Certain]. Operating margin sits 6.2pp below its 2-year high at 32.5% [IS-T] [Certain]. Cash conversion is erratic (FCF/NI -12.4% in FY2025) so the TTM FCF recovery may be working-capital timing, not a turn [Guessing]. The mechanical DCF base is 18.67 CNY and the blended base 26.65 CNY sits below the 34.47 close, although flagged unreliable [Certain]. After a 34.8% six-month rally the price is 20.5% above its 200-day average with RSI 71.3 [Certain]: if baijiu demand stays weak, the rally can de-rate fast. Gifting/anti-extravagance policy is an unverified China risk the overlay could not check [Guessing].
## Bull case
This is a net-cash (net debt/EBITDA -1.46x), 75.0% gross-margin brand with a Piotroski score of 7 [Certain]. Gross margin has held at 74-78% through the downturn, so pricing is intact and the margin loss is below the gross line, consistent with a cyclical demand trough rather than lost share [Likely]. FCF margin recovered from -3.6% to 15.5% over 12 months [CF-T] [Certain]. Valuation already discounts the decline: P/E 17.5x is at the 6% point of its 5y range and below the 24.4x peer median; EV/EBITDA 10.7x and P/B 2.4x are below their 5y minimums [RA] [Certain]. The EV/EBITDA method's base of 42.61 CNY shows the upside if the multiple merely normalises [Certain]. The trend has turned up, with the 50-day 9.6% above the 200-day [Likely].
## Decision
```json
{
  "ticker": "SHA:603369",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and operating margin are falling, but gross margin held at 75.0% TTM vs 74.5% FY2021 [IS], net cash is intact (net debt/EBITDA -1.46x) [RA] and FCF margin rebounded from -3.6% to 15.5% over 12 months [CF-T]: a cyclical demand trough and opex deleverage, not lost pricing power; no evidence of share loss in the note.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A prolonged baijiu demand slump keeps ROIC falling (down 5.9pp in the last year [RA-T]) and de-rates a price that has rallied 34.8% in six months. China country risk is not adverse on the overlay (CNY slightly stronger, no dated policy event found), so it is not the key risk; liquor gifting regulation stays unverified background.",
    "veto": null
  },
  "thesis": "A net-cash regional baijiu brand trading near its 5-year multiple lows, whose returns are still falling through an industry demand trough.",
  "rationale": "Cheap against its own history and peers with an intact balance sheet, but ROIC is still declining in the last 12 months, cash conversion is erratic and the mechanical base fair value sits below the price. Good but not compelling: AVOID at conviction 3.",
  "price_at_decision": 34.47,
  "price_date": "2026-12-04",
  "research_note": "research/SHA-603369/2026-12-07.md",
  "triggers": [
    {"text": "ROIC TTM falls below 15% (returns erosion continuing, not a trough)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin TTM falls below 28%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "FCF margin TTM turns negative again after the recovery to 15.5%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 42.61, "basis": "EV/EBITDA re-rates from 10.7x toward its 5y median 13.6x [RA], matching the EV/EBITDA method's base of 42.61 in the valuation file."},
    "base": {"probability": 0.45, "target_price_12m": 34.47, "basis": "Earnings stabilise with P/E holding near 17.5x, at the bottom of its 5y range [RA], so the price stays near the 34.47 close; above the blended base fair value of 26.65 because the DCF leg is flagged unreliable."},
    "bear": {"probability": 0.3, "target_price_12m": 26.65, "basis": "ROIC keeps falling (down 5.9pp in 12 months [RA-T]) and the rally reverses toward the blended base fair value of 26.65 in the valuation file."}
  },
  "entry_price": 22.65,
  "entry_basis": "valuation file: base 26.65 x 0.85; at that level a real discount would supply the valuation points the scorecard lacks today.",
  "replaces": null,
  "replacement_reason": null
}
```
