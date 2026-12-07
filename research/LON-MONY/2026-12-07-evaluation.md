# Evaluation: MONY Group plc (LON:MONY) — 2026-12-07
## Bear case
MONY rents its traffic from Google. Gross margin has slid from 70.4% (FY2021) to 62.9% TTM on paid-search cost inflation [Certain], and AI assistants could take over the "compare and switch" query that is the whole business [Guessing]. The Direction change line is real: FCF margin fell from 24.1% to 22.2% over the last 12 months, 4.0pp below its 2-year high [Certain]; if PPC costs keep climbing faster than revenue, that becomes structural [Likely]. The price is extended: +23.2% above the 200-day, +14.6% above the 50-day, RSI 75.2 after a +10.7% jump on the 2026-12-03 update [Certain]. The valuation points come from trend strength, so an extended price risks a de-rating back toward the 5y P/E low of 11.9x if growth slows [Likely]. Peers trade higher but are better classifieds franchises, so part of the gap is deserved [Likely]. No mechanical fair value exists (no GBP FX rate) [Certain].

## Bull case
A high-return, cash-generative business that is working. ROIC rose from 22.8% to 33.0% TTM and ROCE to 40.2% [Certain]; the last 12 months show ROIC +1.5pp and operating margin flat-to-up at 26.5% [Certain], so the FCF dip is not a broad margin decline: FCF conversion is still 121.4% [Certain]. Net debt/EBITDA 0.38x and shares down 2.44% YoY via buybacks [Certain]. The 2026-12-03 trading update pointed to a strong second half and continued profitable growth [Likely]. Yet P/E 15.1x sits at its 5y median and EV/EBITDA 9.6x in the lower quarter of its range (24% position), a discount to UK internet peers on both, with an 8.35% FCF yield [Certain]. SuperSaveClub shifts traffic from paid search to direct, the fix for the gross-margin leak [Likely]. The stock is beating SPY over 3, 6 and 12 months [Certain].

## Decision
```json
{
  "ticker": "LON:MONY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (24.1% to 22.2% TTM) while operating margin is flat at 26.5% and ROIC rose 1.5pp [RA-T, IS-T]; with FCF conversion still 121.4% [CF,IS] the dip looks like cash timing/investment rather than a broken model, though PPC-driven gross margin erosion (70.4% to 62.9%) is a longer trend to watch.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Search/AI disintermediation: rising paid-search costs or AI assistants diverting comparison traffic erode gross margin and growth, which would also de-rate a price now extended above its 200-day average (RSI 75.2). Medium likelihood over 12 months. Macro overlay weight is context with no adverse country risk.",
    "veto": null
  },
  "thesis": "A high-ROIC, low-leverage UK comparison platform with rising returns and buybacks trades at its 5y median P/E and a low-range EV/EBITDA with an 8.35% FCF yield.",
  "rationale": "Excellent and improving returns with low leverage, but the scorecard lands at 8 (conviction 3): the valuation points come from trend strength, not a discount, and with the stock extended after the trading update my expected 12-month value is only modestly above the price. Good but not compelling, so AVOID; no position.",
  "price_at_decision": 230.00,
  "price_date": "2026-12-04",
  "research_note": "research/LON-MONY/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 25%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "Gross margin (TTM) falls below 58%, showing paid-search costs outrunning revenue", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 58}},
    {"text": "FCF margin (TTM) falls below 18%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}},
    {"text": "Net debt/EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.30, "target_price_12m": 272, "basis": "EV/EBITDA re-rates from 9.6x to its 5y median 11.4x [RA] on TTM EBITDA as the 2026-12-03 trading update's second-half strength carries into FY2026 results."},
    "base": {"probability": 0.45, "target_price_12m": 242, "basis": "P/E holds at its 5y median 15.1x [RA] with modest earnings growth plus buybacks (shares -2.44% YoY [ST]); no mechanical fair value is available (no GBP FX rate), so this rests on own-history multiples."},
    "bear": {"probability": 0.25, "target_price_12m": 182, "basis": "Paid-search/AI pressure keeps squeezing gross margin (62.9% TTM [IS]) and the extended price de-rates toward the 5y P/E low of 11.9x [RA]."}
  },
  "entry_price": 215,
  "entry_basis": "Scorecard: with the stock still above its 200-day average of 186.71 [ST,HI] the trend points rise to 3 once my expected 12-month value is at least 10% above the price, giving conviction 4; no mechanical fair value exists (valuation file: no GBP FX rate), so the base x 0.85 default cannot be used.",
  "replaces": null,
  "replacement_reason": null
}
```
