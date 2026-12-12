# Evaluation: Powszechny Zaklad Ubezpieczen (WSE:PZU) — 2026-12-12
## Bear case
Returns are rolling over: ROIC fell from 19.3% to 14.4% over the last 12 months, 5.4pp below its 2-year high, and ROE is 17.3% TTM vs 20.3% in FY2025 [Certain]. The Direction change is driven by own-damage motor pricing pressure plus weather losses, and management does not expect quick improvement in motor [Likely]. The multiple already prices the peak: P/E 9.5x and P/B 1.6x both sit above their 5-year maximum [Certain], so if ROE slips back toward 13% the earlier-cycle multiple applies and the P/E method points to 55.51 [Guessing]. Capital needs are rising (up to PLN 3 billion of subordinated bonds for higher requirements) and Polish tax or bank-regulation change, including the Pekao/holding structure, is unquantified and unverified by any official source [Likely]. No filing explains the recent dip [Guessing]. Piotroski F is only 4 [Certain].

## Bull case
PZU is Poland's largest insurer with scale, distribution and brand in a concentrated market, and life, health and protection growth diversifying away from motor [Likely]. Even after the fade, ROE of 17.3% is high for an insurer, solvency was 241% at June 30, and the share count is flat [Certain]. Against peers it is cheap: P/E -36%, P/B -28%, EV/EBITDA -33%, and EV/EBITDA sits at 27% of its own range [Certain]. Mechanical base fair value is 77.17 PLN, above the 64.90 close [Certain]. Motor pricing and weather are cyclical underwriting pressures, not lost share, and non-motor mass is guided back toward historical margins [Likely]. Beta of 0.26 makes it a diversifier [Certain]. The fall coincided with Q3 results that management framed as pressure, not a break [Likely].

## Decision
```json
{
  "ticker": "WSE:PZU",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC/ROE fade comes from own-damage motor pricing pressure and weather losses (Q3 2026 call, https://stockanalysis.com/quote/wse/PZU/transcripts/543303-q3-2026/), a cyclical underwriting squeeze with solvency 241% intact and non-motor mass guided back toward historical margins; not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Motor underwriting softness persists and ROE drifts toward the low teens, de-rating a stock already above its 5y P/E and P/B max. Polish tax/bank-regulation change is adverse but unverified (macro overlay 2026-12-12): it is a secondary risk, not the key one, because management says no change has taken effect and no official source confirms one.",
    "veto": null
  },
  "thesis": "Poland's dominant insurer earning high-teens ROE at a peer discount, but returns are fading from a peak while the multiple sits above its own history.",
  "rationale": "Quality is good and the peer discount real, but ROIC is falling, the multiple is above its 5-year range and the dip has no clear overreaction signal; the scorecard does not reach the buy bar. Cash is acceptable.",
  "price_at_decision": 64.90,
  "price_date": "2026-12-11",
  "research_note": "research/WSE-PZU/2026-12-12.md",
  "triggers": [
    {"text": "ROE TTM falls below 14% (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "ROIC TTM falls below 12% (statistics page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Shares change YoY above 3% (dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Group solvency ratio below 200% in a company quarterly report, or a dividend cut forced by capital needs"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 81.31, "basis": "Motor pricing stabilises and ROE holds in the high teens, so P/B + ROE fair value is earned: the fact sheet's bull fair value 81.31 [IS,BS,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 70.00, "basis": "ROE settles near 17.3% TTM [RA] with motor pressure lingering (Q3 call); price recovers part of the way to the 77.17 base fair value but the above-max P/E [RA] caps the re-rating, so below base fair value."},
    "bear": {"probability": 0.25, "target_price_12m": 51.90, "basis": "ROE fades toward 13% and the earlier-cycle multiple returns, matching the fact sheet's bear fair value 51.90 and the P/E method's 55.51 range [RA,IS]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the falling ROIC [RA-T] and the medium key risk keep the scorecard below the buy bar even with full valuation points, and the valuation file's base 77.17 x 0.85 sits above today's close; a lower price alone would not change the decision.",
  "new_evidence": {"type": "price_move", "text": "Price fell more than 10% since the 2026-11-08 decision to 64.90 on 2026-12-11, and Q3 2026 results were published on 2026-11-19."},
  "replaces": null,
  "replacement_reason": null
}
```
