# Evaluation: SouthState Bank Corporation (SSB) — 2026-12-11

## Bear case
SSB is a mid-return bank: ROE of 10.3% TTM is no better than the 10.1% of FY2021 and sits near the cost of equity, so 1.0x book is roughly fair, not a bargain [Likely]. The fall since our last research has no company-specific explanation in the news, the filings or the transcripts; the Q3 release missed consensus and the provision for credit losses rose to $20.3 million from $5.1 million [company-reported] [Certain]. The macro overlay tilts toward bear: the HY spread is 3.65% (+0.94pp over 3 months) and the 2y implies further tightening, which works through provisions and the multiple; the MD&A says a fully adverse scenario would add about $207 million to the allowance [company-reported] [Likely]. Shares outstanding rose 3.19% YoY, diluting per-share growth [Certain]. The mechanical fair value is flagged unreliable (methods disagree 4.7x), so the apparent discount is weak evidence [Certain].

## Bull case
P/E of 9.7x and P/B of 1.0x both sit below their own 5-year minimums and below the peer medians of 10.4x and 1.1x [Certain]. Q3 showed loans and deposits each growing 9% annualized with NIM steady at 3.78%, and management guides a 3.75%-3.85% NIM range through 2027 with mid- to high-single-digit loan growth [Likely]. The low-cost deposit franchise in growing Southeast markets is a narrow but real moat [Likely]. Net margin of 35.0% TTM is above every fiscal year since FY2021, so earnings quality is holding [Certain]. The more credible P/B + ROE fair-value leg gives a base of 105.82, above the 90.83 close [Likely]. The dip looks like regional-bank credit sentiment rather than a broken franchise [Guessing].

## Decision
```json
{
  "ticker": "SSB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The only falling metric is FCF margin over the fiscal-year view; for a bank FCF swings with loan and deposit timing (FCF/NI 28.9% FY2025 vs 161.5% TTM) and the last 12 months rose from 15.3% to 56.6% [CF-T], while ROE (10.3% TTM) and net margin (35.0% TTM) are flat-to-better [RA][IS].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit: wider spreads and a higher-for-longer rate path (macro overlay: HY spread 3.65%, +0.94pp 3m) raise provisions and keep the multiple below book; Q3 provisions already rose to $20.3 million [company-reported]. US-only business, so no foreign country risk.",
    "veto": null
  },
  "thesis": "A steadily growing Southeast regional bank with a low-cost deposit base trading below its own 5-year P/E and P/B range, but earning a return on equity only near its cost of equity.",
  "rationale": "The dip has no company-specific cause and the stock is cheap against its own history, but ROE near 10% earns only one quality point and the mechanical fair value is unreliable. Credit spreads are widening against regional banks. Good but not compelling; the scorecard keeps it below the buy line.",
  "price_at_decision": 90.83,
  "price_date": "2026-12-10",
  "research_note": "research/SSB/2026-12-11.md",
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: even full valuation points leave the scorecard short of conviction 4, because ROE near 10% earns only one quality point and credit risk is rising. A lower price would not change the decision; a sustained ROE improvement would.",
  "triggers": [
    {"text": "ROE (TTM) falls below 8%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net margin (TTM) falls below 28%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Shares outstanding growth YoY exceeds 6% without an acquisition-driven earnings increase", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 6}},
    {"text": "Management cuts NIM or loan-growth guidance, or the allowance for credit losses rises sharply in a quarterly filing"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 112.2, "basis": "Spreads retrace and P/B re-rates toward its 5y median 1.2x [RA] (macro overlay bull), taking the price back to its 52-week high of 112.20 [HI]."},
    "base": {"probability": 0.45, "target_price_12m": 105.82, "basis": "NIM holds in the guided 3.75%-3.85% range with mid- to high-single-digit loan growth (Q3 transcript [OV]); the price moves to the P/B + ROE base of 105.82, the credible leg of an unreliable blend whose base of 133.54 we do not use."},
    "bear": {"probability": 0.3, "target_price_12m": 87.48, "basis": "Macro overlay tilt toward bear (small) raised this probability: spreads above 4.5% lift provisions and the multiple stays below book [RA], retesting the 52-week low of 87.48 [HI]."}
  }
}
```
