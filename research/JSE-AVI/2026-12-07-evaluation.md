# Evaluation: AVI Limited (JSE:AVI) — 2026-12-07
## Bear case
The stock is down 18.8% over 12 months and sits 8.4% below its 200-day average, so the market is pricing a margin peak [Likely]. ROCE fell from 55.1% to 53.5% over the last year and is 3.1pp below its 2-year high. Management cited rising energy costs and competitive pressure in H2 2026 [Likely]: that could be the start of erosion from a record operating margin of 22.9%, not a plateau [Guessing]. The rand fell about 9% against the dollar over 3 months (macro overlay), which cuts the USD value of the position directly and may raise imported input costs; pass-through is unverified [Likely]. There is no mechanical fair value (no ZAR FX rate), so the discount rests only on own-history multiples, which a de-rating can make look cheap [Certain]. Results are due Dec 14 [Certain]. Segment and geographic mix are [data unavailable].

## Bull case
This is a rare-quality staples business: ROIC 35.7%, ROE 45.7%, operating margin 22.9% and FCF margin 17.8%, all higher than in FY2022 [Certain]. Over the last 12 months ROIC and operating margin are flat to up and FCF margin rose 3.7pp, so the ROCE dip looks like a plateau at a high level, not a break [Likely]. The balance sheet is strong (net debt/EBITDA 0.40x, Altman Z 8.11) and shares are flat, with a special dividend declared [Likely]. Yet P/E 11.2x, EV/EBITDA 7.0x and P/FCF 9.9x are all below their 5-year minimums, and the FCF yield is 10.13% [Certain]. Beta of 0.19 makes it a diversifier [Certain]. A return to even the bottom of its own multiple range would re-rate the shares [Likely].

## Decision
```json
{
  "ticker": "JSE:AVI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds none of ROIC, operating margin or FCF margin falling; ROCE alone slipped (55.1% -> 53.5% TTM) while ROIC and operating margin are flat to up and FCF margin rose 3.7pp [RA-T, IS-T, CF-T]; management attributed H2 2026 pressure to energy costs and competition while headline earnings still rose (https://stockanalysis.com/quote/jse/AVI/transcripts/589611-h2-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Margin peak: energy, input-cost and competitive pressure flagged in H2 2026 turn the ROCE dip into falling operating margin at the Dec 14 results. The rand slide (macro overlay, FRED DEXSFUS) is adverse country risk but not the key risk: it hits the USD translation and possibly input costs, while the thesis rests on ZAR returns, and pass-through is unverified.",
    "veto": null
  },
  "thesis": "A high-return, lowly levered South African staples franchise trading below its own 5-year multiple range despite flat-to-rising returns.",
  "rationale": "Quality and balance sheet are excellent and multiples sit below 5-year lows, but there is no mechanical fair value, the price trend is down, ROCE has slipped, and results land Dec 14. Scorecard conviction below the buy bar, so AVOID; watch for a lower price or results that confirm margins hold.",
  "price_at_decision": 8516.0,
  "price_date": "2026-12-04",
  "research_note": "research/JSE-AVI/2026-12-07.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 28%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 28}},
    {"text": "Operating margin (TTM) falls below 19%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 19}},
    {"text": "FCF margin (TTM) falls below 11%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 11}},
    {"text": "Net debt/EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 9733, "basis": "Margins hold at the Dec 14 results and P/E returns to its 5y median of 12.8x [RA] on TTM earnings."},
    "base": {"probability": 0.5, "target_price_12m": 9353, "basis": "Returns stay flat (ROIC 35.7% TTM [RA-T]) and P/E recovers to its 5y minimum of 12.3x [RA]; no mechanical fair value exists to reconcile against (no ZAR FX rate)."},
    "bear": {"probability": 0.25, "target_price_12m": 7831, "basis": "Energy and competitive pressure (H2 2026 transcript) erode the 22.9% operating margin [IS] and the shares revisit the 52-week low of 7,831 [HI]."}
  },
  "entry_price": 7831,
  "entry_basis": "No base fair value exists (no ZAR FX rate), so anchored on the 52-week low of 7,831 [HI], where the discount to the 5y P/E and EV/EBITDA minimums [RA] would be wider; re-research there, never an automatic buy.",
  "replaces": null,
  "replacement_reason": null
}
```
