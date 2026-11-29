# Evaluation: Camurus AB (publ) (STO:CAMX) — 2026-11-28
## Bear case
[Certain] The price is extended. It sits 37.6% above its 200-day average with RSI at 80.1, after a 6-month gain of 52.4%. EV/Sales of 17.9x is above its own 5y max, and every multiple is far above the peer medians. [Certain] The FDA decision on CAM2029 is due 18 December, and the agency has refused the drug twice. [Likely] The price already assumes approval and continued Brixadi growth, so a third refusal or a slowdown would de-rate it sharply. SORENTO data follows in 1Q 2027. [Certain] The mechanical base fair value of 664.40 SEK is below the close, and even the bull case of 731.06 is below it. FCF yield is only 1.70%. [Certain] Direction change: TTM ROIC fell from 133.5% to 99.3%, ROCE from 21.9% to 17.8%, and operating margin slipped 1.7pp. [Likely] Revenue rests on a few depot products.

## Bull case
[Certain] This is an exceptional business with net cash: gross margin 93.2%, operating margin 37.4%, FCF margin 33.4%, net debt/EBITDA -4.64x and Altman Z 33.22. [Certain] FCF margin rose 7.7pp over the last year, and FCF conversion is 107.2% of net income. [Likely] The decline in ROIC is about the capital base, not lost economics. Returns are still very high, and operating margin is up over 3 years. [Likely] FluidCrystal formulation IP and the manufacturing and regulatory barriers in depot buprenorphine form a narrow moat. Management guides 2027 growth from market expansion and acromegaly launches. [Certain] P/E and EV/EBITDA sit near the bottom of their own 5y ranges (7% and 6%), and the 12-month change is +29.0% with beta at 0.42. [Guessing] If CAM2029 is approved in December, it removes a long overhang.

## Decision
```json
{
  "ticker": "STO:CAMX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC, ROCE and operating margin are lower over the last 12 months, but FCF margin rose 7.7pp to 33.4% [CF-T,IS-T], operating margin is +1.9pp over 3 years [IS-T], and the company is funding the commercial build-out and acromegaly launch from net cash (net debt/EBITDA -4.64x [RA]); this points to investment and a larger capital base, not lost share.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "The FDA decision on CAM2029 is due 18 December after two refusals, and the price is 37.6% above its 200-day average with RSI 80.1 and EV/Sales above its 5y max. A third refusal or slower Brixadi growth would de-rate an extended multiple.",
    "veto": {"code": "binary_event", "reason": "The CAM2029 FDA decision (PDUFA 18 December 2026, after two refusals) falls within weeks, and the price after a 52.4% six-month run already discounts approval; the score cannot see this binary outcome."}
  },
  "thesis": "A net-cash, very high-margin depot-injectables franchise that is working, but priced above its mechanical fair value range ahead of a binary FDA decision on CAM2029.",
  "rationale": "Quality is excellent and the trend is strong, but the price sits above even the bull fair value, multiples are far above peers, and an FDA decision with two prior refusals lands within weeks. That binary event caps conviction at 3, so this is an AVOID. Re-check after the PDUFA outcome or at a lower price.",
  "price_at_decision": 800.00,
  "price_date": "2026-11-27",
  "research_note": "research/STO-CAMX/2026-11-28.md",
  "triggers": [
    {"text": "TTM operating margin falls below 30%, giving up most of the step-up to 37.4% and showing pricing or competition pressure on Buvidal/Brixadi.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM ROIC falls below 60%, showing the decline from 133.5% is eroding economics, not only a larger capital base.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
    {"text": "TTM FCF margin falls below 25%, reversing the rolling rise to 33.4%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "The FDA refuses CAM2029 a third time, or SORENTO results are negative (company release)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 880, "basis": "CAM2029 is approved in December and the 2027 market expansion arrives as guided [OV transcript], so earnings grow and P/E holds near the current 63.6x [RA], above the bull fair value of 731.06 because the EV/Revenue model can't see the launch."},
    "base": {"probability": 0.45, "target_price_12m": 731, "basis": "Brixadi and Buvidal keep growing but the multiple compresses toward the low end of its 5y P/E range (49.9x min [RA]), landing at the fact sheet's bull fair value of 731.06."},
    "bear": {"probability": 0.30, "target_price_12m": 560, "basis": "A third FDA refusal of CAM2029 de-rates EV/Sales from 17.9x toward its 5y median of 14.7x [RA], below the bear fair value of 599.35."}
  },
  "entry_price": 564.74,
  "entry_basis": "valuation file: base 664.40 x 0.85; re-check also after the 18 December CAM2029 decision removes the binary event.",
  "replaces": null,
  "replacement_reason": null
}
```
