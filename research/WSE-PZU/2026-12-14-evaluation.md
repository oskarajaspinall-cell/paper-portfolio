# Evaluation: Powszechny Zaklad Ubezpieczen (WSE:PZU) — 2026-12-14
## Bear case
The Direction change is real: ROIC fell from 19.3% to 14.4% over the last 12 months, 5.4pp below its 2-year high, and ROE is 17.3% TTM vs 20.3% in FY2025 [Certain]. The Q3 call blamed own-damage motor pricing that lags claims inflation plus weather losses, with no quick fix expected, and called the life margin lift non-repeatable [Likely]. The dip followed those results; it looks like a re-pricing of fading returns, not an overreaction [Guessing]. The multiple still sits above its own history (P/E 9.6x vs a 5y max of 9.1x; P/B 1.6x vs 0.8x) [Certain], so ROE drifting toward the low teens would pull it toward the P/E method's 55.51 [Guessing]. Capital needs are rising (up to PLN 3 billion of subordinated bonds), and a possible CIT rise, bank contributions and the Pekao structure are unquantified and unverified by any official source [Likely]. Piotroski F is 4 [Certain].

## Bull case
PZU is Poland's largest insurer, with scale, distribution and brand in a concentrated market, and life and health growth diversifying it away from motor [Likely]. Even after the fade, ROE of 17.3% is high for an insurer, solvency was 241% at June 30 and the share count is flat [Certain]. It is cheap against peers: P/E -31%, P/B -28%, EV/EBITDA -46%, with EV/EBITDA at 27% of its own 5y range [Certain]. Base fair value of 77.17 PLN is above the 64.90 close [Certain]. Motor pricing and weather are cyclical underwriting pressures, not lost share, and the credit write-off was a single name [Likely]. A beta of 0.26 makes it a diversifier [Certain].

## Decision
```json
{
  "ticker": "WSE:PZU",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The ROIC/ROE fade comes from own-damage motor pricing lagging claims inflation, weather losses, a single corporate credit write-off and a non-repeatable life margin (Q3 2026 call, https://stockanalysis.com/quote/wse/PZU/transcripts/543303-q3-2026/). That is a cyclical underwriting squeeze plus one-offs with solvency of 241% intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Motor softness persists and ROE drifts toward the low teens, de-rating a stock whose P/E and P/B already sit above their 5y max. Polish tax/bank-regulation change (possible CIT rise, bank buffers, Pekao structure) is adverse but unverified (macro overlay 2026-12-14). It is a secondary risk, not the key one, because management says no change has taken effect and no official source confirms one.",
    "veto": {"code": "no_new_evidence", "reason": "AVOID at conviction 3 on 2026-12-12 at the same 64.90 close, on the same Q3 2026 results; the dip radar signal reports that same fall, so nothing has changed since."}
  },
  "thesis": "Poland's dominant insurer, earning a high-teens ROE at a peer discount, but its returns are fading from a peak while the multiple sits above its own history.",
  "rationale": "The dip follows Q3 results that showed real motor and weather pressure, so it is not an overreaction that leaves the case intact. ROIC is falling, the multiple is above its 5y range and the evidence is the same as the 2026-12-12 AVOID at conviction 3. Holding cash is an acceptable outcome.",
  "price_at_decision": 64.90,
  "price_date": "2026-12-11",
  "research_note": "research/WSE-PZU/2026-12-14.md",
  "triggers": [
    {"text": "ROE TTM falls below 14% (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "ROIC TTM falls below 12% (statistics page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "Shares change YoY above 3% (dilution)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Group solvency ratio below 200% in a company quarterly report, or a dividend cut forced by capital needs"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 81.31, "basis": "Motor pricing stabilises and ROE holds in the high teens, so the P/B + ROE value is earned: the fact sheet's bull fair value of 81.31 [IS,BS,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 70.00, "basis": "ROE settles near 17.3% TTM [RA] while motor pressure lingers (Q3 call). The price recovers part of the way toward the 77.17 base fair value, but the above-max P/E [RA] caps the re-rating."},
    "bear": {"probability": 0.25, "target_price_12m": 51.90, "basis": "ROE fades toward the low teens and the earlier-cycle multiple returns, in line with the fact sheet's bear fair value of 51.90 and the P/E method's 55.51 [RA,IS]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle. Falling ROIC [RA-T] and a medium key risk keep the scorecard below the buy bar, and the valuation file's base 77.17 x 0.85 already sits above today's close, so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
