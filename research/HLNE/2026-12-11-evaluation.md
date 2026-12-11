# Evaluation: Hamilton Lane (HLNE) — 2026-12-11

## Bear case
The price has fallen 40.0% in a year and sits 15.4% below its 200-day average [Certain]; the market may be right that private-markets fees and carry are past their peak. Rolling returns are slipping: ROIC fell from 24.5% to 19.5% and FCF margin from 46.4% to 31.2% over 12 months, and operating margin is 2.0pp below its 2-year high [Certain]. Incentive fees fell on lower separate-account carry [company-reported]. Shares outstanding rose 32.80% YoY and the note could not establish whether that is unit conversion or real dilution [Guessing]. The evergreen/wealth channel that drives growth is the one most exposed to a redemption or gating scare if real yields (2.81%) and credit spreads keep rising (macro overlay) [Likely]. A co-CEO handover adds continuity risk [Guessing]. Short interest of 9.05% is rising [Certain]. On EV/Sales it is above peers, so the discount is only on earnings that may be cyclically high [Likely].

## Bull case
The business is still growing: FY27 year-to-date fee-related revenue rose 29% and fee-earning AUM is $86B, up 12% YoY (Q2 transcript, OV) [Likely]. Management and advisory fees rose, led by evergreen revenue [company-reported]. The rolling dip is explained: FCF is lumpy (FY2026 FCF margin 55.2% vs TTM 31.2%) and lower carry plus hiring weigh on ROIC, while operating margin is flat over the year at 43.7% [Certain]. ROE is 31.2% and net debt/EBITDA 0.06x [Certain]. Yet P/E of 11.5x and EV/EBITDA of 11.1x sit below their 5-year minimums (17.5x, 12.7x) and P/E is 64% below peers [Certain]. The reverse DCF implies only 5.7% year-1 revenue growth, well below current fee growth [Certain]. Base fair value is 96.72, above the 77.16 close [Certain]. A proprietary data franchise, extended by the FactSet partnership, supports a narrow moat [Likely].

## Decision
```json
{
  "ticker": "HLNE",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin is flat over 12 months (43.2% -> 43.7%, IS-T); the ROIC and FCF-margin slide follows lumpy cash timing (FY2026 FCF margin 55.2%, CF) and lower incentive fees, while management and advisory fees rose [company-reported] (https://www.sec.gov/Archives/edgar/data/1433642/000143364226000056/hlne-20260930.htm) and fee-earning AUM is up 12% YoY (https://stockanalysis.com/stocks/hlne/transcripts/723841-q2-2027/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A reversal of evergreen/wealth-channel flows (net outflows or a gate) as private-markets sentiment sours would cut fee growth, the core of the thesis; management reports no gates so far (Q2 call). Country risk is not adverse: USD reporter, no foreign country at ~10% of revenue (macro overlay).",
    "veto": null
  },
  "thesis": "A net-cash, high-ROE private-markets manager still growing fee-earning AUM trades below its own 5-year minimum P/E and EV/EBITDA, pricing slower growth than current fees show.",
  "rationale": "Cheap on its own history and peers with fee growth intact, but rolling returns and cash conversion are falling, the price is in a downtrend, and the share-count jump is unexplained. The scorecard lands one point below the buy bar; cash is an acceptable outcome.",
  "price_at_decision": 77.16,
  "price_date": "2026-12-10",
  "research_note": "research/HLNE/2026-12-11.md",
  "triggers": [
    {"text": "TTM ROIC falls below 15%, showing the returns slide is structural, not carry timing.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM operating margin falls below 40%, under the flat 43.7% today.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 40}},
    {"text": "Fee-earning AUM growth turns negative year on year, or evergreen net flows are negative for two consecutive quarters or a gate is applied (earnings release / 10-Q)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 111.32, "basis": "Fee growth persists and P/E re-rates toward the mechanical P/E base of 111.32, still below its 5y median of 25.3x [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 89.42, "basis": "Fee-earning AUM keeps growing (up 12% YoY, Q2 transcript) and the price moves toward the DCF base of 89.42 [fact sheet fair value], a little under the blended base of 96.72 because the rolling ROIC and FCF decline is not yet resolved."},
    "bear": {"probability": 0.25, "target_price_12m": 57.13, "basis": "Evergreen flows turn negative and lower carry persists, taking the price to the mechanical bear fair value of 57.13 [fact sheet fair value]."}
  },
  "entry_price": 70.5,
  "entry_basis": "The valuation file's base (96.72) less 15% sits above today's close, so the anchor is the scorecard instead: the price at which the value-blend upside reaches the top band (30%) [ST], adding the one valuation point that lifts the total to the buy threshold on this same evidence.",
  "replaces": null,
  "replacement_reason": null
}
```
