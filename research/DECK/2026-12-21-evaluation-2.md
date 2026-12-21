# Evaluation: Deckers Outdoor Corporation (DECK) — 2026-12-21
## Bear case
Deckers cut its full-year sales outlook on 2026-10-22 on slower HOKA and UGG growth, blaming rivals' aggressive discounting [Certain]. The 10-Q adds softer domestic DTC traffic, consumers waiting for promotions and "mixed results across certain product updates" [Certain]; if that is HOKA losing share to On and others rather than a cyclical promotional season, today's 23.6% operating margin is a peak, not a floor [Guessing]. IEEPA tariff refunds flattered the quarter and mitigation won't fully offset tariffs, so underlying earnings are lower than reported [Likely]. The direction change is real: TTM ROIC fell from 72.7% to 66.5% and sits far below its 2-year high of 131.4%, and FCF margin is down over 3 years [Certain]. The moat is brand heat, which fades [Likely]. Price is 19.7% below its 200-day average with 6-month momentum of -30.6%: no trend support, so a cheap multiple can get cheaper [Certain].
## Bull case
The market prices a business that shrinks: the reverse DCF implies -4.5% revenue growth in year one, yet Q2 revenue was a record and grew 3.5%, with full-price discipline and margin expectations raised [Likely]. Every multiple sits below its own 5-year minimum (P/E 10.0x vs a 13.9x low, EV/EBITDA 6.8x) and at a discount to peers, with a 10.42% FCF yield [Certain]. Quality is intact where it matters: ROCE 45.7% is at its 2-year high, gross margin 58.9% and operating margin flat on the year, FCF conversion 99.3% [Certain]. The ROIC dip reflects a smaller net-cash cushion and invested-capital changes, not falling profitability [Likely]. Net cash remains and shares fell 6.97% year on year, so buybacks at a single-digit P/E compound per-share value if earnings merely hold [Likely]. Base fair value 112.28 sits well above the price [Certain].
## Decision
```json
{
  "ticker": "DECK",
  "decision": "ADD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "TTM ROIC fell 72.7% -> 66.5% [RA-T] while ROCE rose to its 2-year high of 45.7% [RA-T] and operating margin stayed flat at 23.6% [IS-T]; net debt/EBITDA moved from -1.14x to -0.48x [BS,IS] as buybacks cut shares 6.97% [ST], so the ROIC fall is capital-structure driven, not lost profitability. The 3-year FCF margin dip (-1.1pp) is flat over the last year (18.9% vs 18.7%) [CF-T]. The guidance cut cites rival discounting, a promotional cycle (https://www.reuters.com/business/deckers-results-show-aggressive-discounts-rivals-are-hitting-premium-brands-2026-10-22/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "HOKA growth slowing because of share loss to On and other running brands, not just rival discounting, would turn peak margins into a fade and justify the low multiple; the 10-Q's softer DTC traffic and mixed product updates make this a real but unproven risk. Country risk is not adverse per the macro overlay (USD home market, no single foreign country at 10%+).",
    "veto": null
  },
  "thesis": "A net-cash, very high-return footwear brand owner with flat margins and ROCE at its 2-year high trades below its own 5-year minimum multiples at a 10.42% FCF yield, pricing a revenue decline that its slowed-but-positive outlook does not show.",
  "rationale": "Quality and cash returns are intact, the ROIC dip is capital-structure driven, and the price implies shrinking revenue against a record quarter. Brand-heat risk around HOKA keeps it at conviction 4, not 5. Add back to the volatility-scaled core size set by Python.",
  "price_at_decision": 75.70,
  "price_date": "2026-12-18",
  "research_note": "research/DECK/2026-12-21.md",
  "triggers": [
    {"text": "TTM gross margin falls below 55%, under the FY2024 level of 55.6%, showing discounting is eroding full-price discipline.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 55}},
    {"text": "TTM operating margin falls below 20%, showing tariffs and promotions are eroding profitability.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 14%, breaking the cash-conversion case.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "TTM ROIC falls below 50%, showing returns falling beyond capital-structure effects.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 50}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 130.0, "basis": "Discounting proves cyclical and HOKA re-accelerates, so P/E recovers toward its 5y median 17.6x [RA] on TTM earnings, below the 182.06 bull fair value because the DCF bull assumes sustained growth."},
    "base": {"probability": 0.5, "target_price_12m": 100.0, "basis": "Growth stays slow but positive and margins flat, so P/E re-rates to just below its 5y minimum 13.9x [RA] on tariff-adjusted earnings; below the 112.28 base fair value given the P/E method's 84.84 [fact sheet fair value]."},
    "bear": {"probability": 0.25, "target_price_12m": 55.0, "basis": "HOKA share loss confirmed by the 10-Q's softer DTC traffic and mixed product updates cuts earnings while P/E stays at 10.0x [RA]; above the 37.97 bear fair value because net cash and the 10.42% FCF yield [ST] support the price."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
