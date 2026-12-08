# Evaluation: Deckers Outdoor Corporation (DECK) — 2026-12-08
## Bear case
Demand is the problem, not margins. The October guidance cut, softer US DTC demand and rival discounting in athletic (10-Q; Reuters 2026-10-22) say HOKA's growth phase may be ending [Likely]. If premium running is commoditising, today's 23.6% operating margin [IS] is a peak and the low multiple is a value trap [Guessing]. ROIC fell from 72.7% to 66.5% over the last year and sits far below its 2-year high of 131.4% [RA-T]; that is the Direction change, and some of it is slower earnings growth, not only capital [Likely]. Recent EPS includes non-recurring IEEPA tariff refunds [company-reported] [Certain]. The latest 12.6% slide has no identified cause, so unseen bad news (holiday sell-through) is possible [Guessing]. The stock is below its 200-day average with negative 6-month relative strength [HI]; no trend support. A stronger dollar hits ~46% non-US sales [company-reported] (macro overlay) [Likely].
## Bull case
The business is intact and the price is not. Gross margin 58.9%, operating margin flat at 23.6% year on year, FCF margin 18.9% with FCF about equal to net income, and net cash [IS,CF,RA] [Certain]. The ROIC fall is the denominator: operating margin is flat and ROCE is at its 2-year high of 45.7% [RA-T] [Likely]. At 10.1x P/E and 6.8x EV/EBITDA the stock is below its own 5-year minimums (13.9x, 9.3x) and below peers [RA] [Certain]; the 10.38% FCF yield [ST] funds buybacks that cut shares 6.97% YoY [Certain]. The reverse DCF prices -4.3% revenue growth while guidance still calls for growth [Likely]. The latest fall carries no new company news since the October results, so it reads as de-rating, not a broken thesis [Likely]. Mechanical base fair value is 112.02 [Guessing].
## Decision
```json
{
  "ticker": "DECK",
  "decision": "ADD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags 1-year ROIC (72.7% to 66.5%) and 3-year FCF margin (-1.1pp). Operating margin is flat at 23.6% and ROCE is at its 2-year high of 45.7% [RA-T], so the ROIC fall is invested capital, not profitability; TTM FCF margin is +0.2pp YoY [CF-T]. Demand slowed (guidance cut, 10-Q) but margins held: a growth reset with net cash, not lost economics.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "HOKA/UGG demand fatigue under rival discounting turns the guided slowdown into falling revenue and forces markdowns that break the 58.9% gross margin. Country risk is not the key risk: the overlay is context weight, home premium 0% and no foreign country confirmed at 10%+; the stronger dollar is a translation headwind, not a thesis break.",
    "veto": null
  },
  "new_evidence": {"type": "price_move", "text": "The price fell 12.6% in six sessions since the 2026-11-28 HOLD (close 75.99 on 2026-12-07) with no new company release; the dip radar flagged it at -2.13 standard deviations stock-specific."},
  "thesis": "A net-cash, very high-return footwear brand owner with flat margins and ROCE at its 2-year high trades below its own 5-year minimum P/E and EV/EBITDA at a 10.38% FCF yield, pricing a revenue decline that its slowed-but-positive guidance does not show.",
  "rationale": "The latest fall has no new fundamental cause; margins, cash conversion and net cash are intact, and the price now sits further below every own-history multiple minimum. Scorecard gives conviction 4, so the holding is topped back up to its volatility-scaled conviction size; Python sizes it within cash above the floor.",
  "price_at_decision": 75.99,
  "price_date": "2026-12-07",
  "research_note": "research/DECK/2026-12-08.md",
  "triggers": [
    {"text": "TTM gross margin falls below 55%, under the FY2024 level of 55.6%, showing discounting is eroding full-price discipline.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 55}},
    {"text": "TTM operating margin falls below 20%, showing promotions or tariffs are eroding profitability beyond the flat 23.6% today.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 12%, under the FY2023 level of 12.6%, showing cash generation is breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "Net sales (income statement page) decline year on year for two consecutive quarters, showing the brands have stopped growing."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 132, "basis": "Growth re-accelerates and P/E returns to its 5y median 17.6x [RA] on TTM earnings, inside the mechanical bull of 181.66 [fact sheet]."},
    "base": {"probability": 0.5, "target_price_12m": 104, "basis": "Growth stays slow but positive and P/E recovers only to its 5y minimum 13.9x [RA]; below the mechanical base 112.02 because the guidance cut justifies a discount to the DCF."},
    "bear": {"probability": 0.25, "target_price_12m": 60, "basis": "HOKA stalls under rival discounting (Reuters 2026-10-22) and revenue declines, earnings fall and the low multiple persists; above the mechanical bear 37.93 because net cash and buybacks [BS,ST] cushion the floor."}
  }
}
```
