# Evaluation: Regional S.A.B. de C.V. (BMV:R.A) — 2026-12-12
## Bear case
Profitability has peaked: ROE fell from 21.5% in FY2024 to 17.3% TTM and net margin from 41.3% to 37.7% [Certain] [RA, IS]. Management guides FY26 net income near -3% and says asset quality weakened [Likely] (transcript, 2026-10-27). Banxico is cutting, a modest NIM headwind, and the peso weakened about 6% in a month, a USD-return hit [Certain] (macro overlay). P/B at its 5y floor of 1.2x is partly earned [Likely]. Shares rose 5.73% YoY despite talk of higher dividends: unexplained dilution [Certain] [ST]. The fair value is unreliable (methods disagree 3.0x; dividend discount 102.76) [Certain]. The valuation points come from trend strength, not discount: if profit growth stays negative, the 6-month run can de-rate back toward the 52-week low [Likely]. The FCF margin sits 50.9pp below its 2-year high, but bank cash flow is loan/deposit noise [Likely].

## Bull case
A consistently high-return franchise: ROE never below 15.3% in five years and still 17.3% TTM [Certain] [RA]. At 7.8x P/E (5y median 9.3x) and 1.2x book versus peers' 2.1x, the price implies -9.7% revenue growth in year 1, an outcome far worse than management's near -3% FY26 net income guide plus ~10% 2027 loan growth [Likely] (transcript). The P/B + ROE base of 258.82 sits well above the price even after discounting the unreliable flag [Certain]. The trend is positive: +3.7% above the 200-day, 6-month +17.8%, beating SPY by +22.2pp [Certain] [HI]. Beta 0.08 and a guided dividend increase support total return [Likely]. Insiders own 23.20%, aligning management [Likely].

## Decision
```json
{
  "ticker": "BMV:R.A",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE Mexican regional bank at the bottom of its own P/B range, but returns and asset quality are slipping into a Banxico easing cycle with a weakening peso.",
  "rationale": "Cheap on book and P/E with a positive trend, but ROE is off its peak, FY26 profit is guided down, asset quality is weakening, dilution is unexplained and the fair value is unreliable. Good but not compelling; the scorecard gives conviction 3, below the buy bar.",
  "price_at_decision": 148.50,
  "price_date": "2026-12-11",
  "research_note": "research/BMV-R.A/2026-12-12.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python flags no 1y or 3y decline; ROE is off its FY2024 peak of 21.5% at 17.3% TTM [RA], weighed in the bear case as the rate cycle turns (macro overlay) and asset quality weakens (https://stockanalysis.com/quote/bmv/R.A/transcripts/717241-transcript/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "SME credit deterioration in Mexico pushing ROE below 14%, which would also de-rate a price whose valuation points rest on trend strength. The adverse country risk (peso about 6% weaker in a month, Banxico cutting) feeds this key risk via credit costs and NIM, but the peso slide itself is a USD translation hit, not an earnings change; politics/regulation unverified.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE falls below 14% TTM", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "Net margin falls below 33% TTM", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 33}},
    {"text": "Shares change YoY rises above 8% (continued dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 8}},
    {"text": "Provisions or NPL ratio deteriorate for two consecutive quarters beyond management's stated range (quarterly release)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 186.6, "basis": "Asset quality stabilises and loan growth near 10% returns P/E to its 5y max 9.8x [RA] on TTM earnings."},
    "base": {"probability": 0.5, "target_price_12m": 173.0, "basis": "P/B recovers to its 5y median 1.4x [RA] as ROE holds near 17.3%; well below the mechanical base 275.56 because that fair value is flagged unreliable and the dividend discount method gives 102.76."},
    "bear": {"probability": 0.3, "target_price_12m": 125.0, "basis": "Credit costs rise and ROE heads toward 14%, the price returns to its 52-week low 125.17 [HI]; probability raised slightly for the macro overlay's small bear tilt (peso slide, rising VIX)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades well below the mechanical base fair value and at its 5y P/B floor; the obstacle is slipping ROE, weakening asset quality and unexplained dilution, so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
