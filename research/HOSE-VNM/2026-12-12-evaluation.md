# Evaluation: Vietnam Dairy Products JSC (HOSE:VNM) — 2026-12-12
## Bear case
The cheapness may be a value trap. Over five fiscal years ROIC, ROE, gross, operating and FCF margins all fell [Certain], consistent with a mature domestic dairy market and competitive pressure on a franchise that has stopped growing [Likely]. The price implies only 3.1% year-1 revenue growth [Certain], and the market may be right. The last-12-month rebound (operating margin 15.7% to 18.1%) could be a dairy input-cost tailwind that reverses, not a structural recovery [Guessing]. FCF conversion is at the low end of its range at 68.0% [Certain], so earnings are converting to cash less well. The mechanical base rests on the EV/EBITDA leg; the DCF base of 52,521 sits below the price [Certain]. The stock is below its 200-day average and down 13.6% over 12 months [Certain]. Vietnam currency, policy-rate and regulatory risk are unverified in the overlay [Certain], and a risk-off dollar could compress EM multiples further [Guessing].
## Bull case
A net-cash (-1.20x net debt/EBITDA), ROIC 51.6% TTM franchise trading at 11.1x P/E and 6.5x EV/EBITDA, both below their 5-year minimums (15.2x, 8.7x) and roughly a third below peer medians [Certain]. The FCF yield of 6.80% is real [Certain]. The direction change is favourable: ROIC, ROCE and operating margin rose over the last 12 months [Certain], and the five-year decline was a 2022 step-down from a FY2021 peak followed by stability, not a continuing slide [Certain]. The brand leads in infant formula where trust matters [Likely]. Beta 0.36 and Altman Z 6.62 make the downside defensive [Certain]. Mechanical base fair value 63,005 sits above the price; a modest re-rating toward the historical multiple range plus a sustained margin recovery gives the bull case [Likely].
## Decision
```json
{
  "ticker": "HOSE:VNM",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags FCF margin (3-year change -1.4pp, flat over the last year at 11.0% [CF-T,IS-T]); FCF conversion at 68.0% points to capex or working capital absorbing cash, not lost share. The 5-year fiscal decline is a FY2021-to-FY2022 step-down (operating margin 19.3% to 16.3%) followed by stability; the last 12 months reversed it (ROIC 45.2% to 51.6%, operating margin 15.7% to 18.1% [RA-T, IS-T]) with net cash intact (-1.20x [RA]); no evidence of lost share or a price cap.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Stagnant domestic demand keeps revenue growth near the 3.1% the price implies and the margin rebound fades with input costs, leaving the stock cheap but dead money. Vietnam country risk (VND, policy rate) is unverified rather than adverse in the overlay, so it is not the key risk, but it adds uncertainty.",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC Vietnamese dairy franchise trading below its own 5-year multiple range, with margins recovering over the last year.",
  "rationale": "Scorecard gives 3: top quality and net cash, but the value-blend discount is modest and there is no trend support (below the 200-day). Good but not compelling; cash is acceptable. Re-examine nearer the entry price or if FY2026 results confirm the margin recovery.",
  "price_at_decision": 54500,
  "price_date": "2026-12-11",
  "research_note": "research/HOSE-VNM/2026-12-12.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 35%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 35}},
    {"text": "Operating margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "Net debt/EBITDA (debt minus cash and short-term investments, balance sheet) rises above 0.0x: net cash lost"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 72767, "basis": "Margin recovery holds and EV/EBITDA re-rates toward its 5y min of 8.7x [RA], matching the mechanical bull fair value 72,767.01 [IS,BS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 63005, "basis": "Mechanical base fair value 63,005.00 (DCF 67% + EV/EBITDA 33%) as the multiple stays below its 5y range with steady earnings [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 43716, "basis": "Growth stays near the 3.1% the reverse DCF implies and margins fade, so value converges on the DCF bear 43,716.47 [IS,BS,CF]."}
  },
  "entry_price": 53554,
  "entry_basis": "valuation file: base 63,005 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
