# Evaluation: Arch Capital Group Ltd. (ACGL) — 2026-12-12
## Bear case
The cycle is turning against Arch. Reinsurance, its largest Q3 underwriting contributor, faces "continued pricing pressure" with net premiums written down about 9% [company-reported] [Certain]. TTM ROIC of 16.5% sits 6.9pp below its 2-year high of 23.3%, and is down 2.2pp over three years [Certain]; flat over the last year, but further softening would extend the slide [Likely]. Management flags adverse development in recent casualty accident years: a reserve charge would hit book value and the buyback case together [Guessing]. The P/E method fair value (99.30) is essentially the price, so the +53.3% base depends on ROE staying near 18.7% [Likely]. Trend support is thin: the price is only 1.8% above its 200-day and 3.8% below its 50-day; if earnings slow the stock can slip below the 200-day and de-rate towards the bear value of 87.05 [Likely]. The 17.34% FCF yield is flattered by float and reserve build [Likely].

## Bull case
A disciplined underwriter at a trough multiple: EV/EBITDA 6.8x is at the 1st percentile of its 5y range, P/E 8.2x is a third below peers' 12.2x, and P/B 1.5x is below peers' 1.9x [Certain]. Returns remain high through softening: ROE 18.7% TTM, ROIC flat year on year [Certain], with Q3 underwriting income positive in all three segments [company-reported] [Certain]. Leverage is light (net debt/EBITDA 0.60x) [Certain], and shares fell 6.92% YoY as buybacks at 1.5x book compound per-share value [Certain]. Mortgage insurance (persistency 79.2% [company-reported]) diversifies away from the property cycle [Likely]. Beta of 0.19 and outperformance of SPY by 12.0pp over 3 months show low-correlation earnings [Certain]. Nothing since the 2026-11-23 HOLD has changed the thesis: chair and mortgage-CEO successions are orderly [Likely].

## Decision
```json
{
  "ticker": "ACGL",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A disciplined, lowly levered specialty insurer earning high-teens ROE trades below peers and at the bottom of its own EV/EBITDA range, with buybacks compounding per-share value through a softening cycle.",
  "rationale": "Quality, balance sheet and valuation still support the thesis; the ROIC slide from the hard-market peak is cyclical and flat over the last year. No new results since the prior HOLD. Keep at its current size; no ADD, as the reinsurance softening and reserve risk cap conviction.",
  "price_at_decision": 100.17,
  "price_date": "2026-12-11",
  "research_note": "research/ACGL/2026-12-12.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC is 2.2pp lower over three years [RA-T] as hard-market pricing normalises; it is flat over the last year (+0.4pp), ROE stays 18.7%, net debt/EBITDA 0.60x and all three segments still made underwriting profits in Q3 [company-reported] (https://www.sec.gov/Archives/edgar/data/947484/000094748426000152/acgl-20260930.htm): a cyclical normalisation with the balance sheet intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Reinsurance pricing softening plus adverse casualty reserve development pushes ROE well below its high-teens level, de-rating a price that has little trend cushion above its 200-day average; moderately likely over 12 months. Macro overlay is context only and no country risk applies (USD reporter).",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12%, showing the soft cycle is eroding returns beyond a normal cyclical dip.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM ROE falls below 14%, below a comfortable spread over the cost of equity.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 14}},
    {"text": "Combined insurance, reinsurance and mortgage underwriting income is negative for a quarter (10-Q), or a reserve charge for prior casualty accident years is reported."},
    {"text": "FCF conversion (FCF/NI, fact sheet) falls below 100% on a TTM basis."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 153.58, "basis": "ROE holds near 18.7% TTM [RA] and P/B re-rates towards peers' 1.9x [RA], reaching the mechanical base fair value from the P/B + ROE blend."},
    "base": {"probability": 0.5, "target_price_12m": 118.0, "basis": "ROE eases with reinsurance pricing pressure [company-reported, 10-Q] while buybacks lift book per share; between the P/E method (99.30) and P/B + ROE (180.72), below the base fair value because the P/E method shows earnings are not cheap on own history."},
    "bear": {"probability": 0.25, "target_price_12m": 87.05, "basis": "A casualty reserve charge or deeper softening cuts ROE and the multiple, matching the mechanical bear fair value and the 52-week low [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Held at conviction 4; no entry price needed for a HOLD at the buy bar.",
  "replaces": null,
  "replacement_reason": null
}
```
