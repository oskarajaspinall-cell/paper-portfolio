# Evaluation: LVMH Moët Hennessy - Louis Vuitton (EPA:MC) — 2026-11-28
## Bear case
Returns have eroded for three years: ROIC from 19.6% (FY2021) to 12.5% TTM, operating margin from 26.7% to 21.8% [RA,IS]; ROIC sits 5.0pp, ROCE 4.2pp and operating margin 3.7pp below their 2-year highs [RA-T,IS-T] [Certain]. The last year is flat, so the slide has paused, not reversed [Certain]. The cause is a demand trough led by Asia/China, the weak region on the Q3 call [Likely]; if rivals' price cuts (Gucci) turn into a sector price war, part of the margin loss becomes structural [Guessing]. The macro overlay tilts toward bear (small): VIX 26.8, HY spread +1.14pp in 3m and a yuan ~7% weaker against the euro in 3m add translation drag and wealth-effect risk [Likely]. The price is 11.9% below its 200-day average with a -35.9% 12-month change [ST]: no trend support, and China revenue share is unverified [Certain]. FCF conversion of 132.1% is flattered by lower reinvestment [Guessing].

## Bull case
This is an elite franchise priced as a broken one: P/E 18.3x, EV/EBITDA 9.6x and P/FCF 13.8x are all below their 5-year minimums (24.1x, 15.6x, 22.3x) and below peer medians [RA] [Certain]. The reverse DCF implies only 1.1% year-1 revenue growth [Certain]. Margins remain high (gross 66.4%, operating 21.8%) and the last twelve months stabilised: operating margin +0.2pp, FCF margin +0.7pp to 18.0%, a 2-year high [IS-T,CF-T] [Certain]. The balance sheet is intact (net debt/EBITDA 1.24x, Altman Z 3.36) and FCF yield is 7.27% with modest buybacks (shares -0.61% YoY) and an interim dividend [ST] [Certain]. Louis Vuitton is refusing to follow Gucci's price cuts, protecting brand scarcity [Likely]. Europe, the US and Japan grew in Q3 [Likely]; Bain sees luxury returning to growth [Likely]. The fall since the hit is sector-wide, not stock-specific [Likely].

## Decision
```json
{
  "ticker": "EPA:MC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no metric falling over 1 or 3 years: the last 12 months are flat (ROIC -0.6pp, operating margin +0.2pp, FCF margin +0.7pp at a 2-year high [RA-T,IS-T,CF-T]); the earlier FY2023-FY2025 erosion followed a luxury demand trough led by Asia/China (Q3 call, https://stockanalysis.com/quote/epa/MC/transcripts/716218-q3-2026/) with net debt/EBITDA 1.24x [ST].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A prolonged China / wealthy-client demand slump, or a sector price war started by rivals' cuts, keeps returns at today's level or pushes margins lower (macro overlay tilts toward bear, small).",
    "veto": null
  },
  "thesis": "A best-in-class luxury group trading below every 5-year multiple minimum at a cyclical trough, with returns stabilising and the balance sheet intact.",
  "rationale": "Deep discount to own history and a stabilising last year, but returns are still well below their 2-year highs, the price trend is down and China exposure is unverified. The scorecard does not reach the buy bar; good but not compelling, so AVOID and watch the entry price.",
  "price_at_decision": 400.95,
  "price_date": "2026-11-27",
  "research_note": "research/EPA-MC/2026-11-28.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin (TTM) falls below 19%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 19}},
    {"text": "FCF margin (TTM) falls below 14%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Net debt/EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 555.11, "basis": "Demand in Europe/US/Japan holds and China stabilises, so the P/E method's base value (555.11 [IS,RA]) is reached as the multiple moves back toward its 5y minimum of 24.1x [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 476.43, "basis": "Returns stay flat as in the last 12 months [RA-T] and the price moves to the mechanical base fair value 476.43 [fact sheet], still below own-history multiples."},
    "bear": {"probability": 0.30, "target_price_12m": 334.70, "basis": "Macro overlay tilt toward bear (small, research/EPA-MC/2026-11-28-macro.md): risk-off and a weaker yuan cut China demand and margins, taking the price to the bear fair value 334.70 [fact sheet]; bear weight raised for the tilt."}
  },
  "entry_price": 391.88,
  "entry_basis": "Prior entry price kept: the level the scorecard re-score set for conviction 4 (portfolio/state.json entry hit at 391.88); the valuation file's base 476.43 x 0.85 sits above today's price, so it cannot be used."
}
```
