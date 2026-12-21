# Evaluation: Lojas Renner S.A. (BVMF:LREN3) — 2026-12-21
## Bear case
Revenue guidance was cut at Q2 and withdrawn at Q3, with revenue and net income down on a more selective consumer and stronger competition [Likely] (https://stockanalysis.com/quote/bvmf/LREN3/transcripts/665648-q3-2026/). The rolling-12-month table shows ROIC, operating margin and FCF margin flat and below their 2-year highs: the five-year improvement has stalled [Certain]. With the Selic at 13.75% and unchanged, the in-house credit book and discretionary apparel demand stay squeezed, and no rate relief is signalled (macro overlay) [Likely]. FCF conversion of 153.9% leans on inventory release that can reverse [Guessing]. The price is 30.5% below its 200-day average, the 50-day sits 18.4% below the 200-day and 6-month momentum is -36.1%: the market is pricing an earnings downgrade cycle, and the fair value is flagged unreliable, so the "cheap" signal is weak evidence [Certain]. Competition may be structural rather than cyclical [Guessing].
## Bull case
Every multiple is below its five-year minimum: P/E 6.0x vs a 15.4x median, EV/EBITDA 3.4x, P/B 0.8x, FCF yield 26.60% [Certain]. The reverse DCF implies -22.9% year-1 revenue growth, far worse than a softening consumer [Certain]. Quality is intact: ROIC 13.9%, gross margin 62.0% (a five-year high), operating margin 11.6%, Piotroski F 7, net debt/EBITDA 0.59x [Certain]. Q3 retail margins and EBITDA improved despite lower sales, and long-term ROIC targets remain [Likely] (https://stockanalysis.com/quote/bvmf/LREN3/transcripts/665648-q3-2026/). Shares fell 5.39% YoY: buybacks at this multiple compound per-share value [Certain]. A Selic cut would help demand and credit with a lag (macro overlay) [Likely].
## Decision
```json
{
  "ticker": "BVMF:LREN3",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Fact sheet rolling-12-month table: ROIC, operating margin and FCF margin are flat versus a year earlier and rising over 3 years; nothing is falling, though all sit below their 2-year highs.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Brazilian consumer weakness and competition turn the withdrawn revenue guidance into a margin and ROIC decline (Q3 call). Macro is context; Brazil country risk (Selic 13.75% flat, BRL unverified) is not adverse in the overlay and is the driver behind, not separate from, the demand risk.",
    "veto": null
  },
  "thesis": "A high-return, net-cash-like Brazilian apparel retailer trading below every five-year multiple floor, but with guidance withdrawn and a falling price trend.",
  "rationale": "Quality and balance sheet are solid and the stock is very cheap, but growth guidance is withdrawn, the rolling metrics have stalled and the price trend is sharply down; the scorecard does not reach the buy bar, so AVOID.",
  "price_at_decision": 8.94,
  "price_date": "2026-12-18",
  "research_note": "research/BVMF-LREN3/2026-12-21.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin (TTM) falls below 9%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 9}},
    {"text": "FCF margin (TTM) falls below 8%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt / EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 13.1, "basis": "Earnings hold and P/E returns to its 5y minimum 8.8x [RA] on TTM earnings, as Q3 margins held and buybacks continue [ST]."},
    "base": {"probability": 0.45, "target_price_12m": 10.5, "basis": "Earnings soften modestly with guidance withdrawn (Q3 transcript [OV]) while P/E edges up from 6.0x toward the 5y minimum 8.8x [RA], helped by the 26.60% FCF yield [ST]; below the unreliable mechanical base because the 5y-median multiples assume growth that guidance no longer supports."},
    "bear": {"probability": 0.30, "target_price_12m": 7.0, "basis": "Revenue and margins decline from the 2-year highs (rolling table [RA-T]) as the Selic stays at 13.75% (macro overlay), and P/E stays near 6.0x on lower earnings; a more cautious level than the DCF/EV-EBITDA bear blend since the fair value is unreliable."}
  },
  "entry_price": 7.6,
  "entry_basis": "Fair value unreliable (base +244%), so not base x 0.85: anchored on the mechanical bear fair value 7.61 [valuation file], a price at which the same evidence would carry a deeper discount even under the bear case.",
  "replaces": null,
  "replacement_reason": null
}
```
