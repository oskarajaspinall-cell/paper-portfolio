# Evaluation: Hamilton Insurance Group (HG) — 2026-12-12
## Bear case
HG is a cyclical reinsurer earning cycle-high returns (TTM ROE 31.5%, ROIC 29.9% vs 0.4% in FY2022) in a low-moat business [Likely]. Management itself says property and some specialty classes are getting more competitive [company-reported], and ROIC already sits 2.1pp below its 2-year high of 32.0%: a plateau that, as pricing softens, turns into mean reversion [Likely]. The price is not cheap on its own history: P/E 6.8x and P/B 1.2x are both above their 5-year maximums [Certain]; it is the trend, not a discount, that carries the stock, and an extended rating de-rates fast if returns fade toward the mid-teens [Likely]. Q3 took $47.1 million of adverse Ukraine development [company-reported], and the Two Sigma fund adds investment volatility unrelated to underwriting [Certain]. The mechanical fair value is unreliable (methods disagree 4.1x), so there is no solid valuation anchor [Certain].
## Bull case
Returns are real and still compounding: ROIC is up 3.4pp year on year, gross premiums written grew to $819.7 million from $698.8 million in Q3 [company-reported], and tangible book plus dividends rose 12.1% [company-reported] [Likely]. The balance sheet carries little debt on either definition [Certain], and the share count fell 2.94% [Certain]. Against peers the stock is cheap: P/E 6.8x vs a 7.8x median, P/B 1.2x vs 1.3x, EV/EBITDA 2.6x vs 6.8x [Certain]. The stock is above its 200-day average with a 12-month change of +30.5% and low beta (0.34) [Certain]; casualty pricing stays firm on social inflation [company-reported]. If returns hold in the 20s, book compounds fast enough that even a flat multiple delivers a solid return [Likely].
## Decision
```json
{
  "ticker": "HG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC TTM 29.9% is up 3.4pp year on year [RA-T]; it sits 2.1pp below its 2-year high of 32.0%, a plateau after the hard-market surge rather than a decline (note section 2).",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A softening reinsurance cycle (management flags more competitive property and specialty pricing [company-reported], note section 2) pulls ROE from 31.5% toward the mid-teens and de-rates a P/B already above its 5y max. Macro is context only and no country risk applies (USD reporter, overlay).",
    "veto": null
  },
  "thesis": "A well-capitalised specialty (re)insurer compounding book at cycle-high returns, trading below peers but above its own history, whose returns are likely to fade as pricing softens.",
  "rationale": "High returns and peer discount are offset by a no-moat cyclical business at peak returns, multiples above their own 5y range and an unreliable fair value. Scorecard conviction is below the buy bar; good but not compelling, so AVOID.",
  "price_at_decision": 35.28,
  "price_date": "2026-12-11",
  "research_note": "research/HG/2026-12-12.md",
  "triggers": [
    {"text": "ROIC TTM falls below 20% (cycle turning faster than priced).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "ROE falls below 15%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 15}},
    {"text": "Shares change YoY above +3% (buybacks reverse into dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Adverse prior-year reserve development recurs for two consecutive quarters (10-Q MD&A)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 42.0, "basis": "P/B moves to the 1.3x peer median [RA,P] on book compounding at the 12.1% pace of TBV plus dividends [company-reported, note section 5]; well below the unreliable P/B+ROE bull of 104.27 because that assumes peak ROE persists."},
    "base": {"probability": 0.45, "target_price_12m": 37.0, "basis": "P/B holds near 1.2x [RA] while book grows more slowly as property pricing softens [company-reported, note section 2]; between the P/E method (25.15) and P/B+ROE (104.27) fair values, which disagree 4.1x."},
    "bear": {"probability": 0.3, "target_price_12m": 28.0, "basis": "Returns fade toward mid-teens and P/B de-rates to its 5y max of 1.0x [RA], between the P/E method's bear of 24.84 and bull of 33.17, with further reserve charges like the $47.1 million Ukraine development [company-reported]."}
  },
  "entry_price": 28.0,
  "entry_basis": "P/B back at its 5y max of 1.0x [RA] (the bear scenario level); the default base x 0.85 sits above the price because the fair value is unreliable (methods disagree 4.1x), so it cannot anchor the entry.",
  "replaces": null,
  "replacement_reason": null
}
```
