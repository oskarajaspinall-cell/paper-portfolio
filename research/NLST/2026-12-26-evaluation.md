# Evaluation: Netlist, Inc. (NLST) — 2026-12-26
## Bear case
The TTM turn is a settlement event, not an operating record. Samsung's $200 million upfront fee [company-reported] sits inside TTM, inflating the 24.0% operating margin, 58.3% ROIC and 65.2% FCF margin [IS-T, RA-T, CF-T] [Certain]. Once it leaves the window, the business underneath is a reseller whose FY2025 gross margin was 6.1% [IS] [Certain]. On that basis P/E 20.2x and EV/EBITDA 18.5x already sit above peers at 10.4x and 13.0x [ST] [Certain]. ROCE fell from 85.5% to 28.0% over the year [RA-T], showing the capital base outgrowing returns [Likely]. Shares rose 27.03% YoY [ST]; counsel takes up to 7.5% of licence payments [company-reported] [Certain]. The moat is finite-term patents with Google litigation unresolved [Likely]. The price is 36.3% above its 200-day after +524.6% in 12 months [HI, ST]: an extended chart that de-rates hard if licence-only earnings disappoint [Likely]. No mechanical fair value exists [Certain].

## Bull case
Recurring licence cash is now contracted: Micron $30 million a quarter for twenty quarters and Samsung up to $27.5 million a quarter [company-reported] (https://www.sec.gov/Archives/edgar/data/1282631/000110465926125311/nlst-20260926x10q.htm) [Certain]. That is near-pure margin and should keep operating margin well above the FY2022-FY2025 losses [Likely]. The balance sheet flipped to net cash, net debt/EBITDA -3.33x [BS, IS], with cash of $327.7 million per the Q3 release [OV] [Certain]. Q3 sales rose 149% YoY on RDIMM and AI-memory products [OV] [Likely]. FCF yield is 12.45% and P/FCF 8.0x versus a peer 20.4x [ST] [Certain]. EV/Sales of 4.4x is below the peer 6.7x [RA] [Certain]. The Nasdaq uplisting from 2026-11-30 can broaden ownership from 0.0% institutional [OV, ST] [Guessing]. The 5-year decline reflects years of litigation costs on a low-margin resale model, now reversed by the settlements [Likely].

## Decision
```json
{
  "ticker": "NLST",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "Netlist's patent settlements turned it cash-rich and profitable, but TTM returns are inflated by a one-off upfront fee and the recurring business is unproven at a price already above peers on earnings.",
  "rationale": "Recurring licence income is real but cannot be isolated from the one-off Samsung fee; no mechanical fair value exists, earnings multiples sit above peers, dilution is heavy and the price is extended. Good story, not a high-conviction core buy; the scorecard sets conviction 3.",
  "price_at_decision": 5.34,
  "price_date": "2026-12-24",
  "research_note": "research/NLST/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: the last 12 months reversed the 5-year falls on the Micron and Samsung licences (operating margin -7.6% to 24.0%, FCF margin -25.2% to 65.2% [IS-T, CF-T]); the 1-year ROCE fall reflects a cash-swollen capital base, not lost share. The level is inflated by the one-off upfront fee [company-reported, 10-Q].",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Once the one-off Samsung upfront fee rolls out of TTM, recurring licence plus low-margin product earnings may not support P/E 20.2x and an extended price, so a de-rating is likely; Google litigation and licensee dependence add binary risk. Macro is context only and the overlay records no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 10% once the upfront fee leaves the TTM window", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 10}},
    {"text": "Gross margin (TTM) falls below 20%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 20}},
    {"text": "A licensee (Micron or Samsung) stops or cuts its quarterly licence payments, per a 10-Q or 8-K"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 7.8, "basis": "EV/Sales re-rates toward the peer median 6.7x [RA] as contracted Micron and Samsung quarterly fees [company-reported, 10-Q] prove recurring."},
    "base": {"probability": 0.45, "target_price_12m": 5.0, "basis": "EV/Sales holds near today's 4.4x [RA] while recurring licence fees only partly replace the rolled-off upfront fee; no mechanical fair value exists [fact sheet], so this is a multiple-based estimate."},
    "bear": {"probability": 0.3, "target_price_12m": 2.1, "basis": "EV/Sales returns to its 5y median 1.6x [RA] as earnings revert toward the FY2025 6.1% gross margin product business [IS], cushioned by net cash."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: no fair value can be computed and the issue is whether licence-only earnings recur once the upfront fee leaves TTM; a lower price would not change the decision until results without the one-off fee are reported.",
  "replaces": null,
  "replacement_reason": null
}
```
