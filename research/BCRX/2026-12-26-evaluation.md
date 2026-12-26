# Evaluation: BioCryst Pharmaceuticals, Inc. (BCRX) — 2026-12-26
## Bear case
BCRX is a single-product company: ORLADEYO carries the revenue [Likely], and management expects share to plateau as oral competition arrives [Likely]. The headline returns (ROIC 143.9% TTM) sit on a tiny invested-capital base after years of losses and overstate durability [Likely]. Q3 revenue was lifted by a one-time specialty-pharmacy inventory build [Certain], so the run-rate is lower than TTM suggests; ROCE is already 4.4pp below its 2-year high, which we read as that one-off and the Astria charge rather than a trend break, but it shows how quickly the peak can soften [Likely]. Shares rose 15.25% YoY on the merger, the filing flags possible future capital raises, and Altman Z is 1.15 [Certain]. Navenibart pivotal data are not due until Q3 2027 [Likely]. The price is 19.2% below its 200-day average with 6-month relative strength -30.0pp [Certain]: the market disagrees [Likely]. No mechanical fair value is computable [Certain].
## Bull case
The business has turned: operating margin 48.8% TTM against -0.3% in FY2024, gross margin 78.1%, FCF margin 38.0% [Certain]. At 7.10 USD the stock is on EV/EBITDA 4.8x (below its 5y minimum of 6.0x and far under the peer median of 15.0x), P/FCF 5.0x and a FCF yield of 20.03% [Certain]. That prices ORLADEYO as a fast-fading annuity with zero pipeline value [Likely]. Leverage is modest at 0.96x net debt/EBITDA [Certain]. Optionality is free: navenibart is late-stage and the Netherton programme reported positive early data on 2026-12-16 [Likely]. Real-world evidence of fewer medical visits after switching to ORLADEYO supports retention [Likely]. Cost cuts should hold margins even if share plateaus [Guessing].
## Decision
```json
{
  "ticker": "BCRX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no metric falling over 1 or 3 years; ROCE 4.4pp below its 2-year high reflects the one-time Q3 inventory build and Astria charge per the 10-Q (https://www.sec.gov/Archives/edgar/data/882796/000162828026070112/bcrx-20260930.htm).",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "ORLADEYO is the single revenue driver and oral HAE competition is arriving (management expects share to plateau, Jefferies transcript); a faster share loss would cut the margin and FCF that make the stock cheap. Macro is context only, no adverse country risk.",
    "veto": null
  },
  "thesis": "A newly profitable single-product HAE franchise priced at a deep discount, but with no computable fair value, a falling trend and oral competition arriving.",
  "rationale": "Deeply cheap on EV/EBITDA and FCF yield, but the scorecard stops short of 4: no mechanical fair value, price below its 200-day so no trend points, and a high single-product competition risk. Cheap but not yet working; AVOID, revisit on evidence ORLADEYO holds share.",
  "price_at_decision": 7.10,
  "price_date": "2026-12-24",
  "research_note": "research/BCRX/2026-12-26.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 25%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "FCF margin (TTM) falls below 20%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}},
    {"text": "Gross margin (TTM) falls below 70%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 70}},
    {"text": "Net debt / EBITDA rises above 3.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 9.30, "basis": "ORLADEYO holds share and EV/EBITDA re-rates from 4.8x to its 5y minimum of 6.0x [RA] on TTM EBITDA [IS], still well below the peer median of 15.0x."},
    "base": {"probability": 0.45, "target_price_12m": 7.00, "basis": "EV/EBITDA stays near 4.8x [RA] as the one-time Q3 inventory build unwinds and share plateaus (10-Q, Jefferies transcript), leaving the price roughly flat."},
    "bear": {"probability": 0.30, "target_price_12m": 4.90, "basis": "Oral competition erodes ORLADEYO share and EBITDA falls by about a quarter at an unchanged 4.8x EV/EBITDA [RA], with net debt/EBITDA of 0.96x [BS] taking a larger share of EV."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock is already below its 5y minimum EV/EBITDA and no fair value is computable; what would change the decision is evidence ORLADEYO holds share against oral competition or navenibart data, not a lower price.",
  "replaces": null,
  "replacement_reason": null
}
```
