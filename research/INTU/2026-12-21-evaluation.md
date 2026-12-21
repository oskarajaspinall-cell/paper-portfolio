# Evaluation: Intuit Inc. (INTU) — 2026-12-21
## Bear case
The market is pricing AI substitution of tax and small-business software, and the evidence of pressure is real: management lowered full-year revenue growth guidance to 8%-9% on Credit Karma headwinds [Certain], and the new 10-Q risk factors add free and low-cost competition, government-provided filing and AI-driven fraud [Certain]. If TurboTax pricing breaks, record margins (operating 29.8%, FCF 41.3%) are a peak, not a floor [Guessing]. Gross margin has slipped 1.2pp over five years [Certain]. The trend is broken: 17.0% below the 200-day average, the 50-day 7.5% below the 200-day and a 12-month change of -58.0% [Certain]. The mechanical fair value is flagged unreliable and its bear value (254.55) and the DCF bear (224.58) sit below the price [Certain]. The Mailchimp sale shrinks the revenue base [Likely]. A cheap multiple can stay cheap if the terminal value is genuinely impaired [Guessing].

## Bull case
Nothing in the numbers is falling: over the last year ROIC rose from 18.7% to 22.7%, operating margin from 26.7% to 29.8% and FCF margin from 32.9% to 41.3%, all at 2-year highs [Certain]. EBIT and EPS guidance were held despite the revenue cut [Likely]. Every multiple sits below its own 5-year minimum: P/E 15.8x vs 18.9x, P/FCF 8.1x vs 10.0x, a 12.37% FCF yield, and a discount to the peer median on all five multiples [Certain]. The reverse DCF implies -4.8% revenue growth in year 1, which a company guiding to growth does not show [Certain]. Net debt/EBITDA is 0.33x and shares fell 3.10% YoY, so buybacks at this yield compound per-share value [Certain]. The Anthropic (QuickBooks in Claude) and Chime partnerships extend distribution rather than displace it [Likely]. Mailchimp's sale for about $3.68 billion [company-reported] recycles a non-core asset [Likely].

## Decision
```json
{
  "ticker": "INTU",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over 1 or 3 years: ROIC 22.7% vs 18.7%, operating margin 29.8% vs 26.7%, FCF margin 41.3% vs 32.9% a year earlier, each at its 2-year high [RA-T, IS-T, CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "AI-led disintermediation of TurboTax and Credit Karma (free/low-cost and government filing, per the 10-Q risk factors) eroding consumer pricing and volumes; the revenue guidance cut on Credit Karma shows pressure has started, but margins and EBIT guidance are intact so far. The macro overlay is context only with no adverse country risk.",
    "veto": null
  },
  "thesis": "A low-debt financial-software franchise with ROIC, operating and FCF margins at 2-year highs trades below its own 5-year minimum multiples at a 12.37% FCF yield, pricing a revenue decline that its held EBIT guidance does not show.",
  "rationale": "Quality, direction and balance sheet score fully and every multiple sits below its 5-year minimum; the AI threat to the consumer franchise and a broken price trend keep it at 4, not 5. Evidence is unchanged since the 4 December HOLD and the position is near its conviction size, so HOLD rather than ADD.",
  "price_at_decision": 277.76,
  "price_date": "2026-12-18",
  "research_note": "research/INTU/2026-12-21.md",
  "triggers": [
    {"text": "TTM ROIC falls below 16%, giving up most of the rise from 18.7% a year earlier to 22.7%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 16}},
    {"text": "TTM FCF margin falls below 33%, back to the level of a year earlier, showing the cash engine weakening.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 33}},
    {"text": "TTM operating margin falls below 25%, showing pricing or volume pressure in tax and accounting.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "A company filing or release reports a year-on-year decline in Consumer (TurboTax) or Global Business Solutions revenue, or guides full-year revenue below the prior year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 485.57, "basis": "Margins hold through the tax season and the multiple re-rates toward the DCF base value of 485.57 [IS,CF,RA], deliberately below the flagged-unreliable blended base of 597.87."},
    "base": {"probability": 0.5, "target_price_12m": 332, "basis": "Earnings hold per the unchanged EBIT/EPS guidance (UBS transcript, /stocks/intu/transcripts/809563-30th-annual-ubs-global-technology-and-ai-conference/) and P/E recovers only to its 5y minimum of 18.9x [RA] on TTM EPS, well short of the unreliable mechanical base."},
    "bear": {"probability": 0.25, "target_price_12m": 224.58, "basis": "AI-led erosion of TurboTax and Credit Karma (10-Q risk factors, sec.gov) pushes the stock to the DCF bear value of 224.58 [IS,CF,RA]."}
  },
  "entry_price": null,
  "entry_basis": "Already at conviction 4 at today's price; no lower price is needed for a buy-level conviction.",
  "replaces": null,
  "replacement_reason": null
}
```
