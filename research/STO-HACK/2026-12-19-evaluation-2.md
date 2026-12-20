# Evaluation: Hacksaw AB (STO:HACK) — 2026-12-19
## Bear case
Growth is decelerating fast: 2025 revenue grew 44%, Q3 2026 only 12% on weaker game mix and softer markets, and management gave no Q4 comment (Q3 transcript) [Likely]. A slot studio is hit-driven with low switching costs; operators can reallocate shelf space, so the 82.2% operating margin [IS] is not guaranteed [Likely]. The Direction change lines: ROIC sits 148.7pp below its 2-year high, ROCE fell 28.6pp in 12 months and operating margin is 2.5pp below its 84.7% high [RA-T, IS-T]; on a tiny capital base the ROIC/ROCE swings are mostly noise, but the TTM FCF margin also slipped 1.0pp, consistent with the mix slowdown [Likely]. Shares outstanding rose 11.65% YoY [ST], diluting per-share growth [Certain]. The price sits 23.6% below its 200-day average with -39.0% 3-month momentum [HI]: no trend support, and the mechanical fair value is flagged unreliable [Certain]. Licensing changes (Brazil) are a recurring regulatory risk [Likely].
## Bull case
The economics are exceptional and intact: operating margin 82.2%, FCF margin 81.8%, FCF/net income 105.2%, net cash at -0.73x EBITDA [IS, CF, ST] [Certain]. Q3 still grew revenue 12% and adjusted EBIT 15% with 19% more rounds, and long-term targets were reaffirmed (Q3 transcript) [Likely]. Yet the stock trades at P/E 7.8x against a peer median of 30.5x, EV/EBITDA 6.4x against 14.4x, and a 13.50% FCF yield [RA, ST] [Certain]. The reverse DCF says the price implies -13.1% revenue growth in year 1 [Likely]: the market prices a shrinking business while the latest quarter still grew. No market is above ~10% of revenue, so a single regulatory reset (Brazil, called immaterial) is contained [Likely]. Cash returns and a buyback support the floor [Likely]. Even with the fair value set aside as unreliable, a modest multiple re-rating on flat earnings gives meaningful upside [Guessing].
## Decision
```json
{
  "ticker": "STO:HACK",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags the TTM FCF margin down 1.0pp to 81.8% [CF-T,IS-T]; operating margin is flat (+0.8pp) and Q3 2026 revenue still grew 12% with adjusted EBIT up 15%; management attributed the slowdown to game mix and softer markets and reaffirmed long-term targets (https://stockanalysis.com/quote/sto/HACK/transcripts/541499-q3-2026/), with the balance sheet net cash.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Growth stalls because new releases fail to land (hit-driven content, low operator switching costs), turning the Q3 slowdown into flat or falling revenue, as the reverse DCF's -13.1% already implies; macro is context only, no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash, 80%+ margin slot studio priced at 7.8x earnings as if revenue will shrink, while the latest quarter still grew.",
  "rationale": "Quality and cash generation are outstanding and the price embeds decline, but growth has slowed sharply with no Q4 visibility, the moat is narrow in a hit-driven business, dilution is high and there is no trend support. The scorecard sets the conviction; below 4 it is an AVOID.",
  "price_at_decision": 54.65,
  "price_date": "2026-12-18",
  "research_note": "research/STO-HACK/2026-12-19.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 75%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 75}},
    {"text": "FCF margin (TTM) falls below 65%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 65}},
    {"text": "Net debt/EBITDA turns positive above 0.5x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0.5}},
    {"text": "Quarterly revenue growth YoY below 5% in two consecutive quarters (growth stalls, not lumpy)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 85.0, "basis": "Q4 and Q1 confirm the mix effect was temporary and the P/E re-rates partway toward the peer median 30.5x [RA] on TTM earnings, still a discount; DCF fair value (unreliable flag) is ignored."},
    "base": {"probability": 0.5, "target_price_12m": 65.0, "basis": "Growth settles near the Q3 12% pace (Q3 transcript) and the P/E edges up from 7.8x [RA] while the FCF yield of 13.50% [ST] stays well above peers; set from multiples, not the unreliable DCF."},
    "bear": {"probability": 0.25, "target_price_12m": 45.0, "basis": "Revenue shrinks as the reverse DCF's -13.1% implies [fact sheet fair value] and earnings fall at an unchanged 7.8x P/E [RA]."}
  },
  "entry_price": 50.0,
  "entry_basis": "Fair value is flagged unreliable, so base x 0.85 is unusable; 50.0 is where the scenario-weighted 12-month value (65.0) sits 30% above the price, the scorecard's top valuation band (upside_bands, CLAUDE.md), which takes this same evidence to conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
