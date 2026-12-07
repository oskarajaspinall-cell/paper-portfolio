# Evaluation: Oman India Fertiliser Company SAOG (MSM:OMIF) — 2026-12-07
## Bear case
OMIF is a single-plant urea producer: a commodity seller whose returns track the urea price, Omani gas cost and Indian offtake [Likely]. Margins this high look cyclical, not durable: gross margin slid from 65.6% to 58.0% over FY2023-TTM, and ROCE is down 5.6pp in 12 months, 8.9pp below its 2-year high of 53.0% [Certain]. Operating margin sits 2.1pp below its 2-year high [Certain]. The reverse DCF already prices revenue shrinking (-4.1% in year 1) and the market may be right that this is a peak [Likely]. Data is thin: every multiple, the 200-day average and the 12-month change are [data unavailable], so neither a discount to own history nor trend strength can be shown [Certain]. Price is below its 50-day average with -6.0% 3-month momentum [Certain]. Country risk (Indian subsidy policy, Omani gas pricing) is unverified by any official source [Guessing].
## Bull case
The balance sheet is pristine: net cash (net debt/EBITDA -1.08x), Altman Z 9.42 [Certain]. Cash generation is exceptional: TTM FCF margin 40.4%, up 8.8pp in a year, FCF conversion 107.6%, FCF yield 10.31% [Certain]. ROIC of 119.8% TTM is the 2-year high and operating margin is flat over 12 months, so the ROCE drop looks like a growing capital base (cash build) more than eroding economics [Likely]. Cost position (cheap gas, port access, assured offtake) is a real if narrow advantage [Likely]. H1 2026 showed record output and a debt-free balance sheet per the call transcript [Likely]. The mechanical DCF base fair value of 0.28 OMR sits well above the 0.20 close, with the bear case near today's price [Certain].
## Decision
```json
{
  "ticker": "MSM:OMIF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC and FCF margin rose over the last year and operating margin is flat (RA-T, IS-T); the ROCE fall is noted in the bear case but is not one of the scored metrics.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A urea price downturn from cyclical-peak margins on a single plant, with Indian offtake and Omani gas pricing unverified. Country risk is not shown as adverse by the overlay (unverified, context weight); the commodity cycle is the key risk, of which Indian subsidy policy is one channel.",
    "veto": null
  },
  "thesis": "A net-cash, high-FCF urea producer with a cost advantage, priced as if its peak-cycle margins will fade.",
  "rationale": "Exceptional cash returns and balance sheet, and the DCF base sits above the price, but this is a single-plant commodity producer with cyclical margins, no multiple history, no trend data and unverified country risk. The scorecard does not reach the buy bar; good but not compelling.",
  "price_at_decision": 0.20,
  "price_date": "2026-12-06",
  "research_note": "research/MSM-OMIF/2026-12-07.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 38%, showing the urea cycle turning against the cost advantage.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 38}},
    {"text": "FCF margin (TTM) falls below 30%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 30}},
    {"text": "Net cash is lost: net debt/EBITDA rises above 0x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1}},
    {"text": "A company or official release confirms a cut to Indian urea offtake/subsidy terms or a rise in Omani gas cost for the plant."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 0.30, "basis": "Margins hold near TTM levels (FCF margin 40.4% [CF-T]) and the price moves toward the DCF bull/base range of 0.28-0.31 [fair value section]."},
    "base": {"probability": 0.45, "target_price_12m": 0.23, "basis": "Urea normalises modestly; the 10.31% FCF yield [ST] supports a rerating part-way toward the 0.28 base fair value, which assumes margins the market already discounts (reverse DCF -4.1% [fair value section])."},
    "bear": {"probability": 0.30, "target_price_12m": 0.16, "basis": "Urea downturn: gross margin keeps sliding from 58.0% [IS] and ROCE extends its fall from 53.0% [RA-T]; price drops below the 52-week low of 0.18 [HI], below the DCF bear of 0.20 that is built on recent peak-like margins."}
  },
  "entry_price": 0.19,
  "entry_basis": "valuation file: base 0.28 x 0.85 rounds above the close, so set near the 52-week low of 0.18-0.20 [HI]; Python re-scores the price at which the scorecard reaches 4.",
  "replaces": null,
  "replacement_reason": null
}
```
