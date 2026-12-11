# Evaluation: Cullen/Frost Bankers (CFR) — 2026-12-11
## Bear case
The fall has no confirmed company-specific cause; the note's rate-path explanation is unverified [Guessing]. The macro overlay shows the 2y at 4.78% against fed funds of 3.89% and the high-yield spread up 0.94pp over three months, both against a deposit-funded bank: higher deposit costs and wider spreads hit margin and the multifamily and homebuilder watch items at once [Likely]. The 10-Q flags deposit competition, including fintechs, as a funding-cost risk [Likely]. Net margin has drifted from 32.3% to 30.0% and Piotroski is only 4 [Certain]. Even after the fall CFR trades at a premium to peers (P/E +14%, P/B +47%), so a credit event could close that gap [Likely]. The fair value is flagged unreliable (methods disagree 3.2x) and the best method, P/B + ROE, gives a base of 123.01, below the price [Certain]. The FCF margin direction change (0.8% to 25.2% TTM) is bank cash-flow noise [Likely].
## Bull case
ROE is 16.3% TTM, up from 10.1% in FY2021, on a sticky low-cost Texas deposit franchise [Certain]. The Q3 2026 results raised loan growth and net interest income guidance, with 9% loan growth and a record pipeline, so the business was strengthening when the stock fell [Likely]. P/E of 12.0x sits at 1% of its 5-year range against a median of 15.1x, and the FCF yield is 7.23% [Certain]. Share count is down 2.26% YoY via buybacks, with a dividend on top [Certain]. Short interest is 0.03% and beta 0.54; RSI of 19.4 shows a washed-out tape rather than a fundamental break [Likely]. The overlay judges much of the macro de-rating already priced [Likely].
## Decision
```json
{
  "ticker": "CFR",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Net margin slipped from 32.3% FY2021 to 30.0% TTM but has been stable since FY2024 [IS]; FCF margin swings with loans-held-for-sale and rose over the last 12 months (0.8% to 25.2%) [CF-T]; Q3 2026 raised loan growth and NII guidance (https://stockanalysis.com/stocks/cfr/transcripts/720163-q3-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit and funding: a hike path plus wider spreads raises deposit costs and charge-offs on the multifamily CRE and homebuilder books (macro overlay; Q3 transcript). Country risk is not the key risk: revenue is US-domestic and USD-reported, with no adverse country_risk in the overlay.",
    "veto": null
  },
  "thesis": "A high-ROE Texas deposit franchise de-rated to the bottom of its own P/E range on unconfirmed rate and credit fears while its guidance was being raised.",
  "rationale": "Quality is real and the multiple is at its 5-year low, but the fall's cause is unconfirmed, rates and spreads are moving against banks, the premium to peers remains and the fair value is unreliable. The scorecard gives 3, so no position; re-check if credit data stays clean.",
  "price_at_decision": 128.64,
  "price_date": "2026-12-10",
  "research_note": "research/CFR/2026-12-11.md",
  "triggers": [
    {"text": "ROE (TTM) falls below 12%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net (profit) margin falls below 25% TTM", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 25}},
    {"text": "Shares outstanding rise more than 3% YoY (capital raise)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "A sec.gov filing shows net charge-offs well above the guided range or a sharp rise in nonperforming assets from the multifamily or homebuilder books"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 170.80, "basis": "Hikes priced out and spreads retrace (macro overlay bull); P/E recovers toward its 15.1x 5y median [RA], taking the price back to its 52-week high [HI]."},
    "base": {"probability": 0.45, "target_price_12m": 140.0, "basis": "Raised loan and NII guidance delivers but rates cap the multiple: between the P/B + ROE base 123.01 and the unreliable blended base 151.27 [fact-sheet fair value], since the best method sits below the blend."},
    "bear": {"probability": 0.30, "target_price_12m": 106.25, "basis": "Hikes plus wider spreads lift funding costs and multifamily/homebuilder charge-offs; mechanical bear fair value 106.25 [fact-sheet fair value]; probability raised a small step per the macro overlay's tilt toward bear (research/CFR/2026-12-11-macro.md)."}
  },
  "entry_price": 123.01,
  "entry_basis": "P/B + ROE base fair value 123.01 [RA] (valuation file), the best method for a regional bank; the blended base is flagged unreliable, so base x 0.85 is not used.",
  "replaces": null,
  "replacement_reason": null
}
```
