# Evaluation: Hermès International (EPA:RMS) — 2026-12-19
## Bear case
The price fell for business reasons, not noise: Q3 growth slowed and ready-to-wear and accessories fell for the first time in years [Certain] (Reuters, 2026-10-22), with China footfall and currency flagged by management [Likely]. Returns are slipping: ROIC is down 2.5pp in 12 months to 52.1% and 11.2pp below its 2-year high; ROCE is down 2.9pp [Certain]. Even after a -44.6% year, the stock trades at a large premium to peers (P/E +62%, EV/EBITDA +72%) [Certain], and the reverse DCF still implies 19.1% year-one revenue growth against mid-single-digit constant-currency growth [Likely]. The fair value is flagged unreliable (DCF base 795.57 vs P/E base 2,114.48), so "cheap versus its own history" may simply be the end of a premium era [Guessing]. The trend is down: 22.7% below the 200-day average, 50-day below the 200-day [Certain]. Further China weakness could extend the de-rating [Likely].
## Bull case
This is among the best businesses in listed equity: gross margin 71.3%, operating margin 41.8% and stable, ROIC 52.1%, net cash at -1.42x EBITDA, no dilution [Certain]. The fall in ROIC reflects capacity investment and slower sales, not margin loss: operating margin is up 0.6pp over 12 months and FCF margin up 4.9pp to 31.4% with FCF conversion at 112.1% [Certain]. Revenue still grew 6% at constant currency through September in a sector in decline [Certain] (Q3 release). Every multiple sits below its own 5-year minimum (P/E 27.3x vs 44.9x min, P/FCF 24.3x vs 40.1x) and FCF yield is 4.12% [Certain]. If luxury demand returns to growth as Bain expects [Guessing], a partial re-rating toward the old range is large upside from an RSI-29.2 oversold level [Likely].
## Decision
```json
{
  "ticker": "EPA:RMS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A wide-moat, net-cash luxury compounder de-rated below its own 5-year multiple range, but still at a large peer premium with slowing growth and a falling price trend.",
  "rationale": "Quality is exceptional and the ROIC slide looks investment-driven, but value upside is thin, the fair value is unreliable, the price trend is down and China demand is unresolved. Nothing has changed since the 2026-11-21 AVOID at conviction 3 except a small price fall, so that verdict stands (no_new_evidence veto). Cash is acceptable.",
  "price_at_decision": 1172.00,
  "price_date": "2026-12-18",
  "research_note": "research/EPA-RMS/2026-12-19.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and ROCE are down over 12 months while operating margin is stable (+0.6pp to 41.8%) and FCF margin rose 4.9pp to 31.4% [IS-T, CF-T]; the note attributes the return decline to a bigger capital base from production and retail capacity investment and slower sales, with net cash intact (https://stockanalysis.com/quote/epa/RMS/transcripts/655488-q3-2026-tu/).",
    "moat": "wide",
    "key_risk": "medium",
    "key_risk_text": "A deeper or longer slump in Chinese luxury demand (the macro overlay's adverse country risk, which is the key risk here) turning constant-currency growth negative, so the premium multiple de-rates further toward the DCF range; the weak CNY could not be verified from official data.",
    "veto": {"code": "no_new_evidence", "reason": "AVOID at conviction 3 on 2026-11-21, under 30 days ago; since then no new results (latest TTM still 2026-06-30, next report Feb 12, 2027), no guidance change and a price fall well under 10%. The score crossing the buy line rests only on that small price move, so the earlier verdict stands."}
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 38%: pricing power is breaking.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 38}},
    {"text": "ROIC (TTM) falls below 45%: capacity investment is not earning its return.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 45}},
    {"text": "FCF margin (TTM) falls below 24%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 24}},
    {"text": "Constant-currency revenue growth turns negative for two consecutive reported quarters (company releases)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 1600, "basis": "Luxury demand returns to growth (Reuters/Bain, 2026-11-18) and the P/E re-rates part-way from 27.3x back toward its 5y minimum of 44.9x [RA]; set below the P/E method base 2,114.48 because peers still trade far lower."},
    "base": {"probability": 0.5, "target_price_12m": 1200, "basis": "Multiples hold near today's P/E 27.3x [RA] with mid-single-digit constant-currency growth (6% through September, Q3 release) and stable 41.8% operating margin [IS]; set from the current multiple, not the unreliable blend."},
    "bear": {"probability": 0.25, "target_price_12m": 950, "basis": "China weakness extends the de-rating toward the DCF method range (base 795.57, bull 1,137.93) as the reverse DCF's 19.1% implied growth proves unattainable [fact sheet Fair value]."}
  },
  "entry_price": 1049.93,
  "entry_basis": "valuation file: base 1,235.21 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
