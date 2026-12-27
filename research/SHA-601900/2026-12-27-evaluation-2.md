# Evaluation: Southern Publishing and Media Co.,Ltd. (SHA:601900) — 2026-12-27
## Bear case
The re-rating looks done [Likely]. The stock is +30.7% over 3 months and +45.3% over 6, RSI 70.5, and EV/Sales (1.5x) and P/B (1.5x) sit above their 5y maximums [Certain]. Base fair value 17.42 is only +9.0% above the 15.98 close; with no cheap-history support (P/E at 39%, EV/EBITDA at 46% of range) the valuation case rests on trend strength, so if margin gains stall the extended price risks a de-rating toward the 5y median P/E of 8.9x [Likely]. The margin jump (operating 13.3% to 16.6% in a year) is unexplained: segment mix is [data unavailable], so it may be mix or one-off rather than durable [Guessing]. Earnings depend on state textbook policy and content regulation, which neither the note nor the overlay could verify [Guessing]. ROE is down on the 5y view [Certain]. No dividend or insider data [Certain].
## Bull case
A net-cash (net debt/EBITDA -1.47x) publisher with ROIC 17.3% and FCF conversion 99.4% [Certain]. Every rolling-12-month metric is rising: ROIC +2.2pp, operating margin +3.2pp to a 2-year high, FCF margin +2.0pp [Certain]. At 11.1x P/E, 7.6x EV/EBITDA and an 8.96% FCF yield it trades well below peers (19.8x, 14.5x) [Certain], and the reverse DCF prices -1.2% revenue growth, which rising gross margin (39.6% TTM) does not suggest [Likely]. Beta 0.15 and a stable yuan make macro largely irrelevant [Certain]. Provincial textbook distribution is likely a regulated, hard-to-contest franchise [Guessing]. The uptrend (+23.6% above the 200-day) is backed by fundamentals, not just multiple expansion [Likely].
## Decision
```json
{
  "ticker": "SHA:601900",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, high-ROIC Chinese educational publisher with rising margins trades below peers, but after a sharp rally the price sits only modestly below base fair value and the franchise's regulatory basis is unverified.",
  "rationale": "Quality, direction and balance sheet are strong, but the valuation points come from trend strength alone, the moat is unverified and the extended price plus textbook-policy exposure is a medium risk. The scorecard lands below the buy bar; good but not compelling is an AVOID. Entry price is set at a margin of safety to base fair value.",
  "price_at_decision": 15.98,
  "price_date": "2026-12-25",
  "research_note": "research/SHA-601900/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python-relevant metrics are all rising: rolling-12-month ROIC +2.2pp, operating margin +3.2pp and FCF margin +2.0pp [RA-T, IS-T, CF-T]; only ROE is down on the 5y fiscal view.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating of an extended price (EV/Sales and P/B above their 5y maximums, RSI 70.5) if the unexplained margin step-up proves mix or one-off, compounded by textbook-procurement or content regulation. The macro overlay's China country risk is not adverse on currency (yuan stable, FRED DEXCHUS) and the policy rate is unverified; the regulatory part of country risk is folded into this key risk, as it cannot be sized from the data.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12%, well under every fiscal year since FY2021.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 12%, reversing the step-up from 13.3% a year earlier to 16.6%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12}},
    {"text": "TTM FCF margin falls below 8%, under the FY2024 level of 6.9% plus a margin, showing cash conversion breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "A company release or filing discloses a loss of provincial textbook distribution rights or a new textbook pricing or procurement rule that management says reduces revenue."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 19.67, "basis": "EV/EBITDA bull fair value 19.67 [IS,RA] as rising rolling margins (operating 16.6%, 2-year high [IS-T]) are sustained and the peer gap at 14.5x [P] narrows."},
    "base": {"probability": 0.5, "target_price_12m": 17.42, "basis": "Blended base fair value 17.42 (DCF 67% + EV/EBITDA 33%) [IS,BS,CF,RA,ST] with margins holding at TTM levels."},
    "bear": {"probability": 0.25, "target_price_12m": 12.81, "basis": "P/E returns to its 5y median 8.9x [RA] on TTM earnings as the rally (+30.7% in 3 months [HI]) unwinds and the margin step-up proves non-recurring; above the DCF bear 7.80 because the net-cash balance sheet [BS] limits downside."}
  },
  "entry_price": 14.81,
  "entry_basis": "valuation file: base 17.42 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
