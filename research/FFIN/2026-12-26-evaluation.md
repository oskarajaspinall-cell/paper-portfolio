# Evaluation: First Financial Bankshares (FFIN) — 2026-12-26
## Bear case
The stock is down 21.4% in three months and sits 20.3% below its 200-day average with RSI 21.9, and neither the filings nor the headlines explain why [Certain]. A fall that size in a bank with no identified cause often points to credit, and the Q3 10-Q MD&A adds language on how sensitive the allowance for credit losses is to credit quality [Likely]. FCF margin is down 2.2pp over the last 12 months and 5.8pp below its 2-year high. That is the Direction change line, and it would matter if it reflected deposit or credit strain [Guessing]. P/B of 2.0x is still double the peer median of 1.0x, so a de-rating to peer levels has far to run [Likely]. The fair value is flagged unreliable (methods disagree 2.4x) and its base equals the price: no margin of safety [Certain]. Royalty fees and Texas credit track oil [Likely].
## Bull case
ROE is 15.9% TTM, up from 13.2% in FY2021 [Certain]. Q3 net earnings rose 42.2% year on year and NIM widened 11bp to 3.91% [company-reported] [Likely]. P/E of 12.5x is below its 5-year minimum of 16.8x, P/FCF of 11.0x is below its 14.9x minimum, and the FCF yield is 9.12% [Certain]. That is the cheapest this franchise has been in five years, even though its earnings are rising [Likely]. The FCF-margin dip comes from a very high base, and FCF/NI is still 112.7%, so it reads as normal bank cash-flow noise rather than a broken model [Likely]. The low-cost, sticky Texas deposit base and the Austin expansion support organic growth, and an enlarged buyback runs to July 2027 [company-reported] [Likely]. The macro overlay finds that rates explain little of the fall, which leaves room for a re-rating if Q4 results on Jan 21, 2027 confirm credit is clean [Likely].
## Decision
```json
{
  "ticker": "FFIN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE Texas deposit franchise at its lowest P/E in five years, but an unexplained sharp fall with a broken trend and an unreliable fair value leaves no measured edge.",
  "rationale": "Quality is good and the multiples are historically low, but the price is in a downtrend, the base fair value sits at the price and the cause of the fall (possibly credit) is unidentified. This is good but not compelling, so the scorecard does not reach the buy bar. Re-check after the Q4 results.",
  "price_at_decision": 25.29,
  "price_date": "2026-12-24",
  "research_note": "research/FFIN/2026-12-26.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (48.8% TTM vs 51.0% a year earlier [CF-T]). Earnings are rising: ROE is 15.9% TTM vs 14.4% FY2025 [RA], Q3 net earnings are up 42.2% [company-reported] (sec.gov 10-Q), and FCF/NI is still 112.7% [CF,IS]. This is bank cash-flow timing, not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "The unexplained 21.4% three-month fall may be pricing an emerging credit problem (the 10-Q MD&A stresses allowance sensitivity), which would cut ROE and compress the P/B premium toward peers. The macro overlay finds no adverse country risk: it is a US-only USD reporter, and rates explain little of the fall.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 12%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Net margin (TTM) falls below 38%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 38}},
    {"text": "FCF margin (TTM) falls below 40%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 40}},
    {"text": "A 10-Q shows net interest margin back below 3.7% [company-reported], reversing the margin expansion"}
  ],
  "scenarios": {
    "bull": {"probability": 0.3, "target_price_12m": 31.47, "basis": "Q4 credit is clean and the market prices the rising ROE: value converges on the FCFE DCF base of 31.47 [IS,CF,RA], with P/E still below its 16.8x 5-year minimum [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 27.8, "basis": "P/B recovers to its 2.2x 5-year minimum [RA] on stable 15.9% ROE [RA], with the macro overlay's neutral, small tilt (research/FFIN/2026-12-26-macro.md) leaving the odds unchanged."},
    "bear": {"probability": 0.25, "target_price_12m": 20.0, "basis": "The fall proves to be credit stress, and value drops to the P/B+ROE bear of 20.00 [IS,BS,RA] as the P/B premium over the 1.0x peer median compresses."}
  },
  "entry_price": 21.47,
  "entry_basis": "valuation file: base 25.26 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
