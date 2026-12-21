# Evaluation: Gentex Corporation (GNTX) — 2026-12-21
## Bear case
The cheapness may be a value trap. Q3 automotive sales fell on China, a lost Volkswagen mirror program and 15% fewer mirror units shipped [company-reported] (https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm): that is lost share, not just a weak cycle [Likely]. ROIC fell from 22.3% (FY2021) to 17.6% TTM, operating margin from 23.7% to 18.8%, and the Direction change lines show ROIC 2.6pp and operating margin 2.5pp below their 2-year highs, with FCF margin down from 19.4% to 17.2% in the last year [Certain] [RA, IS-T, CF-T]. The VOXX audio mix and the new electronics manufacturing unit dilute margins and add execution risk [Guessing]. Q3 also booked an impairment on a technology investment and higher loan credit-loss reserves [company-reported]. The price is 12.2% below its 200-day average with 6-month momentum of -24.2% and short interest of 9.67% rising [Certain] [ST, HI]: the market is not yet calling a bottom.

## Bull case
A net-cash, high-return franchise priced as if in decline. P/E of 10.5x and EV/EBITDA of 6.6x sit below the bottom of their own 5-year ranges, FCF yield is 11.13% and the reverse DCF implies -7.6% revenue growth in year 1 [Certain] [RA, ST]. Returns remain well above the quality bar: ROIC 17.6%, ROCE 19.4%, flat to up over the last year [Certain] [RA-T]. FCF conversion of 113.3% and a 5.04% fall in shares outstanding show cash going back to owners [Certain] [CF, ST]. Management backs FY2027 revenue guidance of $2.8–$2.9 billion on new technology and content (transcript headline, fact sheet) [Likely]; part of the margin hit is precious-metal cost and launch timing, which can reverse [Likely]. The mechanical base fair value of 34.97 is well above the price and the bear of 18.86 is close to it [Certain].

## Decision
```json
{
  "ticker": "GNTX",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A net-cash, high-ROIC mirror franchise trading below its 5-year multiple range, but with program losses eroding share and margins.",
  "rationale": "Hold band keeps conviction 4: deep value, net cash and ROIC still in the high teens. No ADD: the decline is partly lost share (VW, China), the trend is down, and there is no evidence yet that program losses have stopped. Position stays at its current size.",
  "price_at_decision": 19.66,
  "price_date": "2026-12-18",
  "research_note": "research/GNTX/2026-12-21.md",
  "scorecard": {
    "decline_cause": "structural",
    "decline_evidence": "Q3 10-Q cites a lost Volkswagen mirror program, China weakness and 15% fewer mirror units shipped (https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm): lost share, only partly offset by temporary precious-metal costs.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Further OEM mirror program losses that turn the share erosion into a lasting fall in returns; macro overlay is context only with no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 16%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 16}},
    {"text": "ROIC (TTM) falls below 14%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 14}},
    {"text": "FCF margin (TTM) falls below 12%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "A 10-Q cites another OEM mirror program loss, or mirror unit shipments fall more than 15% year on year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 34.42, "basis": "Program losses stop and FY2027 guidance of $2.8–$2.9 billion is met, so the DCF base of 34.42 [IS,CF] is earned."},
    "base": {"probability": 0.45, "target_price_12m": 24.12, "basis": "Margins stabilise near 18.8% TTM [IS-T] and EV/EBITDA recovers toward its 5y low of 8.3x [RA], the EV/EBITDA bear value of 24.12."},
    "bear": {"probability": 0.3, "target_price_12m": 16.22, "basis": "Further program losses push margins lower, matching the DCF bear of 16.22 [IS,CF], below the blended bear of 18.86."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle to an ADD: it already sits below its 5-year multiple range; the obstacle is evidence that program losses and margin erosion have stopped.",
  "replaces": null,
  "replacement_reason": null
}
```
