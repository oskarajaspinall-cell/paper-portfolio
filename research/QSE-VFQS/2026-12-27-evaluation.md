# Evaluation: Vodafone Qatar (QSE:VFQS) — 2026-12-27
## Bear case
The stock has run ahead of the business: +23.0% over three months, 15.3% above its 200-day average, RSI 71.5, and P/B 2.4x and EV/Sales 3.7x sit above their 5-year maxima [Certain]. Against Gulf peers it is dear: EV/EBITDA 8.8x versus a 5.8x median and P/E 15.5x versus 12.5x [Certain]. The mechanical base fair value of 3.26 leaves only modest upside, while the bear value of 1.85 is far below [Certain]. Much of the margin gain came from cost efficiency rather than pricing, which is harder to repeat [Guessing]; if service revenue growth slows from the 8.1% nine-month pace the call reported, an extended price risks a de-rating back toward the 5-year median EV/EBITDA of 8.4x or the 7.4x low [Likely]. FCF conversion is down 7.2pp over five years [Certain]. Qatar is the only market; Gulf geopolitics is a tail risk the overlay could not verify [Likely].

## Bull case
A business that is working: ROIC rose from 6.6% to 14.6% TTM, operating margin from 14.4% to 25.4%, and the last 12 months confirm it (+2.3pp ROIC, +3.1pp operating margin) with no direction change [Certain]. FCF margin is 29.6% and FCF yield 8.34%, with net debt/EBITDA only 0.33x [Certain]. A licensed three-player market with high network entry costs supports pricing [Likely], and FY26 guidance was raised on the Q3 call (https://stockanalysis.com/quote/qse/VFQS/transcripts/718021-q3-2026/) [Likely]. The reverse DCF implies just 0.1% year-1 revenue growth, well below what the company is delivering [Certain], and P/E sits at 30% of its own 5-year range [Certain]. Beta of 0.40 and minimal dilution add stability [Certain].

## Decision
```json
{
  "ticker": "QSE:VFQS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A quality Qatari telecom with rising returns and a strong FCF yield, but priced near its mechanical base fair value after a sharp run, so the upside is modest.",
  "rationale": "Quality and direction are strong and the balance sheet is clean, but the price sits close to base fair value, is extended above its averages, and trades well above Gulf peers; the score does not reach the buy bar.",
  "price_at_decision": 3.00,
  "price_date": "2026-12-24",
  "research_note": "research/QSE-VFQS/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin are all rising or flat on the 1-year and 3-year views [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating: the price is extended (above 5y maxima on P/B and EV/Sales, well above peer EV/EBITDA), so a slowdown in service revenue growth or a fading of cost-led margin gains could pull the multiple back toward its 5y median. Qatar country risk is not the key risk: the overlay found nothing verified adverse, revenue is domestic and leverage is low.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 21%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 21}},
    {"text": "ROIC (TTM) falls below 11%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 11}},
    {"text": "Debt/EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}},
    {"text": "FCF margin (TTM) falls below 20%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3.70, "basis": "Raised FY26 guidance is delivered and margins keep expanding, taking the price toward the mechanical bull fair value of 3.87 [IS, transcript Q3 2026]."},
    "base": {"probability": 0.5, "target_price_12m": 3.20, "basis": "Returns hold near 14.6% ROIC and the price settles near the mechanical base fair value of 3.26 [RA, fact-sheet fair value]."},
    "bear": {"probability": 0.25, "target_price_12m": 2.45, "basis": "Growth slows and EV/EBITDA de-rates from 8.8x toward its 5y low of 7.4x [RA]; above the blended bear of 1.85 because the balance sheet and FCF yield of 8.34% limit the downside [ST]."}
  },
  "entry_price": 2.77,
  "entry_basis": "valuation file: base 3.26 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
