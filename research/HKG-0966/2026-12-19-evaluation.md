# Evaluation: China Taiping Insurance Holdings (HKG:0966) — 2026-12-19
## Bear case
The cheapness is an earnings mirage. ROE jumped from 10.0% (FY2024) to 28.9% TTM, most of it in FY2025 and the TTM period alongside strong investment markets, so the 1.8x P/E sits on peak, mark-driven profits [Likely]. On book, the stock is not cheap against its own history: P/B 0.5x is above its 5-year maximum of 0.4x [Certain]. The price has fallen 21.4% in 3 months and sits 18.4% below its 200-day average with no company disclosure explaining it [Certain]; an unexplained slide in a state-owned mainland insurer can precede a reserve, investment-loss or regulatory surprise [Guessing]. China policy rate, currency and regulation are all unverified in the macro overlay, not benign [Certain]. Operating and FCF margins, share count and capital returns are [data unavailable], so durability cannot be tested before results around Mar 25, 2027 [Certain].
## Bull case
Even after normalisation the stock looks inexpensive: P/E 1.8x against a peer median of 7.0x and P/B 0.5x against 1.3x for AIA, China Life and PICC [Certain]. The mechanical base fair value of 19.11 HKD is above the 16.31 close, with the best method (P/B + sustainable ROE) at 21.45 [Certain]. ROIC rose to 14.8% TTM and is still rising on the rolling 12-month view, with no direction change flagged [Certain]. Leverage fell from 5.06x to 2.35x net debt/EBITDA (site definition) and float cash conversion is far above net income [Certain]. No earnings-type reaction occurred in the last 10 sessions, so the fall looks like sector or China/HK sentiment rather than broken fundamentals [Guessing]. A state-owned national brand gives distribution scale [Likely].
## Decision
```json
{
  "ticker": "HKG:0966",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no falling ROE/ROIC: ROIC 14.8% TTM vs 5.5% a year earlier, rising [RA-T]; margins are [data unavailable] for an insurer.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "The FY2025/TTM ROE surge (28.9% vs 10.0% in FY2024 [RA]) is investment-driven and reverses, so the low P/E is on peak profits; the unexplained 21.4% 3-month fall [HI] may be the market pricing that. China country risk (policy rate, regulation) is unverified in the overlay with no adverse event found, so it is not the key risk; earnings normalisation is.",
    "veto": null
  },
  "thesis": "A state-owned mainland insurer optically cheap on P/E, but on earnings that look like an investment-market peak and with an unexplained slide in the price.",
  "rationale": "The low P/E rests on an ROE spike likely driven by investment markets; P/B is above its own 5-year range, there is no moat edge, and the fall is unexplained. The scorecard does not reach the buy bar, so no position; cash is acceptable.",
  "price_at_decision": 16.31,
  "price_date": "2026-12-18",
  "research_note": "research/HKG-0966/2026-12-19.md",
  "triggers": [
    {"text": "ROE falls below 12%, showing the FY2025 surge was a one-off investment gain.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net debt/EBITDA (site definition) back above 4x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 4}},
    {"text": "FCF conversion falls below 150% of net income (cash-flow and income-statement pages) at the FY2026 results."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 23.02, "basis": "ROE holds near TTM levels and the stock re-rates to the P/B + sustainable ROE bull value of 23.02 HKD [fact sheet fair value; RA]."},
    "base": {"probability": 0.45, "target_price_12m": 19.11, "basis": "Earnings partly normalise and the stock reaches the mechanical base fair value of 19.11 HKD (P/B+ROE 67%, P/E 33%) [fact sheet fair value]."},
    "bear": {"probability": 0.35, "target_price_12m": 12.58, "basis": "ROE reverts toward the pre-2025 run-rate of 10.0% [RA] and the price falls to the mechanical bear value of 12.58 HKD; weighted up because the 21.4% 3-month fall [HI] is unexplained."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: no moat and an earnings base that looks like an investment-market peak (ROE 28.9% TTM vs 10.0% FY2024 [RA]) keep the scorecard short of 4; a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
