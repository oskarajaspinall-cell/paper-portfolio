# Evaluation: Precision Tsugami (China) Corporation (HKG:1651) — 2026-12-20
## Bear case
This is a cyclical CNC machine-tool maker selling into Chinese manufacturing capex, now earning near-record returns: ROIC 49.4% TTM against 27.1% in FY2024 [Certain]. Peak margins are the classic trap for a cheap-looking cyclical: P/E 9.2x and EV/EBITDA 5.7x already sit in the 77th-79th percentile of their own 5-year range, and P/B 2.9x near its 3.0x max [Certain]. The share fell 43.4% in six months and sits 22.7% below its 200-day average, with no allowed source explaining why [Certain]; the market may be pricing an order slowdown the TTM figures cannot yet show [Guessing]. ROCE is falling over five fiscal years though rising over the last twelve months; the 5-year dip reflects the FY2024 trough, i.e. cyclicality [Likely]. Fair value is unreliable (methods disagree 2.9x) and the base of 34.57 HKD is below the price [Certain]. Segment and country mix are unavailable; China policy and currency are unverified [Certain].
## Bull case
Quality is real and still improving over the last year: ROIC +6.8pp, operating margin +2.8pp to 29.8%, FCF margin +7.3pp to 20.4% [Certain]. The balance sheet is net cash (net debt/EBITDA -0.92x), Altman Z 11.62, and the share count fell 2.17% YoY [Certain]. FCF yield is 10.02% and P/E is below the peer median of 12.0x [Certain]. The reverse DCF implies -1.0% year-1 revenue growth, so the price already assumes some shrinkage [Likely]. If the TSUGAMI brand holds pricing against domestic rivals, the DCF base of 44.24 HKD is reachable [Guessing].
## Decision
```json
{
  "ticker": "HKG:1651",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over 1 or 3 years; the 5-year ROCE dip (1.2pp over fiscal years) reflects the FY2024 cyclical trough (ROCE 22.1%), and the last twelve months rose from 36.4% to 40.2% with net cash intact [RA, RA-T].",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "A Chinese machine-tool capex downturn resetting peak margins (ROIC 49.4% vs 27.1% in FY2024) while earnings multiples sit high in their own range; the unexplained 43.4% six-month fall may be the first sign. China country risk is unverified rather than adverse in the overlay, so the cycle, not country policy, is the key risk.",
    "veto": null
  },
  "thesis": "A high-return, net-cash Chinese CNC maker whose peak-cycle margins and unexplained share collapse leave no margin of safety at the current price.",
  "rationale": "Quality and balance sheet are strong, but returns look cyclically peaked, own-history multiples are high, the value blend sits near or below the price, and the 2026 fall is unexplained. The scorecard lands below the buy bar; cash is acceptable.",
  "price_at_decision": 36.82,
  "price_date": "2026-12-18",
  "research_note": "research/HKG-1651/2026-12-20.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 30%, showing the cycle has turned.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "Operating margin (TTM) falls below 24%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 24}},
    {"text": "FCF margin (TTM) falls below 12%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "The net-cash position ends (net debt/EBITDA above 0x on the balance sheet)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 44.24, "basis": "Margins hold and the DCF base (best method) of 44.24 HKD is reached, P/E staying below the 12.0x peer median [IS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 36.82, "basis": "P/E holds at 9.2x on flat TTM earnings as the 10.02% FCF yield offsets a slowing order cycle [RA,ST]; differs from the unreliable blended base."},
    "bear": {"probability": 0.25, "target_price_12m": 26.41, "basis": "P/E returns to its 5y median 6.6x on TTM earnings as peak margins (ROIC 49.4% vs 27.1% in FY2024) start to normalise [RA]."}
  },
  "entry_price": 29.39,
  "entry_basis": "valuation file: base 34.57 x 0.85; the scorecard's own re-scored entry price supersedes this.",
  "replaces": null,
  "replacement_reason": null
}
```
