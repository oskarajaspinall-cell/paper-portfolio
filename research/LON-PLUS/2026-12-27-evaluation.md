# Evaluation: Plus500 Ltd. (LON:PLUS) — 2026-12-27
## Bear case
The price already assumes a re-rating: P/E 12.2x sits above its 5y maximum of 12.0x (median 6.2x), and P/B 5.7x and P/FCF 11.5x are near their 5y highs and above peers [Certain] [RA]. Meanwhile the economics are compressing: operating margin fell from 53.0% (FY2021) to 40.3% TTM, down 2.1pp in the last 12 months and 4.8pp below its 2-year high; FCF margin fell to 34.7%, 17.7pp below its 2-year high, and FCF conversion dropped to 101.6% [Certain] [IS, CF-T]. That direction change says growth (US expansion, futures, prediction markets) is being bought with margin [Likely]. Revenue follows retail trading volatility, and retail CFD regulation is a standing risk [Likely]. The trend is broken: price is 9.3% below its 200-day average with 6-month momentum -25.6% [Certain] [ST, HI]. No mechanical fair value could be computed, so there is no measurable discount to lean on [Certain].
## Bull case
This is an exceptionally profitable, debt-free franchise: ROIC 45.2% and ROE 47.4% TTM, with ROIC rising over the last 12 months from 39.9% [Certain] [RA-T]. H1 2026 was a record half, with revenue up 12% and non-OTC revenue up 30%, driven by the US business [Likely] (transcript, /quote/lon/PLUS/transcripts/558828-h1-2026/). The margin slide looks like the cost of building the US and exchange-traded lines, not lost share [Guessing]. Capital returns are real: shares fell 4.75% YoY and the FCF yield is 8.66% [Certain] [ST]. P/E is 20% below the peer median of 15.3x [Certain] [RA]. Beta is 0.33 and the price has recovered from the 2,940 low of 2026-10-02 to back above its 50-day average [Certain] [HI].
## Decision
```json
{
  "ticker": "LON:PLUS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A high-return, debt-free retail broker funding US and exchange-traded growth with margin, priced above its own historical multiples and in a broken trend.",
  "rationale": "Quality is excellent, but operating and FCF margins are still falling, the P/E sits above its 5y range, the price is below its 200-day average and no fair value is computable. No discount and no trend strength: good but not compelling, so AVOID.",
  "price_at_decision": 3590.00,
  "price_date": "2026-12-24",
  "research_note": "research/LON-PLUS/2026-12-27.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating and FCF margin declines coincide with investment in the US expansion, futures and prediction markets while revenue grew (record H1 2026, revenue up 12%, non-OTC up 30%, transcript /quote/lon/PLUS/transcripts/558828-h1-2026/); ROIC rose over the last 12 months and the balance sheet has no debt [RA-T, ST]. Evidence is only partial: no primary source splits the cost.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating from a P/E above its 5y maximum if trading activity normalises or US expansion keeps compressing margins, or a regulatory tightening of retail CFDs. The macro overlay finds no adverse country risk, so country risk is not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 30%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "Operating margin (TTM) falls below 35%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 35}},
    {"text": "FCF margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Buybacks stop: shares outstanding change YoY turns positive", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.30, "target_price_12m": 4500, "basis": "US growth lifts earnings and P/E moves toward the 15.3x peer median [RA], since no fair value is computable on the fact sheet."},
    "base": {"probability": 0.45, "target_price_12m": 3530, "basis": "P/E settles at its 5y maximum of 12.0x [RA] on flat TTM earnings as margin compression offsets revenue growth [IS-T]."},
    "bear": {"probability": 0.25, "target_price_12m": 2780, "basis": "P/FCF de-rates to the 8.9x peer median [RA] as FCF margin keeps falling from 34.7% [CF-T]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
