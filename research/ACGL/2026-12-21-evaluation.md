# Evaluation: Arch Capital Group Ltd. (ACGL) — 2026-12-21
## Bear case
The 2024 peak is gone: TTM ROIC of 16.5% sits 6.9pp below its 2-year high of 23.3% and is down 2.2pp over three years [Certain]. Reinsurance net premiums written fell 9.3% in Q3 [company-reported] (https://www.sec.gov/Archives/edgar/data/947484/000094748426000152/acgl-20260930.htm) on property-catastrophe pricing pressure, and management guides to continued reinsurance pressure [Certain]. A soft cycle plus casualty reserve strengthening could push ROE toward the cost of equity [Guessing]. The mechanical base of 152.46 leans on the generous P/B + ROE leg; the P/E leg gives 99.30, about today's price [Certain]. FCF yield of 17.33% flatters distributable cash because it includes float growth [Likely]. The price is only 1.8% above its 200-day average and 4.2% below its 50-day, so trend support is thin and a heavy cat year would de-rate it [Likely].
## Bull case
Returns are normalising, not collapsing: TTM ROIC is flat over the last year (+0.4pp) and ROE is still 18.7% [Certain]. The balance sheet is conservative at 0.60x net debt/EBITDA [Certain]. At 8.2x P/E the stock trades 18% below the peer median of 10.0x and its EV/EBITDA of 6.8x sits at 1% of its 5-year range [Certain], despite returns above peers [Likely]. Buybacks of $1.4 billion in Q3 and a 6.92% fall in shares outstanding compound per-share book value near 1.5x book, above the cost of equity [Likely]. Mortgage insurance is a steady, diversifying earner, with U.S. persistency of 79.2% [company-reported] (https://www.sec.gov/Archives/edgar/data/947484/000094748426000152/acgl-20260930.htm) [Likely]. Underwriting discipline lets Arch shrink in soft lines and grow where pricing holds [Likely]. Board and management changes are planned successions [Likely].
## Decision
```json
{
  "ticker": "ACGL",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The ROIC fall is from a benign-catastrophe 2024 peak of 23.3% [RA-T]; the last 12 months are flat (+0.4pp) and ROE stays 18.7% [RA], with net debt/EBITDA 0.60x [RA]: a cyclical normalisation in reinsurance pricing (note section 2, 10-Q), not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A softening reinsurance and property-cat cycle combined with adverse casualty reserve development drives ROE toward the cost of equity and the P/E toward the low end of its 5y range; plausible over 12 months but the low leverage and diversified mortgage earnings cushion it. Macro is context only and no adverse country risk applies (USD reporter).",
    "veto": null
  },
  "thesis": "A disciplined, lowly levered specialty insurer earning high-teens ROE trades below peers and at the bottom of its own EV/EBITDA range, with buybacks compounding per-share value through a softening cycle.",
  "rationale": "Returns have normalised from a catastrophe-light peak but are flat over the last year at high-teens ROE, leverage is low and the stock is cheap against peers and its own EV/EBITDA history. Softening reinsurance limits upside to the cheaper P/E leg, so we hold at the current size rather than add.",
  "price_at_decision": 100.19,
  "price_date": "2026-12-18",
  "research_note": "research/ACGL/2026-12-21.md",
  "triggers": [
    {"text": "TTM ROIC falls below 12%, showing the soft cycle is eroding returns beyond a normal cyclical dip.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM ROE falls below 14%, below a comfortable spread over the cost of equity.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "Adverse prior-year casualty reserve development is disclosed as material in a 10-Q or 10-K, or combined underwriting income is negative for a quarter."},
    {"text": "Reinsurance net premiums written fall more than 15% year on year for two consecutive quarters (10-Q, MD&A)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 132, "basis": "P/E re-rates toward the peer median of 10.0x [RA, P:CB..P:AIG] as buybacks (shares -6.92% YoY [ST]) lift per-share earnings; still below the P/B + ROE leg of 179.05 because reinsurance pricing is softening (note section 2)."},
    "base": {"probability": 0.5, "target_price_12m": 112, "basis": "P/B holds at its 5y median 1.5x [RA] while book compounds at an ROE of 18.7% [RA] net of buybacks; below the blended base of 152.46 because the P/E leg (99.30) better reflects softening reinsurance premiums (note section 2)."},
    "bear": {"probability": 0.25, "target_price_12m": 86, "basis": "Reinsurance softening and casualty reserve pressure (note section 2) push the multiple toward the low end of its 5y P/E range of 6.3x [RA], in line with the fair-value bear of 86.48 [fact sheet]."}
  },
  "entry_price": null,
  "entry_basis": "Already conviction 4 at today's price, so price is not the obstacle and a lower price would not change the decision; the open questions are reinsurance softening and casualty reserves, which only new results can resolve.",
  "replaces": null,
  "replacement_reason": null
}
```
