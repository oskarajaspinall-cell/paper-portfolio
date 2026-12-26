# Evaluation: Ninety One Group (LON:N91) — 2026-12-26
## Bear case
Every return and margin line is falling, and the last year is worse than the five-year drift: TTM ROIC 51.8% vs 120.1% a year earlier, ROCE 21.0% vs 34.0%, operating margin 29.4% vs 31.7%, FCF margin 25.0% vs 34.1% [Certain]. The Direction change lines point to fee pressure and competition, which management itself cites, the familiar active-manager squeeze rather than a one-off [Likely]. Shares outstanding rose 10.48% YoY, so the Sanlam-linked growth in AUM is being shared over more shares [Likely]. The reverse DCF implies -5.2% year-1 revenue growth: the market prices continued decay, and the discount is partly earned [Likely]. The price is below both its 50-day and 200-day averages, down 23.9% over 12 months and trailing SPY by 17.8pp over 3 months, so there is no trend support [Certain]. Results on 15 Jan 2027 could confirm further margin slippage [Guessing].
## Bull case
The business remains highly profitable and asset-light: ROE 29.0% TTM, net margin 22.0%, net cash (net debt/EBITDA -1.08x) and FCF/NI 113.3% [Certain]. It is cheap on its own history and peers: EV/EBITDA 5.3x is below its 5y minimum, P/E 10.1x sits at 28% of its 5y range and 21% below peers, FCF yield is 11.59% [Certain]. The mechanical base fair value of 199.89 GBX is above the price [Certain]. Management reported net inflows, AUM of GBP 171.8 billion, adjusted EPS up 12% and a 10% higher dividend in the H2 2026 call [Likely]. Part of the ROIC fall may be acquisition accounting from the Sanlam deal rather than lost economics, and the operating-margin decline is modest [Guessing]. Calm markets (VIX 15.68 per the overlay) support AUM [Likely].
## Decision
```json
{
  "ticker": "LON:N91",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap, net-cash, highly profitable active manager whose returns and margins are eroding under fee pressure, so the discount is largely earned.",
  "rationale": "Valuation is undemanding and the balance sheet is strong, but ROIC, operating and FCF margins are all falling over the last year on fee pressure and competition, a structural squeeze for active managers, with dilution and no price trend. Good but not compelling: AVOID.",
  "price_at_decision": 164.20,
  "price_date": "2026-12-24",
  "research_note": "research/LON-N91/2026-12-26.md",
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "TTM ROIC 51.8% vs 120.1%, operating margin 29.4% vs 31.7%, FCF margin 25.0% vs 34.1% [RA-T, IS-T, CF-T]; management cites fee pressure and competition (https://stockanalysis.com/quote/lon/N91/transcripts/353313-h1-2026/), an industry-wide active-management squeeze rather than a guided one-off.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Continued fee compression and outflows keep eroding operating margin and per-share earnings (shares up 10.48% YoY), so the low multiple persists or compresses further; the 15 Jan 2027 results are the next test. The macro overlay is context only with no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 27%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 27}},
    {"text": "ROE falls below 24%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 24}},
    {"text": "Net cash is lost: net debt/EBITDA on the ratios page rises above 0x"},
    {"text": "FCF margin stays below 20% for two consecutive reported periods (trailing cash flow page)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 216.29, "basis": "Margins stabilise with net inflows (H2 2026 call, https://stockanalysis.com/quote/lon/N91/transcripts/420542-h2-2026/) and the price reaches the DCF base value 216.29 [fact sheet fair value]."},
    "base": {"probability": 0.5, "target_price_12m": 167.11, "basis": "Earnings keep drifting lower on fee pressure, so the P/E method's base 167.11 (P/E near its 5y median 10.3x [RA]) is more credible than the DCF-weighted blend 199.89, which assumes growth the reverse DCF says the market doubts."},
    "bear": {"probability": 0.25, "target_price_12m": 140.81, "basis": "Further margin and ROIC erosion (Direction change lines [RA-T, IS-T]) de-rates the stock to the P/E method's bear value 140.81, near its 5y low P/E 8.7x [RA]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: returns and margins are falling for a structural reason (fee pressure), so a lower price would not change the decision until the margin trend stabilises.",
  "replaces": null,
  "replacement_reason": null
}
```
