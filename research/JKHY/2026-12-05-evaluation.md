# Evaluation: Jack Henry & Associates (JKHY) — 2026-12-05
## Bear case
The price already discounts more than the business has shown. The reverse DCF implies 13.1% year-one revenue growth [Certain], against an 8% growth framework management discusses publicly [Likely]; the mechanical base fair value is 124.35 versus a 174.54 close, and even the bull case (136.41) sits below the price [Certain]. After a +33.5% six-month run the stock is +13.0% above its 200-day average [Certain]: if core wins or processing growth slow, a de-rating toward the 5y-low P/E of 19.5x is the likely path [Likely]. Cyber, AI and cloud spending is a stated margin headwind [Likely]. The Direction change (ROIC falling over five fiscal years) is explained by the FY2024 trough of 19.1% and is now reversing (21.8% to 23.4% TTM) [Certain]; it does not threaten the thesis, but leaves little room for disappointment priced in. Peers trade at far lower multiples (EV/EBITDA +88% premium) [Certain].
## Bull case
A sticky, near-unlevered franchise: TTM ROIC 23.4%, operating margin 25.6%, FCF margin 27.6%, conversion 138.2%, net debt/EBITDA 0.13x [Certain]. Rolling returns are rising (ROCE 23.0% to 24.7%, FCF margin 24.6% to 27.6%) [Certain], and Q1 FY27 brought record revenue, nine core wins and raised guidance, with processing revenue up 10.7% [company-reported] [Likely]. Core-ledger switching costs protect returns [Likely]. Own-history multiples are low in range (P/E at 27%, P/FCF at 13%) and the FCF yield is 5.90% [Certain]; the P/E method base of 230.66 says the DCFs understate it [Guessing]. Buybacks shrink the share count 2.22% a year [Certain]. The macro overlay is context only (no foreign exposure, USD, beta 0.50) [Certain].
## Decision
```json
{
  "ticker": "JKHY",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: TTM ROIC 21.8% -> 23.4%, operating margin 24.9% -> 25.6%, FCF margin 24.6% -> 27.6% [RA-T, IS-T, CF-T]. The 5-year fiscal ROIC dip runs through the FY2024 trough of 19.1% and has reversed.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "De-rating: the price implies 13.1% year-one growth (reverse DCF) after a +33.5% six-month run, above the 8% framework; slower core wins or processing growth would compress the multiple toward its 5y low. Country risk is not relevant (US-only, USD, macro weight context).",
    "veto": null
  },
  "thesis": "A high-return, unlevered core-banking franchise whose rolling returns and guidance are improving, but whose price already implies growth above the company's own framework.",
  "rationale": "Quality is high and improving and the thesis is intact, so no trim or sale; but the price sits well above every DCF fair value and implies growth above the framework, so the scorecard stays below the buy bar. Hold at the current conviction-3 size; no new evidence since the 2026-11-23 HOLD 3.",
  "price_at_decision": 174.54,
  "price_date": "2026-12-04",
  "research_note": "research/JKHY/2026-12-05.md",
  "triggers": [
    {"text": "TTM ROIC falls below 19%, the FY2024 trough, evidencing moat erosion.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 19}},
    {"text": "TTM operating margin falls below 22%, under the FY2024 low, showing investment or renewal pricing compressing profitability structurally.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "TTM FCF margin falls below 22%, losing the cash-conversion leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 22}},
    {"text": "Net debt/EBITDA rises above 2.0x, e.g. via a large debt-funded acquisition.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 193.39, "basis": "Continued core wins and raised FY27 guidance (Q1 FY27 transcript) carry the stock back to its 52-week high of 193.39 [HI]; still below the P/E method base of 230.66 [FV]."},
    "base": {"probability": 0.5, "target_price_12m": 174.54, "basis": "Earnings growth offsets some multiple pressure; the price holds near 174.54 [HI], between the DCF base of 124.35 and the P/E base of 230.66, which disagree sharply [FV]."},
    "bear": {"probability": 0.25, "target_price_12m": 141.64, "basis": "Growth falls short of the 13.1% the reverse DCF implies and P/E de-rates toward its 5y low of 19.5x [RA], landing at the P/E method bear of 141.64 [FV]; the DCF bear of 94.76 is lower but the DCFs understate a 27.6% FCF-margin franchise."}
  },
  "entry_price": 105.70,
  "entry_basis": "valuation file: base 124.35 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
