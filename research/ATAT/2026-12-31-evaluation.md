# Evaluation: Atour Lifestyle Holdings (ATAT) — 2026-12-31
## Bear case
The fall to the entry level has no company cause: no earnings reaction in the last 10 sessions and no news since Q3 results, so this is a drift from the 42.47 high of 2026-12-11, not a mispricing event [Certain]. Cash quality is slipping: rolling FCF margin fell from 20.9% to 18.4%, 6.4pp under its 2-year high, and FCF conversion dropped from 264.1% in FY2023 to 118.6% as the mix shifts to retail, where management guided a slightly lower net margin on mix and tax [Likely]. ROIC is 11.4pp below its 45.5% high and operating margin 2.1pp under its high [Certain]. There is no mechanical fair value (no CNY rate), so the discount rests only on multiples below their own 5-year minimum, which a China consumer slowdown or a US-listing scare could keep compressed [Likely]. Short interest rose 26.7% in a month [Certain].
## Bull case
An asset-light, net-cash (-1.73x net debt/EBITDA) hotel franchisor earning 34.0% ROIC and 52.2% ROCE, both up over the last year [Certain]. Q3 revenue rose 30.5% and full-year guidance is 33%-35%, with retail guidance raised to 50%-55% (earnings-call transcript headline, /stocks/atat/transcripts/736925-q3-2026/) [Likely]. Yet it trades at 17.5x P/E and 10.0x EV/EBITDA, below the bottom of its own 5-year ranges (21.2x, 14.0x) and about half the peer median, with a 6.75% FCF yield [Certain]. Buybacks cut the share count 1.50% and a cash dividend was added [Certain]. The trend is intact: 5.6% above the 200-day average, 50-day 6.0% above the 200-day, +18.4pp versus SPY over 3 months, RSI 39.5 cooled off [Certain]. The ROIC gap to its high reflects the one-off FY2023 spike, not erosion [Likely].
## Decision
```json
{
 "ticker": "ATAT",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "thesis": "A net-cash, high-return Chinese hotel franchisor growing revenue around 30% trades below its own 5-year minimum P/E and EV/EBITDA, if rollout and retail growth hold while cash conversion settles above 100%.",
 "rationale": "Quality and net cash are real and multiples sit below their own 5-year minimum, but the fall to the entry level has no company cause, cash conversion is slipping, and with no mechanical fair value the scenario upside is modest; the scorecard gives conviction 3. Good but not compelling: AVOID, no position.",
 "price_at_decision": 37.21,
 "price_date": "2026-12-30",
 "research_note": "research/ATAT/2026-12-31.md",
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Python flags FCF margin falling over 1 year (20.9% to 18.4%) and ROIC over 3 years. ROIC rose 6.2pp in the last year and its 45.5% high followed the FY2023 spike; the FCF dip tracks the shift to retail, where management guided a slightly lower net margin on revenue mix and tax (Q2 transcript headline, /stocks/atat/transcripts/667938-q2-2026/), while revenue grew 30.5% in Q3 and conversion stays above 100% [CF-T, RA-T].",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "A slowdown in Chinese mid-to-upscale travel demand that stalls hotel openings and RevPAR, turning the multiple compression into an earnings decline; the macro overlay found China country risk stable (CNY flat, no official event touching the business), so it is not an adverse country-risk event today, but China consumer demand is the core of this risk.",
  "veto": null
 },
 "triggers": [
  {"text": "TTM ROIC falls below 25%, showing the asset-light returns are eroding beyond the FY2023 normalisation.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
  {"text": "TTM operating margin falls below 19%, showing franchise economics or retail mix are compressing profitability.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 19}},
  {"text": "TTM FCF margin falls below 14%, showing cash conversion is breaking down rather than settling.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
  {"text": "Net debt/EBITDA (debt less cash and short-term investments, ratios page) rises above 0x, ending the net cash position."}
 ],
 "scenarios": {
  "bull": {"probability": 0.25, "target_price_12m": 47, "basis": "P/E re-rates toward its 5y minimum of 21.2x [RA] on TTM earnings that keep growing with the 33%-35% revenue guidance (Q3 transcript headline)."},
  "base": {"probability": 0.5, "target_price_12m": 42, "basis": "P/E holds near 17.5x [RA] while earnings grow with hotel rollout, taking the price back to the 6-month high area of 42.47 [HI]."},
  "bear": {"probability": 0.25, "target_price_12m": 30, "basis": "China demand slows and the FCF margin slide continues [CF-T], the multiple stays below its 5y range and the price returns to the 52-week low of 30.07 [HI]."}
 },
 "entry_price": 30.07,
 "entry_basis": "No base fair value (no CNY rate), so the default margin-of-safety anchor is unavailable: the 52-week low of 30.07 [HI], where the probability-weighted scenario value implies a discount wide enough for the scorecard to reach conviction 4 on this same evidence.",
 "replaces": null,
 "replacement_reason": null
}
```
