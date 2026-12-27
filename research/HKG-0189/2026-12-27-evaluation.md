# Evaluation: Dongyue Group Limited (HKG:0189) — 2026-12-27
## Bear case
This is a commodity chemicals spread business at or near peak margins, so its low multiples are probably a cyclical trap [Likely]. ROIC went from 27.1% (FY2021) to 2.8% (FY2023) and back to 16.8% TTM. The 5-year trend is down even after the last 12 months' rebound, and the FY2023 trough shows how quickly it can reverse [Certain]. The Direction change lines (ROIC, ROCE and operating margin rising over the last year against falling 5-year trends) come from spread recovery, not any structural gain we can see [Likely]. The share is 26.6% below its 200-day average and fell 56.5% in six months, so the market is already pricing a rollover that we cannot explain because the company site was blocked [Certain]. The through-cycle DCF base of 7.23 sits below the close, and fair value is flagged unreliable [Certain]. There is no evidence of a moat [Likely], and the shares grew 3.06% [Certain].
## Bull case
The balance sheet is net cash (net debt/EBITDA -1.46x), with Altman Z 4.49 and Piotroski F 7, so a downturn would not threaten survival [Certain]. Cash conversion is real: FCF margin is 16.6% TTM and FCF/NI 131.3%, giving an 18.16% FCF yield [Certain]. EV/EBITDA of 3.1x is at its 5-year minimum, P/FCF is below its 5-year low, and P/E is 7.1x against a 17.0x peer median [Certain]. Over the last 12 months every return and margin metric rose (operating margin +5.9pp, FCF margin +8.0pp) [Certain]. If spreads merely hold, P/E rerating toward its 10.8x 5-year median would be worth a lot [Likely]. Fluoropolymer and silicone niches may give some protection [Guessing].
## Decision
```json
{
  "ticker": "HKG:0189",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "Python finds nothing falling over 1 or 3 years: the last 12 months are all rising (ROIC 10.0% -> 16.8% [RA-T]). The 5-year fall reflects the FY2023 cyclical trough (ROIC 2.8% [RA]) with the balance sheet intact (net debt/EBITDA -1.46x [RA]).", "moat": "none", "key_risk": "high", "key_risk_text": "The chemical spread cycle rolling over from near-peak TTM margins (operating margin 19.2% vs 2.7% in FY2023 [IS]); the 56.5% six-month price fall suggests the market expects it, and we cannot verify the cause. China country risk is not adverse in the overlay (CNY stable, no confirmed regulatory event), so it is not the key risk; a capacity curb or tariff would act on spreads anyway.", "veto": null},
  "thesis": "A net-cash, high-FCF chemicals maker on trough multiples of what are probably near-peak earnings: cheap, but a cyclical with no moat and a falling share price we cannot explain.",
  "rationale": "Discount multiples and strong cash conversion are offset by cyclical, near-peak margins, no evidence of a moat, an unreliable fair value whose best method (through-cycle DCF) sits below the price, and an unexplained six-month collapse. Good but not compelling: AVOID.",
  "price_at_decision": 9.11,
  "price_date": "2026-12-24",
  "research_note": "research/HKG-0189/2026-12-27.md",
  "triggers": [
    {"text": "ROIC TTM falls below 10% (cycle rolling over)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin TTM falls below 12%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12}},
    {"text": "FCF margin TTM falls below 5%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 13.8, "basis": "Spreads hold and P/E rerates toward its 5y median 10.8x [RA] on TTM earnings, still below the 17.0x peer median [P]."},
    "base": {"probability": 0.45, "target_price_12m": 9.5, "basis": "Margins fade from near-peak TTM levels [IS-T] while P/E drifts up from 7.1x toward its median, roughly offsetting; between the through-cycle DCF base 7.23 and the EV/EBITDA base [valuation file], which disagree 3.0x."},
    "bear": {"probability": 0.30, "target_price_12m": 7.0, "basis": "The cycle rolls over as in FY2023 (operating margin 2.7% [IS]); price falls to around the through-cycle DCF base 7.23 and P/B toward its 5y low 0.7x [RA]."}
  },
  "entry_price": 7.0,
  "entry_basis": "From the valuation file: through-cycle DCF base 7.23, rounded down for a margin of safety, used instead of the blended base because the fair value is flagged unreliable; at that level the value would not depend on peak earnings.",
  "replaces": null,
  "replacement_reason": null
}
```
