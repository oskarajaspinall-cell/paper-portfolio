# Evaluation: Partners Group Holding AG (SWX:PGHN) — 2026-12-19
## Bear case
The cheap multiples may sit on earnings that are still falling. Performance income fell in H1 2026, profit dropped and the CEO was replaced [Certain] (WSJ/Reuters headlines, fact sheet). The Global Value SICAV withdrawal cap and its split test the evergreen franchise on which future fundraising depends [Likely]; the fee impact of the split is unverified [Guessing]. Operating margin is 59.7%, 2.5pp below its 2-year high of 62.2%, and down 1.1pp over the last year [Certain] [IS-T]: that is the performance-fee mix fading, and could persist if exits stay slow [Likely]. The 78.2% FCF margin and 162.8% FCF conversion reflect realisation timing and should not be extrapolated [Likely]. Leverage has risen from -0.03x to 1.76x net debt/EBITDA [Certain] [RA]. The price trades -18.3% below its 200-day average with the 50-day below the 200-day [Certain] [HI]: no trend support. P/B of 10.3x is well above peers [Certain].
## Bull case
A high-return, asset-light fee franchise: TTM ROE 75.4%, ROIC 28.4% (flat over the last year), operating margin 59.7% [Certain] [RA, IS]. The 5-year ROIC fall from 58.8% is normalisation from a FY2021 performance-fee peak, not a broken model [Likely]; ROCE has risen from 39.2% to 51.3% over the last 12 months [Certain] [RA-T]. H1 2026 brought record fundraising and management-income growth per the company's call [Likely] (transcript headline, fact sheet). The stock trades at 12.8x P/E and 11.7x EV/EBITDA, below its own 5-year minimums of 20.2x and 18.0x, and well below the 26.2x peer P/E median [Certain] [RA]. The reverse DCF implies only 0.5% year-1 revenue growth [Certain]. FCF yield is 12.78% and the share count is falling 1.06% [Certain] [ST]. Shareholders approved the fund split, removing one overhang [Likely]. Base fair value is 864.73 CHF [Certain].
## Decision
```json
{
  "ticker": "SWX:PGHN",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and operating margin fall mainly from lower performance income (H1 2026 drop, WSJ 2026-09-01 headline) while management income and fundraising grew (H1 2026 transcript headline); ROIC is flat over the last 12 months (28.8% to 28.4%) and ROCE rose [RA-T]. The evergreen withdrawal cap adds a franchise question, so temporary is a judgement, not proven.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Redemption caps on the evergreen funds damage the wealth-channel franchise, so fundraising and management fees stall while performance fees stay depressed, and the earnings base keeps falling under the low multiple. Macro is context only (overlay): no adverse country risk.",
    "veto": null
  },
  "thesis": "A high-return private-markets fee franchise trades below its own 5-year minimum multiples after a performance-fee drop and an evergreen-fund withdrawal cap, pricing almost no growth.",
  "rationale": "Scorecard conviction 4: very high returns, a moderate balance sheet and multiples below their own 5-year floors with the price implying almost no growth. The evergreen-fund gating and leadership change keep the key risk at medium, so the standard conviction-4 size, set by Python. Cash is at the floor, so it waits for funding or a valid swap.",
  "price_at_decision": 586.20,
  "price_date": "2026-12-18",
  "research_note": "research/SWX-PGHN/2026-12-19.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 55%, showing management fees, not just performance fees, are eroding.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 55}},
    {"text": "ROIC (TTM) falls below 20%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "Net debt/EBITDA rises above 3.0x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
    {"text": "Shares outstanding rise more than 3% year on year (dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 864.73, "basis": "Fundraising holds through the fund split and performance fees recover, moving the stock to the mechanical base fair value [fact sheet Fair value], still below the 5y minimum P/E of 20.2x [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 673.75, "basis": "Management income grows but performance fees stay subdued; the price moves to the DCF base leg [fact sheet Fair value], a partial re-rating from 12.8x P/E [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 527.96, "basis": "Evergreen outflows hit fundraising and earnings fall further, so the low multiple holds on lower profit, near the DCF bear leg [fact sheet Fair value]."}
  },
  "new_evidence": {"type": "price_move", "text": "The price fell to the entry level set at the earlier verdict (entry-price hit on 2026-12-16), adding discount on unchanged fundamentals."},
  "replaces": "RELY",
  "replacement_reason": "Cash is at the floor and no holding is below the buy bar; RELY has run furthest above its decision price, so its remaining upside is likely the smallest. Python's swap test decides; if it fails, the idea waits in the funding queue."
}
```
