# Evaluation: Toyo Suisan Kaisha, Ltd. (TYO:2875) — 2026-12-19
## Bear case
The return step-up may be partly cyclical: ROIC rose from 11.4% in FY2022 to 24.4% TTM and gross margin from 25.0% to 31.3% [Certain], and the note says part may be input-cost relief that could reverse [Guessing]. If costs turn, margins can fall back toward FY2023 levels (operating margin 9.2%) and P/E 14.8x becomes a multiple on peak earnings [Likely]. ROIC was flat over the last year (+0.6pp) and sits below its 2-year high of 25.6% [Certain]. EV/Sales (89% of its range) and P/B (100%) are already at the top of their 5-year ranges [Certain]. The price has risen 15.9% in three months to 5.5% above its 200-day average; a slowdown would de-rate it [Likely]. Base fair value upside has narrowed to +13.0% [Certain]. The US share of revenue is unquantified and the yen move is unverified, so currency translation risk is unsized [Likely].
## Bull case
Net cash (net debt/EBITDA -2.22x), Altman Z 9.36 and Piotroski 7 [Certain]. ROIC is 24.4%, and operating margin of 16.6% and FCF margin of 11.5% are both at their 2-year highs; FCF margin was 6.1% a year earlier [Certain]. P/FCF of 16.8x is below its 5-year minimum, P/E sits at the 14% position of its range, and both are well below the peer medians [Certain]. The reverse DCF implies only 2.2% year-1 revenue growth [Certain]. Buybacks cut the share count 2.66% YoY and the FCF yield is 5.96% [Certain]. The trend is healthy: above the 50- and 200-day averages and ahead of SPY over 3 and 6 months, with RSI 50.7, not overextended [Certain]. Beta of 0.25 makes it a low-correlation defensive [Certain].
## Decision
```json
{
  "ticker": "TYO:2875",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Over the last year ROIC is flat (+0.6pp) and ROCE, operating margin and FCF margin are rising; over 3 years all are rising or flat [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Margins and ROIC partly reflect input-cost relief and could revert toward FY2023 levels if commodity costs rise, turning a low P/E into a peak-earnings multiple and de-rating a price that has run up. Yen translation of the US business is a secondary risk: the macro overlay rates macro as context only and found no verified adverse yen move.",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC Japanese noodle and food maker with rising rolling margins trades below its own 5-year minimum P/FCF, low in its P/E range and well below peers, pricing little growth.",
  "rationale": "Fundamentals keep improving: rolling operating and FCF margins are at 2-year highs and the balance sheet is net cash. The price has risen since the last review, narrowing upside, but P/FCF is below its 5-year floor. Held at its current size; no new evidence argues for adding or trimming.",
  "price_at_decision": 11290.00,
  "price_date": "2026-12-18",
  "research_note": "research/TYO-2875/2026-12-19.md",
  "entry_price": null,
  "entry_basis": "The position is held at conviction 4; price is not the obstacle to holding it, so no entry price is set.",
  "triggers": [
    {"text": "TTM ROIC falls below 18%, giving up most of the rise from 11.4% in FY2022 to 24.4%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 18}},
    {"text": "TTM operating margin falls below 13%, back under the FY2024 level of 13.6%, showing the margin gains were input-cost relief.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 13}},
    {"text": "TTM gross margin falls below 28%, under the FY2024 level of 28.7%, signalling lost pricing power.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 28}},
    {"text": "TTM FCF margin falls below 6%, back to the level of a year earlier, showing the cash recovery was transitory.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 6}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 14247.14, "basis": "Margins hold and the P/E returns toward its 5y median of 17.1x [RA], consistent with the mechanical bull fair value [IS,BS,CF,RA,ST,HI]."},
    "base": {"probability": 0.5, "target_price_12m": 12759.14, "basis": "Earnings stay near TTM levels and P/FCF moves back from below its 5y minimum of 17.9x [RA], in line with the mechanical base fair value [IS,BS,CF,RA,ST,HI]."},
    "bear": {"probability": 0.25, "target_price_12m": 8296.58, "basis": "Input-cost relief reverses and operating margin reverts toward the FY2023 level of 9.2% [IS], matching the mechanical bear fair value [IS,BS,CF,RA,ST,HI]."}
  }
}
```
