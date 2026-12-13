# Evaluation: Thanachart Capital PCL (BKK:TCAP) — 2026-12-13

## Bear case
Returns are mediocre: ROE is 10.8% TTM and was 9.2% in FY2021, flat over five years [Certain]. A holding company of Thai banking, insurance and leasing stakes shows no demonstrated pricing advantage [Likely]. The cheapness has already been spent: P/E 9.1x and P/B 0.9x sit above their own 5-year maxima of 8.5x and 0.7x after a +33.5% 12-month run [Certain]; the trend-strength case is exposed to a de-rating back toward the 7.9x median if earnings growth stalls [Likely]. The 74.9% net margin and 148.6% FCF conversion reflect holding-company accounting and upstream dividends, not operating economics, and FCF conversion was negative in FY2023, so the 16.50% FCF yield is lumpy [Likely]. FCF margin is 3.1pp below its 2-year high, a modest dip from a peak inflated by those flows, not a structural break [Likely]. The P/E method values it at 66.50, below the price [Certain]. Thai rates, baht and politics are unverified [Certain].

## Bull case
The stock trades at 9.1x earnings, 21% below the Thai bank peer median of 11.5x, and 0.9x book against a peer 1.0x [Certain]. The FCFE/DCF base value is 102.64 THB, above the 76.75 close, and the reverse DCF implies -6.1% year-1 revenue growth, so little is priced in [Certain]. ROE has edged up to 10.8% TTM, the best in the five-year table [Certain]. P/FCF of 6.1x and a 16.50% FCF yield give real cash backing, with no dilution (shares -0.01% YoY) [Certain]. The price is above its 200-day average (+9.4%) with the 50-day 11.5% above the 200-day, a working uptrend that is not overextended [Certain]. Beta of 0.13 means low measured market sensitivity [Likely]. A holding-company discount could narrow as earnings stabilise [Guessing].

## Decision
```json
{
  "ticker": "BKK:TCAP",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap-to-peers Thai financial holding company, but with roughly 10% ROE, no evidenced moat and multiples already above their own 5-year range, it is a fair rather than compelling opportunity.",
  "rationale": "ROE near 10% and no demonstrated moat cap quality; the discount exists only against bank peers while the stock re-rated above its own history, and the P/E method sits below the price. Lumpy holding-company cash flows make the FCFE upside fragile. Good but not compelling: AVOID.",
  "price_at_decision": 76.75,
  "price_date": "2026-12-11",
  "research_note": "research/BKK-TCAP/2026-12-13.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "No tracked metric is falling on the 1- or 3-year view: ROE 10.8% TTM vs 9.2% FY2021 [RA]; FCF margin 111.3% TTM, +23.2pp on a year earlier, only 3.1pp below its 2-year high from lumpy holding-company dividend flows [CF-T].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A de-rating: P/E 9.1x and P/B 0.9x sit above their own 5y maxima [RA] after a +33.5% year, so if holding-company earnings or upstream dividends soften the multiple can revert toward its 7.9x median. Thai country risk (baht, BoT rate, politics) is unverified in the macro overlay, with no confirmed adverse change, so it is not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (statistics page) falls below 8%, showing returns have slipped below the five-year range.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net (profit) margin falls below 60%, signalling weaker holding-company earnings.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 60}},
    {"text": "FCF margin falls below 50%, so the cash yield underpinning the FCFE value is not repeatable.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 50}},
    {"text": "Shares change YoY exceeds +3% (dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 102.64, "basis": "The FCFE DCF base value [IS,BS,CF,RA,ST] is realised as TTM ROE of 10.8% holds and the peer P/E discount to 11.5x narrows [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 80.0, "basis": "P/E holds near the current 9.1x on stable earnings [RA]; the value sits between the P/E method base of 66.50 and the FCFE base, as the holding structure keeps a discount to peers (note section 3)."},
    "bear": {"probability": 0.25, "target_price_12m": 63.17, "basis": "P/E reverts toward its 5y median of 7.9x [RA], matching the P/E method bear value of 63.17 [IS,RA,ST], as lumpy upstream dividends cut the FCF yield."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the main obstacle: quality (ROE near 10%, no evidenced moat) limits conviction, and the default base 102.64 x 0.85 sits above the current price, so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
