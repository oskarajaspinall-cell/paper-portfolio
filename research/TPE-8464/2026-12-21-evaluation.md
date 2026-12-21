# Evaluation: Nien Made Enterprise Co., LTD. (TPE:8464) — 2026-12-21
## Bear case
The price already sits at the mechanical base fair value of 352.58 TWD against a 350.00 close, so there is no margin of safety [Certain]. Returns are slipping: TTM ROIC fell from 46.8% to 41.4% in 12 months and sits 36.3pp below its 2-year high; ROCE fell from 28.4% to 25.5% [Certain]. Whether that is a swelling cash pile or softer demand is unverified [Guessing]. Revenue by country is [data unavailable] and the company site was blocked, so a large, tariff- or housing-sensitive foreign market (e.g. the US) cannot be ruled out [Guessing]. The stock trades 2.5% below its 200-day average and is down 5.7% over 12 months, so there is no trend support [Certain]. Peers trade at 5.8x EV/EBITDA against 8.8x here [Certain]. Insiders own 40.79%, concentrating control [Likely]. Taiwan's central bank raised its rate to 2.125% on 2026-12-17, a small headwind to the multiple [Likely].

## Bull case
This is an exceptional business: 59.8% gross margin, 28.7% operating margin, 21.2% FCF margin and 41.4% ROIC, with net cash (-1.42x net debt/EBITDA) [Certain]. Gross margin rose every year from 54.4% to 59.8%, so pricing power looks intact, and the ROIC drift likely reflects capital or cash build-up rather than weaker economics [Likely]. Valuation is low against its own history: EV/EBITDA 8.8x and P/FCF 15.4x are below their 5-year minimums, P/E 15.0x near the bottom of its range, FCF yield 6.48% [Certain]. The reverse DCF implies only 3.5% year-1 revenue growth [Certain]. A return of EV/EBITDA towards its 10.3x median would lift the price well above today [Likely]. Altman Z of 9.02 and a 0.75 beta limit downside [Certain].

## Decision
```json
{
  "ticker": "TPE:8464",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, net-cash window-coverings maker that is cheap against its own history but priced at its base fair value, with returns drifting down and no uptrend.",
  "rationale": "Quality and balance sheet are excellent and multiples sit at 5-year lows, but the price equals base fair value, the stock is below its 200-day average, and ROIC/ROCE are falling with the cause and revenue mix unverified. Good but not compelling: AVOID, re-research at the entry price.",
  "price_at_decision": 350.00,
  "price_date": "2026-12-18",
  "research_note": "research/TPE-8464/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC fell over the last year while gross margin rose to 59.8% and operating margin held (-0.5pp) [IS-T]; the 3-year FCF margin fall reflects a FY2025 dip to 18.4% that has since recovered to 21.2% (+1.2pp in 12 months) [CF-T]. With net cash of -1.42x [RA], the ROIC drop points to a larger capital/cash base rather than lost pricing (note section 2, [Guessing]).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "End-market demand in an unverified foreign market (revenue mix [data unavailable]) turning down, which would show up as falling margins and confirm the ROIC slide is structural. The Taiwan rate hike to 2.125% (macro overlay) is adverse country risk but not the key risk: the company holds net cash, so a higher policy rate touches the multiple only slightly.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 30%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "Gross margin (TTM) falls below 54%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 54}},
    {"text": "FCF margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 398.67, "basis": "EV/EBITDA re-rates from 8.8x towards its 5y median 10.3x [RA], matching the EV/EBITDA method's base value in the fact sheet's fair value table."},
    "base": {"probability": 0.5, "target_price_12m": 352.58, "basis": "Margins hold near 28.7% operating [IS] and the price tracks the blended base fair value; macro overlay weight is context, so no tilt."},
    "bear": {"probability": 0.25, "target_price_12m": 296.60, "basis": "ROIC keeps sliding from 41.4% [RA-T] as demand softens, and the price falls to the blended bear fair value."}
  },
  "entry_price": 299.69,
  "entry_basis": "valuation file: base 352.58 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
