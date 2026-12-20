# Evaluation: Regions Financial Corporation (RF) — 2026-12-20
## Bear case
The fall has no company-specific explanation, which is the problem: the note could not establish why the price fell [Certain], and the macro overlay ties it to HY spreads widening +1.01pp in 3 months [Likely]. Regions cut its allowance as a percent of loans in Q3 while flagging Texas multifamily softness and trucking non-performing loans [company-reported] [Likely]; if spreads keep widening, provisions rise from a thin base and ROE slides toward 10% [Guessing]. ROE has fallen from 13.8% (FY2021) to 12.4% TTM and net margin from 36.2% to 31.3% [Certain]. P/B of 1.2x sits at 92% of its 5y range and above the peer median of 1.0x [Certain], so a de-rating to peers has room. Piotroski F is 3 [Certain]. The price is 14.8% below its 200-day average with the 50-day under the 200-day [Certain]: no trend support. Fair value is flagged unreliable [Certain].
## Bull case
Reported fundamentals improved while the price fell: Q3 net interest margin 3.68%, up 9bp, and net charge-offs 0.29% vs 0.55% a year earlier [company-reported] [Certain]. Management cites fixed-asset repricing supporting NII into 2027 and commercial pipelines up year on year [Likely]. P/E of 9.5x is at 24% of its 5y range and 13% below the peer median of 10.8x [Certain]; the reverse DCF implies -7.1% year-1 revenue growth, pessimistic if NII keeps rising [Likely]. Shares outstanding fell 4.50% YoY through buybacks [Certain], and management rules out bank M&A [Likely]. ROE has recovered from 10.7% in FY2024 to 12.4% TTM [Certain], consistent with the FY2024 trough being a deposit-cost cycle rather than a broken model [Likely]. The HY spread at 3.71% is still low in level [Certain]; if credit holds through the Jan 22, 2027 results, the multiple can rebuild [Guessing].
## Decision
```json
{
  "ticker": "RF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap-on-earnings regional bank with improving reported credit and NIM, but mid-tier ROE, a full P/B versus peers and a spread-driven sell-off whose cause our evidence cannot rule out as credit.",
  "rationale": "The dip looks like sector credit sentiment, not a broken business, but quality is middling, P/B is already above peers, the trend is down and fair value is unreliable. Without trend or a clear discount this is good, not compelling. Q4 results on Jan 22, 2027 are the evidence that could change it.",
  "price_at_decision": 24.13,
  "price_date": "2026-12-18",
  "research_note": "research/RF/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds no metric falling over 1 or 3 years: ROE recovered from a 10.7% FY2024 trough to 12.4% TTM [RA], and the Q3 10-Q shows NIM up 9bp to 3.68% and net charge-offs down to 0.29% [company-reported] (https://www.sec.gov/Archives/edgar/data/1281761/000128176126000073/rf-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit deterioration: widening spreads (macro overlay) turn Texas multifamily and trucking non-performing loans into provisions against an allowance cut in Q3, pushing ROE toward 10% and P/B toward the 1.0x peer median. No country risk: USD-only domestic bank.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (statistics page, TTM) below 10%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net charge-offs above 0.60% of average loans in any quarter (10-Q)"},
    {"text": "Net interest margin below 3.50% in any quarter (10-Q MD&A)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 27.2, "basis": "Credit holds and NII keeps rising, so the P/B + ROE method's bull value 27.20 [valuation file] is reached; below the unreliable blended bull because the FCFE leg is not meaningful for a bank."},
    "base": {"probability": 0.45, "target_price_12m": 25.41, "basis": "P/B + ROE base value 25.41 [valuation file] at ROE near 12.4% [RA]; the unreliable FCFE leg is excluded."},
    "bear": {"probability": 0.3, "target_price_12m": 21.03, "basis": "Macro overlay tilt toward bear (small) raises this weight: spreads widen, provisions rise and P/B de-rates toward the 1.0x peer median [RA], matching the P/B + ROE bear value 21.03."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: P/E already sits at 24% of its 5y range [RA]; what is missing is quality and trend strength and confirmation that credit holds. Q4 results, not a lower price, would change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
