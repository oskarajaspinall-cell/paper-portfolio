# Evaluation: Vietnam Dairy Products JSC (HOSE:VNM) — 2026-12-19
## Bear case
The stock is in a downtrend (-11.6% vs the 200-day, 12-month change -17.3%) and the note could not confirm why it fell: the Q3 2026 report was unreadable, so the cause is unknown beyond an ex-dividend date and weak Vietnam sentiment [Guessing]. Cash conversion is slipping (FCF/NI 68.0% TTM vs 73.4% FY2025) and FCF margin is down over three years [Certain]. Over five fiscal years ROIC, operating and gross margin all fell; the last-12-month rebound (ROIC 45.2% to 51.6%) may be a cyclical milk-cost tailwind rather than a lasting recovery [Guessing]. Vietnam risk is unverified: VND, State Bank policy and dairy regulation were not checked, so part of the discount to peers (P/E 10.6x vs 25.6x) may be a fair country discount [Likely]. Ownership data (institutions 11.4%) hint at a thin float [Likely]. The DCF alone (base 52,312.23) sees no upside [Certain].
## Bull case
A net-cash (net debt/EBITDA -1.20x), high-return branded staple (ROIC 51.6% TTM, ROE 30.0%, gross margin 42.1%) trades below its 5-year minimum on every multiple: P/E 10.6x vs a 15.2x low, EV/EBITDA 6.2x vs an 8.7x low [Certain]. The recent direction is up, not down: operating margin rose from 15.7% to 18.1% and ROCE from 25.4% to 32.9% over the last 12 months, consistent with recovery from the FY2022-23 margin trough [Likely]. The reverse DCF implies only 1.9% year-1 revenue growth, so the price assumes near-stagnation for the category leader [Certain]. FCF yield is 7.13% with Altman Z 6.62 [Certain]. Low beta (0.36) and no results shock: the fall looks like sentiment plus an ex-dividend date, not a broken business [Likely]. Blended base fair value 62,865.77 sits above the price [Certain].
## Decision
```json
{
  "ticker": "HOSE:VNM",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "Vietnam's net-cash, high-ROIC dairy leader trades below its own 5-year multiple range while margins recover from the FY2022-23 trough.",
  "rationale": "The scorecard reaches 4, but this stock was AVOID 3 on 2026-12-12 and nothing has changed since: no new results (Q3 filed 2026-10-29), no guidance, and only a small drift lower plus an ex-dividend date. Same evidence, same verdict: the no-new-evidence veto holds it at 3.",
  "price_at_decision": 52000.0,
  "price_date": "2026-12-18",
  "research_note": "research/HOSE-VNM/2026-12-19.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is down over 3 years (-1.4pp), flat over the last 12 months (10.5% to 11.0%) while operating margin (15.7% to 18.1%) and ROIC (45.2% to 51.6%) rose [IS-T, RA-T]; the FY2023 FCF-margin low of 10.4% recovered to 12.9% in FY2024, so it oscillates with working capital and capex rather than showing lost share [CF].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "The rebound in margins proves cyclical (input costs) while domestic volumes stagnate, as the reverse DCF's 1.9% growth already hints; with cash conversion slipping (FCF/NI 68.0%) returns could fall back toward FY2022-23 levels. Vietnam country risk (VND, State Bank policy) is unverified in the overlay, not adverse, so it is an open item rather than the key risk; the 1.5% country premium is already in the fair value.",
    "veto": {"code": "no_new_evidence", "reason": "AVOID at conviction 3 on 2026-12-12; since then no new results (last filing Q3 2026 on 2026-10-29), no guidance and no verified news, only a modest price drift and an ex-dividend date on 2026-12-17."}
  },
  "triggers": [
    {"text": "Gross margin (TTM) falls below 38%.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 38}},
    {"text": "ROIC (TTM) falls below 35%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 35}},
    {"text": "FCF margin (TTM) falls below 8%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA turns positive above 1.0x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 72600.11, "basis": "Margin recovery holds and multiples return toward the 5y range (P/E 5y low 15.2x [RA]), matching the blended bull fair value 72,600.11 [valuation]."},
    "base": {"probability": 0.45, "target_price_12m": 62865.77, "basis": "Operating margin holds near 18.1% [IS-T] and part of the de-rating unwinds, at the blended base fair value 62,865.77 (DCF 67% + EV/EBITDA 33%) [valuation]."},
    "bear": {"probability": 0.30, "target_price_12m": 43553.21, "basis": "Margins revert, cash conversion keeps slipping (FCF/NI 68.0% [CF,IS]) and the market prices it on the DCF bear of 43,553.21 [valuation] with the Vietnam discount persisting."}
  },
  "entry_price": 50600.0,
  "entry_basis": "The default (valuation file: base 62,865.77 x 0.85) sits above today's price, so it can't be used; instead the 6-month low of 50,600.00 [HI] (2026-11-20). A close below it is a further fall since the 2026-12-12 verdict that a re-research must explain, alongside the Q4 results due Jan 29, 2027 [ST]."
}
```
