# Evaluation: Scorpio Tankers Inc. (STNG) — 2026-12-07
## Bear case
STNG is a price-taker in a commodity freight market; its returns are the cycle, not a franchise [Likely]. ROCE swung from -2.0% (FY2021) to 20.8% (FY2022) and back to 8.2% (FY2025) [Certain]. The Direction change lines show ROCE 6.7pp, operating margin 3.3pp and FCF margin 13.9pp below their 2-year highs, with all three down over 3 years [Certain]: that is cyclical normalisation from the 2022-24 rate peak, and the latest TTM rebound rides spot rates that "strengthened sharply" in Q3, which rarely persist [Guessing]. The low P/E of 4.1x is the market's normal haircut on peak-ish cyclical earnings [Likely], and TTM net margin of 77.1% against 48.5% operating margin flags non-operating gains inflating EPS [Likely]. Management is buying newbuildings, including VLCCs, near high rates; shares rose 8.02% YoY; the COO sold above today's price [Certain]. The mechanical fair value is flagged unreliable [Certain]. The price is below its 50-day average [Certain].

## Bull case
The balance sheet is a fortress: net debt/EBITDA -2.11x TTM, Altman Z 4.27, Piotroski 7 [Certain]. EV/EBITDA of 3.0x is below its own 5-year minimum of 4.0x and 42% below peers; P/FCF is 56% below peers; FCF yield is 17.51% [Certain]. The reverse DCF prices -26.8% revenue growth in year 1, so a sharp rate fall is already in the price [Certain]. The last 12 months are rising: operating margin +18.8pp, ROCE +6.2pp [Certain]. Q3 brought a 67% dividend increase and net cash, with the company citing longer-haul trade and constrained vessel supply [Likely]. The stock trades at 0.9x book, so a downturn is cushioned by asset value and cash [Likely]. With beta -0.08 it diversifies the book [Certain].

## Decision
```json
{
  "ticker": "STNG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROCE, operating and FCF margin are down over 3 years from the 2022-24 freight-rate peak, but the last 12 months are rising (operating margin +18.8pp, ROCE +6.2pp [RA-T, IS-T]) with net debt/EBITDA -2.11x [RA]: a cyclical normalisation with the balance sheet intact, not lost share (Q3 transcript https://stockanalysis.com/stocks/stng/transcripts/719821-q3-2026/).",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Product-tanker day rates normalise from the Q3 spike, taking earnings and FCF well below TTM; returns are the freight cycle (ROCE -2.0% FY2021 to 20.8% FY2022 [RA]), so this is likely within 12 months. Macro overlay weight is context and no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash product-tanker owner priced below its own 5-year minimum EV/EBITDA, but with no moat its earnings are the freight cycle and the low multiple largely reflects that.",
  "rationale": "Cheap and net cash, but returns are set by tanker rates, not a franchise; the mechanical fair value is unreliable and the TTM includes non-operating gains. Scorecard lands below the buy line; good but not compelling is an AVOID.",
  "price_at_decision": 78.02,
  "price_date": "2026-12-04",
  "research_note": "research/STNG/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 30%, showing the rate cycle has turned down.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM ROE falls below 10%, back near the FY2025 level of 11.4%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net debt / EBITDA on the ratios page rises above 0.5x, i.e. the net cash is spent on newbuildings or buybacks."},
    {"text": "Shares change YoY stays above 8% for another year (statistics page), i.e. dilution continues.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 12}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 108.93, "basis": "Rates hold on constrained vessel supply (Q3 transcript https://stockanalysis.com/stocks/stng/transcripts/719821-q3-2026/) and EV/EBITDA re-rates toward the peer median 5.2x, the EV/EBITDA bull value [fair value table]."},
    "base": {"probability": 0.45, "target_price_12m": 89.83, "basis": "Rates ease modestly; the fair-value bear 89.83 is used instead of the base 162.96 because the DCF capitalises near-peak cash flows and the fair value is flagged unreliable [fair value table]."},
    "bear": {"probability": 0.30, "target_price_12m": 62.0, "basis": "Rates normalise as in FY2025 (ROCE 8.2% [RA]) and P/B falls toward the low end of its 0.4x-1.2x 5y range [RA], as the bear case's cyclical view implies."}
  },
  "entry_price": 66.0,
  "entry_basis": "Default base 162.96 x 0.85 is above the price and unreliable; instead P/E near its 5y min 3.5x [RA] on TTM earnings, roughly where cyclical downside is priced in.",
  "replaces": null,
  "replacement_reason": null
}
```
