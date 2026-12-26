# Evaluation: DLocal Limited (DLO) — 2026-12-26
## Bear case
Pricing power is eroding structurally: gross margin fell from 53.4% (FY2021) to 33.5% TTM and operating margin from 33.4% to 17.4%, down 3.4pp in the last 12 months and 4.0pp below its 2-year high [IS-T] [Certain]. Management concedes take rates are declining and relies on volume to offset it [Likely]. That is also what drives the direction changes: ROCE fell from 39.0% to 36.9% over the year and ROIC sits 3.6pp below its 2-year high, so volume growth is no longer lifting returns [Certain]. The FCF-margin rebound to 34.8% follows a negative FY2024, so it looks like settlement timing, not a better business [Guessing]. FX is the amplifier: the dollar is up about 5% over 3 months, the peso and real are weaker, and management already guided Q4 FX drag (macro overlay) [Likely]. With 48.84% insider ownership and 15.14% short interest, governance and crowding add risk [Certain].
## Bull case
Volume is compounding: TPV rose 77% year on year, the 8th consecutive quarter of 50%+ growth, and operating profit grew 37% in Q3 [Likely]. Returns stay high, with TTM ROIC 35.1% and ROE 40.7%, on a net-cash balance sheet (net debt/EBITDA -3.75x) [Certain]. Cash conversion is exceptional: FCF margin 34.8%, FCF/NI 232.5%, FCF yield 13.75% [Certain]. The stock trades below its 5-year minimum on every multiple (P/E 17.5x vs a 34.4x median, EV/EBITDA 11.2x) [Certain], and the reverse DCF implies -17.5% revenue growth in year 1, which reported volume contradicts [Likely]. Buybacks are shrinking the share count by 1.52% a year [Certain]. If FX drag proves a Q4 one-off and margins hold near 17%, the multiple only needs to return toward its 5-year low for a solid gain [Guessing].
## Decision
```json
{
  "ticker": "DLO",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, net-cash emerging-market payments platform trading below its 5-year multiple range, but with structural take-rate erosion compressing margins and FX amplifying it.",
  "rationale": "Cheap and cash-generative, but the margin decline is structural take-rate erosion rather than a one-off, the stock is below its 200-day average, and FX headwinds are rising. Good but not compelling: AVOID until the price discounts the margin risk further.",
  "price_at_decision": 12.94,
  "price_date": "2026-12-24",
  "research_note": "research/DLO/2026-12-26.md",
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "Gross margin fell from 53.4% (FY2021) to 33.5% TTM and operating margin from 33.4% to 17.4% [IS]; management says take rates are declining and volume offsets it (Goldman conference transcript, https://stockanalysis.com/stocks/dlo/transcripts/747080-goldman-sachs-communacopia-technology-conference-2026/). That is pricing pressure from large merchants, a structural trend; FX drag in Q3/Q4 is the temporary part on top.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Take-rate erosion outrunning volume growth, pushing TTM operating margin toward the 14% invalidation line. The adverse country risk (dollar up, BRL and MXN weaker, Q4 FX drag guided; macro overlay) is not the key risk on its own: it is largely priced at a below-5y-minimum multiple and TPV growth offsets much of it, but it accelerates the same margin break, and Argentine/Nigerian controls are an unsized tail.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 14% (income statement)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 14}},
    {"text": "TTM ROIC falls below 25% (ratios page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "TTM gross margin falls below 28% (income statement)", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 28}},
    {"text": "TTM FCF margin falls below 20% for two consecutive quarters (cash-flow page)", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 19.2, "basis": "FX drag proves a Q4 one-off and TPV growth (+77%) lifts earnings, so P/E re-rates from 17.5x toward the peer median 23.2x and beyond, still below its 5y median 34.4x [RA]; set from a multiple because the blended fair value is flagged unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 15.7, "basis": "Operating margin stabilises near 17.4% [IS-T] and P/E returns to its 5y minimum 21.2x [RA] on TTM earnings; well below the unreliable DCF base, which ignores the take-rate trend."},
    "bear": {"probability": 0.3, "target_price_12m": 9.6, "basis": "Take-rate erosion plus a stronger dollar push operating margin toward 14% and P/E compresses to about 13x on lower earnings; the macro overlay's small tilt toward bear (research/DLO/2026-12-26-macro.md) moves 5pp from base to this scenario."}
  },
  "entry_price": 10.6,
  "entry_basis": "Base fair value is flagged unreliable, so not base x 0.85; anchored instead near the 52-week low of 10.64 [HI], where the P/E would sit around its bear-case multiple and the discount would cover the structural margin risk.",
  "replaces": null,
  "replacement_reason": null
}
```
