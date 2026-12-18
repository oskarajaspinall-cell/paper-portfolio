# Evaluation: Wintrust Financial Corporation (WTFC) — 2026-12-18
## Bear case
The dip has no company-specific cause: no negative filing or news since Q3, so this is a regional-bank de-rating as HY spreads widened +1.19pp in 3m and fed funds rose +0.51pp (macro overlay) [Likely]. Peers ONB, RF and CBSH fell alongside: a sector move, not a WTFC mispricing [Likely]. P/B is 1.3x, 93% of its 5y range and 14% above peers: on the bank-relevant multiple it is not cheap, and P/B + ROE gives a base of 136.86, near the price [Certain]. The blended fair value is flagged unreliable (methods disagree 7.3x) and leans on an FCFE DCF that bank cash flows distort [Certain]. The flat curve gives little margin help, and commercial real estate is the credit tail if spreads pass 5% [Likely]. It trades 12.2% below its 200-day average: no trend support [Certain]. FCF margin's 5y fall versus its rolling-12-month rise is bank cash-flow noise [Likely].

## Bull case
Fundamentals are improving: ROE rose from 10.8% to 12.9% TTM and net margin from 26.3% to 32.8% [Certain]. Q3 was a seventh consecutive record quarter with mid-to-high single digit loan and deposit growth, a stable NIM and stable credit [Likely]. P/E of 10.1x sits at 20% of its 5y range and 13% below peers [Certain]. Dilution is minimal (0.62% shares change) and growth is organic [Certain]. The price implies -7.5% revenue growth in year 1, a pessimistic setup for a bank growing loans [Certain]. If spreads retrace, the multiple can return toward its 5y median P/E of 11.8x [Likely].

## Decision
```json
{
  "ticker": "WTFC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE (12.9% TTM vs 12.1% FY2025) and net margin are rising [RA, IS]; FCF margin is rising over the last 12 months (43.0% -> 60.8%) [CF-T], its 5y fiscal-year fall is bank cash-flow noise.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit-cost rise in commercial real estate as HY spreads widen (macro overlay), compressing ROE toward 10% and the P/B multiple from near its 5y high. No country risk: USD home-market bank with no foreign exposure (macro overlay).",
    "veto": null
  },
  "thesis": "A steadily improving Chicago-area commercial bank at a low P/E, but priced near the top of its P/B range in a sector-wide de-rating with no company-specific mispricing.",
  "rationale": "The dip is sector-wide spread widening, not a WTFC-specific overreaction; on P/B the stock is not cheap and the bank-appropriate fair value sits near the price. Quality is good and improving, but the scorecard does not reach the buy bar. AVOID; re-check on Q4 results or a lower price.",
  "price_at_decision": 131.13,
  "price_date": "2026-12-17",
  "research_note": "research/WTFC/2026-12-18.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 10%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net (profit) margin TTM falls below 27%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 27}},
    {"text": "Shares outstanding grow more than 4% YoY (dilution or equity-funded M&A)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 4}},
    {"text": "A 10-Q or Q4 results add a substantive new commercial real estate credit risk factor or a rise in CRE provisions"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 153, "basis": "Spreads retrace (macro overlay macro_bull) and P/E returns to its 5y median 11.8x [RA] on TTM earnings."},
    "base": {"probability": 0.45, "target_price_12m": 131, "basis": "Multiples hold at P/E 10.1x and P/B 1.3x [RA] with no re-rating while spreads stay wide (macro overlay); the unreliable blend is not used, and P/B + ROE base 136.86 sits close to this."},
    "bear": {"probability": 0.30, "target_price_12m": 111, "basis": "Spread widening and CRE credit costs (macro overlay macro_bear, small tilt toward bear raises this probability) take P/B to its 5y low 1.1x [RA]."}
  },
  "entry_price": 124.6,
  "entry_basis": "P/E back at its 5y low of 9.6x [RA]; the blended base fair value less 15% sits above the price and is flagged unreliable, so it is not used.",
  "replaces": null,
  "replacement_reason": null
}
```
