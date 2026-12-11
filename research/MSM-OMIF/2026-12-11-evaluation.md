# Evaluation: Oman India Fertiliser Company SAOG (MSM:OMIF) — 2026-12-11
## Bear case
This is a single-site commodity urea producer whose TTM returns (ROIC 119.8%, FCF margin 40.4%) likely sit near a cyclical high [Likely]. ROCE is down 5.6pp in a year and 8.9pp below its 2-year high; operating margin is 2.1pp below its 2-year high and gross margin has fallen over five years [Certain]. The drivers are higher gas cost under the new agreement and a "creaming" profit-share that caps upside in strong urea markets [Likely]: the downside is open, the upside contractually shared. Fair value rests on one DCF built on TTM FCF, with every multiple [data unavailable], so the 0.29 base is fragile [Likely]. The fall to the entry price has no explaining headline, but the next results are not until Jun 10, 2027, so the market may be pricing a weaker urea cycle [Guessing]. Institutional ownership 0.2% and missing beta/200-day data point to thin liquidity [Likely]. Omani policy is unverified [Certain].

## Bull case
Contracted cheap Omani gas to 2035 and guaranteed offtake with Indian partners give a cost and volume position rivals cannot easily copy [Likely]. The balance sheet is net cash (net debt/EBITDA -1.08x) with Altman Z 9.42, and FCF conversion is 107.6% [Certain]. FCF margin is up 8.8pp and ROIC up 39.1pp over 12 months, while operating margin is flat over the year: the decline flagged is in ROCE off a peak, not a broken model [Certain]. At a 10.52% FCF yield, the reverse DCF already implies revenue falling 5.1% next year, and even the mechanical bear fair value of 0.21 sits above the 0.20 close [Certain]. Most earnings are paid out as dividends [Likely]. The pullback to the entry price came with no adverse news [Certain]; the H1 2026 results were strong [Likely].

## Decision
```json
{
  "ticker": "MSM:OMIF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds none of ROIC, operating margin or FCF margin falling over 1 or 3 years; the flagged ROCE drop and operating margin below its 2-year high reflect urea-price normalisation and a contracted gas-cost reset, with the net-cash balance sheet intact (net debt/EBITDA -1.08x [BS]; gas agreement and creaming mechanism per https://stockanalysis.com/quote/msm/OMIF/transcripts/738498-h1-2026/).",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Urea prices fall from a cyclical high while the new gas agreement raises costs and the creaming mechanism caps upside, so TTM FCF (the sole basis of the only fair-value method) overstates normal earnings; the bear case tags this Likely, hence high. Country risk is not the key risk: the macro overlay finds no confirmed adverse Omani or Indian event (rupee firmer), though Omani policy is unverified.",
    "veto": null
  },
  "thesis": "A net-cash, contracted-gas urea producer at a 10.52% FCF yield whose price discounts a revenue decline, but whose earnings likely sit near a cyclical high with upside capped by creaming and a one-method fair value.",
  "rationale": "No new results, guidance or information since the AVOID 3 of 2026-12-07, and the price is little changed, so the same evidence gives the same verdict. Cash generation and balance sheet are excellent, but likely peak-cycle earnings, a higher gas cost, capped upside and a single-method fair value keep conviction at 3.",
  "price_at_decision": 0.20,
  "price_date": "2026-12-10",
  "research_note": "research/MSM-OMIF/2026-12-11.md",
  "triggers": [
    {"text": "ROIC TTM falls below 40% (statistics page).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 40}},
    {"text": "FCF margin TTM falls below 25% (statistics page).", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Operating margin TTM falls below 30% (statistics page).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "Loss or non-renewal of the Indian offtake, or the gas supply cut or materially repriced, per company releases."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 0.32, "basis": "Urea stays firm and FCF holds near TTM, so the mechanical DCF bull fair value of 0.32 [IS,CF,RA] is reached."},
    "base": {"probability": 0.5, "target_price_12m": 0.24, "basis": "Earnings ease from the cyclical high as the gas reset bites (transcript, https://stockanalysis.com/quote/msm/OMIF/transcripts/738498-h1-2026/), so the price recovers only to its 52-week high of 0.24 [HI], below the DCF base of 0.29 that extrapolates peak TTM FCF."},
    "bear": {"probability": 0.25, "target_price_12m": 0.18, "basis": "A weaker urea cycle plus higher gas cost cuts FCF and the price revisits its 52-week low of 0.18 [HI], below the DCF bear of 0.21 because that model still starts from TTM FCF."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the default base 0.29 x 0.85 already sits above today's price, and the doubt is whether TTM earnings are a cyclical peak under a higher gas cost, which a lower price does not resolve; evidence of earnings holding through the next results would.",
  "replaces": null,
  "replacement_reason": null
}
```
