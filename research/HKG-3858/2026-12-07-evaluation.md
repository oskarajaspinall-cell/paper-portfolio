# Evaluation: Jiaxin International Resources Investment (HKG:3858) — 2026-12-07
## Bear case
This is a single-asset tungsten miner whose five-year record was loss-making until FY2025 [Certain]. TTM ROIC of 97.4% and operating margin of 64.8% are peak-commodity economics, not a moat [Likely]; margins before FY2025 are [data unavailable], so there is no through-cycle evidence. The share has fallen 42.4% in three months and sits 53.8% below its 200-day average with no identified cause [Certain]; the market may be pricing a tungsten price reversal the TTM figures don't yet show [Guessing]. Shares outstanding rose 32.23% YoY, heavy dilution [Certain]. No mechanical fair value is computable, the 5-year multiple range is [data unavailable] and peers are n=2, so "cheap" at 7.6x P/E rests on peak earnings [Likely]. Kazakhstan licence, tax and royalty risk is plausible but unverified (macro overlay) [Guessing]. Results land Dec 8, 2026, a binary near-term event [Certain].
## Bull case
The mine is now highly cash generative: TTM FCF margin 46.3%, FCF yield 11.48% and 8.7x P/FCF [Certain]. The balance sheet is net cash (net debt/EBITDA -0.43x) with Altman Z 13.06 [Certain], so a commodity downturn is survivable [Likely]. P/E and EV/EBITDA sit well below the peer median [Certain]. Insiders own 31.35%, aligning management [Certain]. If tungsten prices hold, a few years of this cash flow could re-rate the stock from a depressed level [Guessing].
## Decision
```json
{
  "ticker": "HKG:3858",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds ROIC, operating margin and FCF margin all rising over 1 and 3 years [RA-T, IS-T, CF-T]; nothing is falling.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Peak-cycle earnings: returns depend on the tungsten price with no through-cycle record (losses FY2021-FY2024 [RA]) and the price collapse may already signal a reversal. Kazakhstan country risk is unverified in the macro overlay, so it is a secondary risk, not the key one.",
    "veto": {"code": "binary_event", "reason": "Results due Dec 8, 2026 [OV] on a single-asset miner whose share has fallen 42.4% in three months for an unidentified reason."}
  },
  "thesis": "A newly profitable single-asset tungsten miner trading on low multiples of what are most likely peak commodity earnings, with no computable fair value or through-cycle record.",
  "rationale": "Cash generation and net cash are real, but the returns look cyclical, not moated, dilution is heavy, the fall is unexplained and results are imminent. The scorecard does not reach the buy bar; AVOID.",
  "price_at_decision": 31.90,
  "price_date": "2026-12-04",
  "research_note": "research/HKG-3858/2026-12-07.md",
  "triggers": [
    {"text": "TTM operating margin falls below 40% (tungsten economics fading)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 40}},
    {"text": "TTM ROIC falls below 20%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 20%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 20}},
    {"text": "Net debt/EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 50.0, "basis": "Tungsten economics hold and the TTM FCF yield of 11.48% [ST] re-rates toward the peer EV/EBITDA median of 10.6x [RA]; still below the 50-day-to-200-day range the stock traded in."},
    "base": {"probability": 0.40, "target_price_12m": 30.0, "basis": "Margins ease from the TTM peak of 64.8% operating margin [IS-T] while the low 7.6x P/E [RA] persists; no mechanical fair value is computable [valuation file]."},
    "bear": {"probability": 0.35, "target_price_12m": 18.0, "basis": "Tungsten price reverses toward the pre-FY2025 loss-making economics [RA] and further dilution like the 32.23% YoY share rise [ST] continues."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: with no computable fair value, peak-cycle earnings, no moat and heavy dilution, a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
