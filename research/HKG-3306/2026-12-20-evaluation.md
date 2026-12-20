# Evaluation: JNBY Design Limited (HKG:3306) — 2026-12-20
## Bear case
The stock is no longer cheap on its own history: P/E 9.9x, EV/EBITDA 5.3x, EV/Sales 1.5x and P/B 3.5x all sit at or above their 5y maximums [RA] [Certain], and EV/EBITDA and P/B trade above peers [Certain]. A re-rating has already happened, so slower sales would hit both earnings and the multiple [Likely]. Returns are rolling over: ROIC fell from 58.1% to 49.5% over the last 12 months and sits well below its 2-year high of 66.8% [RA-T] [Certain]; the cause is unverified and could be early brand fatigue in a fickle category [Guessing]. The fair value is flagged unreliable, with the EV/EBITDA method at 16.51 HKD, below the price [Certain]. Revenue is almost all mainland China, an unverified country exposure (overlay: currency and policy rate unverified) [Likely], and a 61.95% insider holding leaves minorities exposed [Likely].
## Bull case
This is a very high-return, net-cash brand: ROIC 49.5%, gross margin 66.6% rising over five years, FCF conversion 128.0% and net debt/EBITDA -0.66x [RA,IS,CF] [Certain]. The ROIC drop is not margin erosion: operating margin is flat (-0.8pp) while FCF margin rose to 21.1% and net cash grew, so a bigger cash pile and capital base explain most of it [Likely]. At a 12.99% FCF yield and P/FCF 7.7x, below the peer median of 10.0x [ST] [Certain], the reverse DCF implies -7.4% year-1 revenue growth [Certain], undemanding for a brand whose margins are intact [Likely]. The price is above its 200-day average, not overextended, with a +7.9% 12-month change [ST] [Certain], so the business is working; the DCF alone gives 36.14 HKD [Certain].
## Decision
```json
{
  "ticker": "HKG:3306",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash, very high-return China apparel brand at a 12.99% FCF yield, but after a re-rating to the top of its own multiple ranges with returns rolling over and an unreliable fair value.",
  "rationale": "Quality and cash generation are excellent, but multiples sit above their own 5-year highs, ROIC is falling from its peak and the fair value methods disagree widely, so the upside is not clear enough for conviction 4. Scorecard conviction applies; no position.",
  "price_at_decision": 21.66,
  "price_date": "2026-12-18",
  "research_note": "research/HKG-3306/2026-12-20.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and ROCE fell over the last 12 months [RA-T], but operating margin is flat (-0.8pp) [IS-T], gross margin is at a 5-year high of 66.6% [IS], FCF margin rose to 21.1% [CF-T] and net cash grew (net debt/EBITDA -0.45x to -0.66x [RA]): a larger cash and capital base, not lost pricing power.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brand fatigue or weaker mainland China apparel demand cuts sales while the stock trades above its own 5-year multiple ranges, giving both an earnings and a de-rating hit. Country risk is part of this key risk as ordinary China consumer risk; the overlay found no verified adverse currency, rate or policy event.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 35%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 35}},
    {"text": "Operating margin (TTM) falls below 17%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "Gross margin (TTM) falls below 62%, signalling discounting.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 62}},
    {"text": "FCF conversion (FCF/NI, fact sheet) falls below 90% for a full fiscal year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 36.14, "basis": "The DCF method's base value of 36.14 HKD [fair value table] holds as margins stay intact and the reverse DCF's -7.4% implied growth proves too pessimistic."},
    "base": {"probability": 0.5, "target_price_12m": 21.66, "basis": "Earnings roughly flat and P/E stays near the current 9.9x [RA], already above its 5y max, so the price stays near the 21.66 close."},
    "bear": {"probability": 0.25, "target_price_12m": 16.51, "basis": "The EV/EBITDA method's base value of 16.51 HKD [fair value table]: multiples revert toward their 5y medians as ROIC keeps falling."}
  },
  "entry_price": 18.46,
  "entry_basis": "Fair value is flagged unreliable, so base x 0.85 (above the price) is not used; instead the price at which this evaluation's probability-weighted 12-month value gives about 30% upside, the scorecard's top discount band, which with unchanged quality would lift the score to conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
