# Evaluation: Pearl Abyss Corp. (KOSDAQ:263750) — 2026-12-12
## Bear case
The TTM numbers are one launch cycle, not a business that compounds. ROIC was negative in FY2023-FY2025 (-2.8% in FY2025) before jumping to 43.8% TTM; operating margin went from -4.1% to 32.4% [Certain] (fact sheet RA, IS). The direction change is real but almost certainly launch-driven (Crimson Desert), so it should fade as the title ages [Likely]. Operating margin already sits below its 2-year high of 33.3% (2026-06-30) [Certain]. Cheap P/E (8.2x) and P/FCF (7.4x) are on peak earnings; the reverse DCF says the market prices a -16.7% revenue fall in year 1 [Certain], and a hit-driven publisher between titles has historically lost money [Likely]. EV/EBITDA and P/B sit above peers [Certain]. The price is below its 200-day average with a falling 50-day [Certain], 52-week high 77,400 vs 33,950 now. Insiders own 46.35%: thin float, controlling holder [Certain]. Fair value is flagged unreliable [Certain].
## Bull case
Even a fading launch leaves a lot of cash: FCF yield 13.55% and FCF margin 34.3% TTM [Certain] on a net-cash balance sheet (net debt/EBITDA -1.85x, Altman Z 9.36, Piotroski 7) [Certain]. EVE Online and Black Desert are long-running live-service franchises that kept engagement through the lean years, per the Q4 2025 call [Likely] (https://stockanalysis.com/quote/kosdaq/263750/transcripts/750602-q4-2025/). If Crimson Desert has a long tail (expansions, console sales), the market's implied revenue fall is too pessimistic and the stock re-rates toward the EV/Revenue method's value of 61,633.54 or more [Guessing]. Beta 0.36 makes it a diversifier [Certain]. Dilution is negligible (0.24% YoY) [Certain]. The price has held above its November low of 26,350 and sits above the 50-day average [Certain].
## Decision
```json
{
  "ticker": "KOSDAQ:263750",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists no 1y or 3y decline: ROIC, operating margin and FCF margin all rose over the last 12 months (fact sheet RA-T, IS-T, CF-T). The 5-year fall is the FY2023-FY2025 loss years between hits; the TTM spike is the Crimson Desert launch cycle, which is the risk, not a decline.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "A post-launch fade: Crimson Desert revenue decays and margins return toward the FY2023-FY2025 losses, which the reverse DCF already partly prices; likely within 12 months. Korean country risk (a Bank of Korea hike, a firmer won, per the macro overlay) is not the key risk: the company has net cash and the overlay rates macro as context only.",
    "veto": null
  },
  "thesis": "A net-cash game publisher earning peak launch-year margins on a single new title, cheap on TTM cash flow but with no evidence those returns persist past the launch cycle.",
  "rationale": "Quality is a one-title spike after three loss years, the moat is weak, the trend is below the 200-day average and fair value is unreliable. The low multiples sit on peak earnings. Good cash and balance sheet, but not a high-conviction buy; cash is acceptable.",
  "price_at_decision": 33950.00,
  "price_date": "2026-12-11",
  "research_note": "research/KOSDAQ-263750/2026-12-12.md",
  "triggers": [
    {"text": "TTM operating margin falls below 15% (launch economics fading)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "TTM ROIC falls below 15% (revenue back toward the FY2025 run-rate)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Net debt/EBITDA turns positive above 1.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 55000, "basis": "Crimson Desert has a long tail and margins hold near the 32.4% TTM operating margin [IS-T], so the market's implied -16.7% revenue fall [fact sheet reverse DCF] proves too harsh and the price moves toward, but below, the EV/Revenue value of 61,633.54 (DCF base capitalises peak margins, so not used in full)."},
    "base": {"probability": 0.45, "target_price_12m": 34000, "basis": "Launch revenue fades roughly as the reverse DCF implies [fact sheet], while net cash and EVE Online/Black Desert hold the price near today's level; the unreliable mechanical base of 70,059.53 is disregarded because it capitalises peak TTM margins."},
    "bear": {"probability": 0.30, "target_price_12m": 20000, "basis": "Margins revert toward the FY2023-FY2025 losses [IS] and the stock trades between its 52-week low of 26,350 [HI] and the mechanical bear value of 14,931.89 [fact sheet fair value]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the open question is whether launch-year margins persist, which the Q4 2026 and Q1 2027 results will show; a lower price on the same evidence would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
