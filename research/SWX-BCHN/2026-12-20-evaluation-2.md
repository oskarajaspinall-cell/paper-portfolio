# Evaluation: Burckhardt Compression Holding AG (BCHN) — 2026-12-20
## Bear case
Burckhardt sells lumpy, order-driven compressor systems, and H1 sales fell 11.1% on backlog and delivery timing [Certain]. The June call guided lower sales and margins [Likely], so the multiples low in their own ranges (P/E 16.9x, 13% of range) may simply be the market pricing peak earnings in a capex cycle [Guessing]. ROCE fell from 29.3% to 26.0% over 12 months and ROIC sits 4.7pp below its 2-year high of 44.0%; the ROIC gain partly reflects a smaller capital base [Likely]. FCF is erratic: -0.1% margin in FY2024, and the 5-year FCF margin trend is falling, so the 9.28% FCF yield rests on a strong working-capital year [Likely]. P/B 5.2x is above peers (3.7x) [Certain]. The DCF bear value of 27.58 shows how sensitive value is to a downturn [Certain]. The geographic mix is unverified, so foreign-demand exposure is unknown [Certain].
## Bull case
Returns are exceptional and net cash: TTM ROIC 39.3%, ROE 32.6%, net debt/EBITDA -0.53x, Altman Z 3.55 [Certain]. Operating margin rose from 10.9% (FY2022) to 13.7% TTM and is flat over the last year, not falling [Certain]. H1 orders grew 5.4% with guidance confirmed, so the sales dip is conversion timing, not lost demand [Likely]. The rolling FCF margin recovered from 13.8% to 16.4%, reversing the 5-year slide [Certain]. Valuation is low against both history and peers: EV/EBITDA 10.6x vs a 13.8x median, P/FCF 10.8x at 2% of its range vs a 20.5x peer median [Certain]. The reverse DCF implies -7.4% year-1 revenue growth, a deeper downturn than orders show [Likely]. Installed-base services and niche engineering in safety-critical compressors give a narrow moat [Likely]. The price is 5.0% above its 200-day average and outperformed SPY over 3 and 6 months [Certain].
## Decision
```json
{
  "ticker": "SWX:BCHN",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. The ROCE dip (29.3% to 26.0%) and the FY FCF margin slide are project timing: H1 order intake grew 5.4% with sales down on backlog and delivery timing and guidance confirmed (https://stockanalysis.com/quote/swx/BCHN/transcripts/663175-h1-2027/); the rolling FCF margin rose to 16.4% and net cash is intact [CF-T, RA].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A cyclical drop in compressor system orders that turns the H1 sales decline into lower margins and returns, showing current earnings were a peak. Macro is context only and the overlay shows no adverse country risk (CHF reporter, 0.0% premium).",
    "veto": null
  },
  "thesis": "A net-cash, very high-return compressor specialist trades low in its own P/E, EV/EBITDA and P/FCF ranges and below peers, while the price implies a revenue fall that growing order intake does not show.",
  "rationale": "Scorecard conviction 4: high and steady returns, net cash, and multiples low in their own ranges and below peers, with orders still growing. The order-cycle risk keeps it at the standard conviction-4 size, set by Python. Cash is at the floor, so it replaces BUD:RICHTER, re-rated below the buy bar.",
  "price_at_decision": 524.00,
  "price_date": "2026-12-18",
  "research_note": "research/SWX-BCHN/2026-12-20.md",
  "triggers": [
    {"text": "TTM ROIC falls below 25%, giving up most of the rise from 17.8% in FY2022.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "TTM operating margin falls below 11.5%, reversing most of the expansion from 10.9% in FY2022 to 13.7%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 11.5}},
    {"text": "TTM FCF margin falls below 8%, showing cash conversion is breaking down beyond project timing.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA rises above 1.5x, signalling a debt-funded acquisition or a working-capital squeeze.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 754.53, "basis": "Orders convert and EV/EBITDA re-rates toward its 5y range, matching the EV/EBITDA method's bull value [RA, fact sheet fair value]; below the blended bull because the DCF bull leans on sustained growth."},
    "base": {"probability": 0.5, "target_price_12m": 640.00, "basis": "EV/EBITDA recovers part way from 10.6x toward its 13.8x 5y median [RA] on flat TTM EBITDA, below the EV/EBITDA base of 675.90 to allow for the guided lower sales; well under the DCF-led blended base, which the wide DCF range makes less dependable."},
    "bear": {"probability": 0.25, "target_price_12m": 434.50, "basis": "System orders fall and EBITDA declines while EV/EBITDA stays near its 9.4x 5y minimum [RA], taking the price back to its 52-week low [HI]; above the DCF bear, which assumes a collapse the net-cash balance sheet does not suggest."}
  },
  "replaces": "BUD:RICHTER",
  "replacement_reason": "Cash is at the floor; BUD:RICHTER was re-rated to conviction 3, below the buy bar, while this idea is at conviction 4 with a larger discount to its own history."
}
```
