# Evaluation: Eclat Textile Co., Ltd. (TPE:1476) — 2026-12-20
## Bear case
The entry hit was not a fall: the stock rose 38.5% in three months and sits 15.5% above its 200-day average, so any value case now depends on earnings holding [Certain]. ROIC and ROCE are 6.7pp and 5.3pp below their 2025-03-31 highs; FCF margin is down 1.4pp over three years and FCF conversion is lumpy (5.6% in FY2021, 63.8% in FY2024) [Certain]. A contract knitter for branded sportswear depends on a few customers' order books; the revenue and customer split is [data unavailable], so a single customer de-stocking could hit volumes with little warning [Likely]. It still trades at a premium to peers on P/E and EV/EBITDA, so a demand slowdown could de-rate it towards peers [Likely]. The bear fair value of 184.05 shows how sensitive the DCF is to lower growth [Certain]. Country risk: the Taiwan policy-rate direction is unverified, but net cash limits it [Likely].
## Bull case
Returns are high and recovering: TTM ROIC is 32.7%, up 5.1pp in a year, operating margin up 1.7pp to 20.5% and FCF margin up 3.5pp to 19.5% [Certain]. The fall from the 2025 peak looks like mid-cycle normalisation, not a broken model, since every fiscal year shows ROIC above 25% [Likely]. The balance sheet is net cash (net debt/EBITDA -1.28x), Altman Z 12.99, no dilution [Certain]. P/E of 16.0x and EV/EBITDA of 10.6x sit below their own 5-year minimums, the FCF yield is 7.19%, and the reverse DCF implies only 0.5% year-1 revenue growth [Certain]. Base fair value is 452.14, above the 390.50 close [Certain]. Six months of order visibility and new product launches support a stable outlook [Likely].
## Decision
```json
{
  "ticker": "TPE:1476",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and ROCE are below their 2025-03-31 highs and FCF margin is down over three years, but over the last 12 months ROIC rose 5.1pp, operating margin 1.7pp and FCF margin 3.5pp [RA-T, IS-T, CF-T]; the dip is a normalisation from a peak with net cash intact, and FCF swings track working capital (note section 5).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A slowdown or de-stocking at its few branded sportswear customers cuts volumes and margins, de-rating a stock that trades above peers after a 38.5% three-month run; the customer split is [data unavailable]. Taiwan country risk is not the key risk: the policy-rate direction is unverified and net cash means rates do not hit financing (macro overlay).",
    "veto": null
  },
  "thesis": "A net-cash, 30%-ROIC functional-fabric maker with recovering margins trades below its own 5-year minimum multiples while the price implies almost no growth.",
  "rationale": "Quality, direction and balance sheet score fully, but after the three-month run the upside to the value blend is modest and the moat is unverified, so the scorecard gives 3, unchanged from the last review. Good but not compelling: AVOID, with an entry price at the base fair value less the margin of safety.",
  "price_at_decision": 390.50,
  "price_date": "2026-12-18",
  "research_note": "research/TPE-1476/2026-12-20.md",
  "triggers": [
    {"text": "TTM ROIC falls below 22%, under every fiscal year since FY2021.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 22}},
    {"text": "TTM operating margin falls below 17%, under the FY2021 level of 17.8%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "TTM FCF margin falls below 10%, showing cash generation breaking down beyond working-capital timing.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA rises above 0.5x, i.e. net cash lost to debt-funded capex or deals.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 552.69, "basis": "EV/EBITDA re-rates towards its 5y median 15.6x [RA] on TTM EBITDA as ROIC keeps recovering, matching the EV/EBITDA base fair value 552.69 [IS,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 452.14, "basis": "Margins hold near today's 20.5% operating margin [IS] and the price moves to the blended base fair value 452.14, still below the 5y median P/E of 21.0x [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 270.50, "basis": "A customer de-stocking cuts orders and the stock gives back its three-month run to the 52-week low of 270.50 [HI], de-rating towards peer EV/EBITDA of 7.6x [RA]."}
  },
  "entry_price": 384.32,
  "entry_basis": "valuation file: base 452.14 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
