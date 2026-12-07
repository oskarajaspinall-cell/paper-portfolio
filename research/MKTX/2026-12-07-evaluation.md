# Evaluation: MarketAxess Holdings (MKTX) — 2026-12-07
## Bear case
This is no longer a 12-month equity thesis but a merger-arbitrage position: ICE's all-cash offer of $167.00 [company-reported] caps the upside at about 0.7% above the 165.78 close [Certain]. If the deal breaks, the stock stands alone on a business whose returns have eroded for five years (ROIC 44.6% to 28.5% by FY2025, operating margin down 7.3pp, gross margin down 7.4pp) [Certain], plausibly from Tradeweb and dealer platforms taking credit share [Guessing]. The last 12 months add a direction change: FCF margin fell from 47.1% to 40.4% and ROCE from 19.2% to 16.8%, while Q3 missed on revenue per headline [Likely]. The ROIC rise to 32.7% is not reconciled with the ROCE fall [Likely]. Mechanical fair value (base 129.23, bear 98.50) sits below the price [Certain]; the +37.4% six-month move is the deal premium, so a break risks a fall toward the 108.75 low [Guessing].
## Bull case
The deal looks close to done: stockholders approved it on 29 October 2026 and the waiting period ended early, with closing expected in Q1 2027 [company-reported] [Likely]. On a standalone basis the business is still high quality: ROIC 32.7% TTM, operating margin 41.2%, net cash (net debt/EBITDA -0.75x), FCF conversion 120.6% and shares down 4.60% YoY [Certain]. Multiples sit below their own 5-year minimums (P/E 20.2x vs 27.3x; FCF yield 6.04%) [Certain], so even a broken deal would leave a cheap, cash-generative network business with a two-sided liquidity moat [Likely]. Block and portfolio-trading growth suggests the product roadmap is working [Likely]. None of this is investable, though: the offer price, not the business, sets the 12-month return [Certain].
## Decision
```json
{
  "ticker": "MKTX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "Gross margin fell 7.4pp and operating margin 7.3pp over five fiscal years with ROIC down 16.2pp [IS][RA], a steady erosion consistent with competitive fee pressure in credit (note section 2, [Guessing]); the last-12-month FCF margin drop (47.1% to 40.4%, [CF-T]) with operating margin flat may partly be merger and retention costs, but the multi-year erosion is not explained as a one-off.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "The pending $167.00 ICE all-cash takeover [company-reported] (10-Q, https://www.sec.gov/Archives/edgar/data/1278021/000119312526450679/mktx-20260930.htm) caps upside near the current price while a termination would leave the stock exposed toward mechanical fair value; this binary outcome dominates the 12-month return. Country risk is not relevant: USD reporter, macro overlay weight is context.",
    "veto": {"code": "binary_event", "reason": "Pending all-cash ICE takeover at $167.00, closing expected Q1 2027 [company-reported]: the 12-month return is the deal spread or a deal-break loss, not the business thesis."}
  },
  "thesis": "MarketAxess is a quality fixed-income trading network, but a pending $167.00 all-cash ICE takeover caps the return near today's price, so there is no core opportunity.",
  "rationale": "The offer leaves about 0.7% upside against a deal-break downside toward fair value; that is merger arbitrage, not the core mandate. Standalone, returns have eroded for five years and the last year shows falling FCF margin and ROCE. The scorecard gives 2, and the binary-event veto would cap it anyway; AVOID, no size.",
  "price_at_decision": 165.78,
  "price_date": "2026-12-04",
  "research_note": "research/MKTX/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 38%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 38}},
    {"text": "FCF margin (TTM) falls below 35%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 35}},
    {"text": "ROIC (TTM) falls below 25%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "The ICE merger is terminated or blocked (company 8-K on sec.gov): the stock would then be re-assessed standalone."}
  ],
  "scenarios": {
    "bull": {"probability": 0.15, "target_price_12m": 167.00, "basis": "Deal closes early in Q1 2027 after stockholder approval and early end of the waiting period (note section 3, 10-Q URL); holders receive the $167.00 cash offer [company-reported]."},
    "base": {"probability": 0.75, "target_price_12m": 167.00, "basis": "Deal closes on its expected Q1 2027 timetable at the $167.00 cash offer [company-reported] (note section 3, https://www.sec.gov/Archives/edgar/data/1278021/000119312526450679/mktx-20260930.htm); fair value is irrelevant once the offer is paid."},
    "bear": {"probability": 0.10, "target_price_12m": 129.23, "basis": "Merger terminated (litigation or a late regulatory block); the stock re-rates to the fact sheet's base fair value of 129.23 [IS,CF,RA], between the 108.75 low [HI] and the pre-break price."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the pending ICE takeover caps the return at the offer, so a lower price would not create a core opportunity; re-assess only if the merger is terminated.",
  "replaces": null,
  "replacement_reason": null
}
```
