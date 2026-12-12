# Evaluation: Hafnia Limited (OSL:HAFNI) — 2026-12-12
## Bear case
Hafnia is a day-rate price-taker with no downcycle moat [Likely]. The 3-year direction is down: ROIC 7.0pp and ROCE 10.0pp below their 2-year highs, operating margin 5.4pp below, and FCF margin fell from 23.2% to 20.4% over the last year even as margins recovered, because fleet spending is absorbing cash (FCF conversion 76.5% TTM vs 134.4% in FY2025) [Certain]. That decline is the rate cycle normalising from the FY2022-FY2024 peak, not lost share, but it can resume [Likely]. The stock prices in strong earnings: P/E 6.6x is 35% above the peer median and well above its 5y median of 3.9x; P/FCF and P/B sit above their 5y maxima [Certain]. After a +60.3% year and 13.8% above the 200-day average, a softer rate tape would de-rate it toward peer and own-history multiples [Likely]. No mechanical fair value is computable, so there is no valuation anchor [Certain].
## Bull case
The balance sheet is strong: net debt/EBITDA 0.87x, Piotroski 7, Altman Z 2.98 [Certain]. Earnings are recovering from the FY2025 dip: TTM ROIC 19.0% vs 10.3% a year earlier and operating margin 23.5% vs 15.1% [Certain]. Management reported Q4 coverage near $55,000/day and a strong winter outlook on the Q3 call [Likely]. FCF yield is 11.07% and the share count is flat, so cash returns are large, including the proposed distribution of the TORM stake [Likely]. The trend is healthy: above the 200-day average, not overextended, RSI 51.3, and beating SPY by +33.4pp over 6 months [Certain]. EV/EBITDA at 6.7x sits only 19% up its 5y range [Certain].
## Decision
```json
{
  "ticker": "OSL:HAFNI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year falls in ROIC, operating margin and FCF margin are the clean-tanker rate cycle normalising from its FY2022-FY2024 peak with the balance sheet intact (net debt/EBITDA 0.87x [ST]); TTM ROIC and operating margin are rising again over the last year [RA-T, IS-T], and the FCF-margin dip reflects fleet spending (FCF conversion 76.5% TTM) [CF-T].",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Product-tanker day rates normalise, cutting earnings while the stock trades at a premium to peers and above its own 5y median P/E; the extended price (+60.3% in 12 months) would de-rate if growth slows. Likely within 12 months given the cycle. Macro overlay is context-only with no adverse country risk.",
    "veto": null
  },
  "thesis": "A well-financed product-tanker operator earning near-peak cyclical returns, priced at a premium to peers with no structural moat.",
  "rationale": "Strong balance sheet and trend, but earnings are cyclical with no moat, multiples sit above peers and own-history medians, and no fair value is computable. The scorecard does not reach the buy bar, so this is an AVOID; cash is an acceptable outcome.",
  "price_at_decision": 91.35,
  "price_date": "2026-12-11",
  "research_note": "research/OSL-HAFNI/2026-12-12.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Net debt / EBITDA rises above 2.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}},
    {"text": "FCF margin (TTM) falls below 12%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 106.0, "basis": "Q4 coverage near $55,000/day and a strong winter outlook [transcript, OV] sustain earnings and the price retests its 52-week high of 106.00 [HI]."},
    "base": {"probability": 0.45, "target_price_12m": 82.0, "basis": "Rates ease modestly and the P/E drifts from 6.6x toward the peer median of 4.9x [RA, peers], taking the price back near its 200-day average of 80.25 [HI]; no mechanical fair value exists to reconcile against."},
    "bear": {"probability": 0.30, "target_price_12m": 54.0, "basis": "Rates normalise and P/E returns to its 5y median of 3.9x [RA] on TTM earnings, near the 52-week low of 51.70 [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the only obstacle: no mechanical fair value is computable and the returns are cyclical with no moat, so a lower price on today's evidence would not establish conviction 4; the scorecard's entry re-score applies.",
  "replaces": null,
  "replacement_reason": null
}
```
