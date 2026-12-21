# Evaluation: Veidekke ASA (OSL:VEI) — 2026-12-21
## Bear case
The stock is priced at the top of its own history: P/E 17.8x at 89% of its 5y range, EV/EBITDA 8.4x at 96%, P/B 10.4x above its 5y max [Certain]. Valuation support comes from trend strength (+20.8% above the 200-day, +38.9% in 12 months, RSI 67.9), so a slowdown in Nordic construction would bring a de-rating on top of lower earnings [Likely]. The 9.1% FCF margin and 227.5% FCF conversion are likely flattered by project prepayments and working capital, which reverse when order intake slows (FY2022 conversion was 57.1%) [Likely]. The cautious EV/EBITDA fair value of 196.68 NOK sits below the 242.00 close, and the reverse DCF only looks undemanding because it capitalises that peak cash flow [Likely]. Operating margin is thin at 4.9% [Certain]. The **Direction change** in ROIC (125.5% to 57.7%) is unexplained in the filings we read [Certain]. Norwegian rate and housing risk is unverified [Certain].

## Bull case
Veidekke is a capital-light, net-cash contractor (net debt/EBITDA -1.63x) with ROCE rising to 40.7% and ROE 60.4% TTM [Certain]. Profitability is improving on every measure that is not denominator-driven: operating margin 4.9% vs 4.1% a year earlier, FCF margin 9.1% vs 5.5%, ROCE up 9.9pp [Certain]. The ROIC fall likely reflects a shrinking invested-capital base from prepayments, not weaker profit [Likely]. The FCF yield is 12.69% and P/FCF 7.9x is 29% below peers, so even with some working-capital reversal the cash return is real [Likely]. It trades below peers on P/E and EV/EBITDA [Certain], shares are down 1.33% YoY [Certain], and beta is 0.74. The trend is healthy and not severely overextended [Certain].

## Decision
```json
{
  "ticker": "OSL:VEI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash Nordic contractor with rising margins and ROCE, but priced at the top of its own multiple history on cash flow that is likely flattered by working capital.",
  "rationale": "Quality, balance sheet and trend are strong, but earnings multiples sit near 5y highs, the cash flow behind the DCF is probably a working-capital peak and the cautious EV/EBITDA value is below the price. Contractor returns are not protected by a durable moat. Good but not compelling: AVOID.",
  "price_at_decision": 242.00,
  "price_date": "2026-12-18",
  "research_note": "research/OSL-VEI/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (125.5% to 57.7% TTM) while ROCE rose 9.9pp, operating margin 0.8pp and FCF margin 3.6pp over the same year [RA-T, IS-T, CF-T]; with net cash and prepayments, the ROIC swing is a denominator effect, not lost profit (note section 2).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A Nordic construction or housing slowdown that reverses project prepayments (FCF conversion back toward FY2022's 57.1%) while multiples at the top of their 5y range de-rate. Norwegian country risk (rates, housing) is part of this same cyclical risk but is unverified in the overlay, not shown adverse.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 3.5%, meaning project execution or pricing has broken.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 3.5}},
    {"text": "ROIC (TTM) falls below 25%, a fall the denominator effect can no longer explain.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "FCF margin (TTM) falls below 3%, showing the cash conversion was working-capital timing.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 3}},
    {"text": "Net debt/EBITDA moves above 0x from today's net cash (fact sheet balance-sheet definition)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 290.00, "basis": "Margins keep rising and the 12.69% FCF yield [ST] proves durable, so P/FCF moves part way toward the peer median of 11.1x [RA, peers]."},
    "base": {"probability": 0.5, "target_price_12m": 235.00, "basis": "Earnings grow modestly but P/E drifts from 17.8x toward its 5y median 15.2x [RA], leaving the price near today's; the EV/EBITDA method value of 196.68 [valuation] caps the upside from the unreliable DCF."},
    "bear": {"probability": 0.25, "target_price_12m": 147.00, "basis": "A Nordic slowdown reverses working capital and EV/EBITDA de-rates toward its 5y low of 5.2x [RA], in line with the EV/EBITDA method's bear value of 146.97 [valuation]."}
  },
  "entry_price": 200.00,
  "entry_basis": "Near the EV/EBITDA method value of 196.68 [valuation] and the 200-day average of 200.41 [ST]; the blended base fair value is flagged unreliable, so base x 0.85 is not used.",
  "replaces": null,
  "replacement_reason": null
}
```
