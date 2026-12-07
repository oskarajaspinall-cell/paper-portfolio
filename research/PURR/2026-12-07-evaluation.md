# Evaluation: Hyperliquid Strategies Inc. (PURR) — 2026-12-07
## Bear case
PURR is a leveraged, single-token claim on HYPE, not an operating business [Certain]. The 31.3% TTM ROIC and 6,252.0% operating margin are revaluation marks on a short post-merger history and reverse when the token falls [Likely]. The Direction change line (ROCE from 1,200.0% to 36.1%) reflects that: no durable return exists to recover to [Likely]. FCF, net debt and the fair value are [data unavailable], so there is no valuation anchor [Certain]. At P/B 0.6x, issuing stock through the equity facility (2.5% fee [company-reported]) destroys per-share value [Likely]. Governance is weak: an outside advisor holds board nomination rights and warrants, and the vehicle came from a biotech shell [Certain]. Piotroski F is 2, short interest is 10.37% and rising, and the price sits below both its 50-day and 200-day averages after -39.1% in 3 months [Certain]. The FCM application adds regulatory and build-out cost risk [Likely].
## Bull case
P/B of 0.6x means the shares trade at a discount to the token holdings, and the buyback was increased to $100M, which is accretive below NAV [Likely]. NAV rose strongly last quarter on the call transcript [Likely]. Staking rewards add a small recurring revenue line, and a US FCM could turn the vehicle into an operating platform in the Hyperliquid ecosystem [Guessing]. The 12-month change of +92.7% shows how sharply the stock responds when HYPE rallies [Certain]. A token recovery with the NAV discount narrowing would rerate the stock quickly [Guessing].
## Decision
```json
{
  "ticker": "PURR",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no falling ROIC, operating or FCF margin; the ROCE drop from 1,200.0% to 36.1% [RA-T] reflects token marks on a short history, not an operating decline (note section 2).",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "A fall in HYPE directly cuts NAV and earnings, while issuing stock below NAV through the equity facility dilutes holders; likely given the token's volatility and the 0.6x P/B. Macro overlay is context only with no adverse country risk.",
    "veto": {"code": "governance", "reason": "Outside advisor holds board nomination rights and warrants; formed via a biotech shell merger (10-Q https://www.sec.gov/Archives/edgar/data/2078856/000119312526450174/purr-20260930.htm)."}
  },
  "thesis": "PURR is a leveraged single-token treasury vehicle with no durable operating returns, no computable fair value and dilution risk below NAV, so it fails the good-business mandate.",
  "rationale": "No operating moat, earnings are token marks, fair value and FCF unavailable, governance concerns and a broken price trend. Even at a discount to book the outcome is a bet on HYPE, not a quality business. AVOID; no size.",
  "price_at_decision": 7.42,
  "price_date": "2026-12-04",
  "research_note": "research/PURR/2026-12-07.md",
  "triggers": [
    {"text": "Staking revenue becomes a material recurring operating profit (operating income positive excluding token revaluation) for two consecutive quarters.", "check": null},
    {"text": "ROIC (TTM) falls below 10%, confirming the returns were token marks.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Short interest rises above 20% of float.", "check": {"source": "statistics", "field": "shortFloat", "op": ">", "value": 20}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 12.33, "basis": "HYPE recovers and the stock returns to its recent swing high of 12.33 [HI] as the P/B discount narrows toward 1x [RA]."},
    "base": {"probability": 0.4, "target_price_12m": 7.42, "basis": "P/B stays near 0.6x [RA] with NAV flat; buybacks offset facility dilution, so the price holds near the last close; no mechanical fair value exists to anchor otherwise [factsheet Fair value]."},
    "bear": {"probability": 0.35, "target_price_12m": 3.01, "basis": "A HYPE drawdown plus dilution below NAV takes the stock back to its 52-week low of 3.01 [HI], consistent with -39.1% 3-month momentum [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: no operating moat, earnings are token marks, fair value is uncomputable and governance is weak; a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
