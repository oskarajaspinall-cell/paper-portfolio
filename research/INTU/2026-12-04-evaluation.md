# Evaluation: Intuit Inc. (INTU) — 2026-12-04
## Bear case
The market is pricing AI disintermediation of the consumer franchise, and management has just conceded part of it: full-year revenue growth guidance was lowered to 8%-9% on Credit Karma headwinds [Certain]. The newly added 10-Q risk language names free and low-cost offerings, government tax-filing programs and AI-enabled fraud [Certain]. If TurboTax pricing breaks, today's record margins (operating 29.8%, FCF 41.3%) are a peak, not a floor [Guessing]. Gross margin has slipped 1.2pp over five years [Certain]. The price trend is broken: 20.1% below the 200-day average, the 50-day below the 200-day and a 12-month change of -56.8%, so there is no trend support and momentum sellers may not be done [Certain]. The mechanical base fair value is flagged unreliable, and the DCF bear value (221.69) sits below the price [Certain]. The Mailchimp sale shrinks the revenue base [Likely].

## Bull case
Nothing in the numbers is falling yet: ROIC rose from 18.7% to 22.7% over the last year, operating margin from 26.7% to 29.8% and FCF margin from 32.9% to 41.3%, all at 2-year highs [Certain]. EBIT and EPS guidance were held despite the revenue cut [Likely]. Every multiple sits below its own 5-year minimum: P/E 16.0x vs a 18.9x low, P/FCF 7.9x, a 12.61% FCF yield, and a discount to peers on all five multiples [Certain]. The reverse DCF implies -5.0% revenue growth in year 1, which a company guiding to growth does not show [Certain]. Net debt/EBITDA is 0.33x and the share count is shrinking 3.10% a year, so buybacks at this yield compound per-share value [Certain]. QuickBooks' accountant distribution and switching costs are the less AI-exposed half [Likely]. Selling Mailchimp recycles a non-core asset into cash [Likely].

## Decision
```json
{
  "ticker": "INTU",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists no falling ROIC, operating margin or FCF margin over 1 or 3 years: ROIC 22.7% vs 18.7%, operating margin 29.8% vs 26.7%, FCF margin 41.3% vs 32.9% a year earlier [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "AI-led disintermediation of TurboTax and Credit Karma (free/low-cost and government filing, per the 10-Q risk factors) eroding consumer pricing; the revenue guidance cut on Credit Karma shows it has started, but margins and EBIT guidance are intact so far. Macro overlay is context only, no adverse country risk.",
    "veto": null
  },
  "thesis": "A low-debt financial-software franchise with ROIC, operating and FCF margins at 2-year highs trades below its own 5-year minimum multiples at a 12.61% FCF yield, pricing a revenue decline that its held EBIT guidance does not show.",
  "rationale": "Quality, direction and balance sheet are top-scoring and the price sits below every 5-year multiple minimum; the AI threat to the consumer franchise and a broken price trend keep it at conviction 4, not 5. The position is near its conviction size and cash is close to the floor, so HOLD rather than ADD.",
  "price_at_decision": 272.51,
  "price_date": "2026-12-03",
  "research_note": "research/INTU/2026-12-04.md",
  "triggers": [
    {"text": "TTM ROIC falls below 16%, giving up most of the rise from 18.7% a year earlier to 22.7%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 16}},
    {"text": "TTM FCF margin falls below 33%, back to the level of a year earlier, showing the cash engine weakening.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 33}},
    {"text": "TTM operating margin falls below 25%, showing pricing or volume pressure in tax and accounting.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "A company filing or release reports a year-on-year decline in Consumer (TurboTax) revenue or guides full-year revenue below the prior year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 479.34, "basis": "Margins hold through the tax season and the multiple re-rates toward the DCF base value of 479.34 [IS,CF,RA], still below the flagged-unreliable blended base of 593.72."},
    "base": {"probability": 0.5, "target_price_12m": 322, "basis": "Earnings hold per the unchanged EBIT/EPS guidance (UBS transcript, /stocks/intu/transcripts/809563-30th-annual-ubs-global-technology-and-ai-conference/) and P/E recovers only to its 5y minimum of 18.9x [RA], well short of the unreliable mechanical base."},
    "bear": {"probability": 0.25, "target_price_12m": 221.69, "basis": "AI-led erosion of TurboTax and Credit Karma (10-Q risk factors, sec.gov) pushes the stock to the DCF bear value of 221.69 [IS,CF,RA]."}
  },
  "entry_price": null,
  "entry_basis": "Already at conviction 4 at today's price; no lower price is needed for a buy-level conviction.",
  "replaces": null,
  "replacement_reason": null
}
```
