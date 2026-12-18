# Evaluation: Aflac Incorporated (AFL) — 2026-12-18
## Bear case
The dip has not made AFL cheap. P/E 16.6x sits above its 5y max of 15.9x and well above the 10.8x peer median; EV/EBITDA is also above its 5y max [Certain]. Returns have stepped down: ROIC TTM 8.5% vs 16.7% in FY2024, down 2.3pp in the last 12 months (the fact sheet's Direction change), and ROE 12.2% vs 22.6% [Certain]. Part of that is net investment losses from a portfolio repositioning [company-reported], but leverage is rising too (net debt/EBITDA 3.46x vs 1.48x) while buybacks continue [Certain]. The CFO leaves mid-repositioning, and the Aflac Japan cyber loss "cannot be reasonably estimated" [company-reported] [Certain]. The yen is ~5% weaker over three months (macro overlay), a direct drag on translated earnings [Certain]. Base fair value 110.29 is below the 113.31 close; if the GAAP step-down persists, the multiple de-rates toward the P/E method's 71.48 [Likely].

## Bull case
The franchise is durable: cancer/accident supplemental cover with entrenched Japan distribution and US workplace channels [Likely]. The GAAP decline is largely accounting: Q3 adjusted ROE ex-FX remeasurement was 23.7% [company-reported], with the hit from a deliberate investment repositioning that should not recur [Likely]. Capital return is strong: shares down 6.05% YoY and the dividend raised 4.9% [Certain]. The Dec 2 investor update sets a 2027-2029 plan with US premium growth, a Japan recovery and Bermuda reinsurance expansion; Japan margin guidance rose to 35%-38% [Likely]. Beta is 0.54 and the stock beat SPY by 2.9pp over 3m despite the slide [Certain]. P/B 1.9x sits below its 5y median of 2.2x, and the P/B + ROE method gives 129.69 if ROE recovers [Likely]. The fall carried no results shock [Guessing].

## Decision
```json
{
  "ticker": "AFL",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 1,
  "thesis": "A durable supplemental-health franchise with strong capital returns, but GAAP returns have stepped down and earnings multiples sit above their 5-year range, so the dip leaves no margin of safety.",
  "rationale": "The fall followed a CFO exit and investor update, not a results break, yet price stays above base fair value with P/E above its 5y max, ROIC below 10% and leverage rising. The scorecard gives 1: AVOID.",
  "price_at_decision": 113.31,
  "price_date": "2026-12-17",
  "research_note": "research/AFL/2026-12-18.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC TTM fell to 8.5% from 10.8% a year earlier [RA-T]; Q3 GAAP earnings were cut by net investment losses from a strategic portfolio repositioning while adjusted ROE ex-FX remeasurement was 23.7% [company-reported] (https://www.sec.gov/Archives/edgar/data/4977/000162828026070776/afl-20260930.htm), and Japan margin guidance rose to 35%-38% (https://stockanalysis.com/stocks/afl/transcripts/664400-q3-2026/). Not yet proven: leverage is rising.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Valuation de-rating: P/E 16.6x is above its 5y max while GAAP ROE has stepped down; if repositioning losses recur or ROE does not recover, the multiple compresses toward its 10.3x median. The adverse Japan country risk (yen ~5% weaker over 3m, macro overlay) is not the key risk: the disclosed drag is $.10 of nine-month adjusted EPS [company-reported], modest against the valuation gap.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE TTM recovers above 16% (repositioning losses proven one-off)", "check": {"source": "statistics", "field": "roe", "op": ">", "value": 16}},
    {"text": "ROIC TTM recovers above 12%", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 12}},
    {"text": "Net debt/EBITDA (statistics page) rises above 4.0x, signalling buybacks funded by leverage", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 4.0}},
    {"text": "Q4 2026 results show net investment losses recurring, GAAP EPS well below adjusted for a second quarter"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 145.05, "basis": "ROE recovers toward the adjusted 23.7% [company-reported] and P/B returns toward its 5y median 2.2x [RA], matching the mechanical bull fair value 145.05."},
    "base": {"probability": 0.5, "target_price_12m": 110.29, "basis": "GAAP ROE stabilises near 12.2% [RA] and the stock settles at the mechanical base fair value 110.29 (P/B + ROE 67%, P/E 33%)."},
    "bear": {"probability": 0.3, "target_price_12m": 83.58, "basis": "Repositioning losses recur and P/E de-rates from above its 5y max toward the median 10.3x [RA], to the mechanical bear fair value 83.58; probability raised by the macro overlay's small bear tilt (yen ~5% weaker over 3m, research/AFL/2026-12-18-macro.md)."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
