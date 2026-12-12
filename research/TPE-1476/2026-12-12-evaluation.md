# Evaluation: Eclat Textile Co., Ltd. (TPE:1476) — 2026-12-12
## Bear case
Eclat is a contract maker for a few large sportswear brands; customer concentration and the revenue split by country are unverified, so one brand cutting orders could hit volumes hard [Guessing]. ROIC (39.4%) and ROCE (31.5%) both peaked in March 2025 and sit well below those highs; the latest year is a recovery, not proof the peak returns. The 3-year rolling FCF margin is down 1.4pp and cash conversion swings widely (5.6% in FY2021) [Certain]. The price has run +36.6% in 3 months and sits +14.6% above its 50-day average; part of the valuation case is trend strength, so a slowdown in brand orders could de-rate it quickly [Likely]. It trades at a premium to Taiwanese textile peers on P/E and EV/EBITDA [Certain]. A weaker TWD flatters reported growth and could reverse [Likely].
## Bull case
A net-cash (net debt/EBITDA -1.28x), very high-return business: TTM ROIC 32.7%, operating margin 20.5%, FCF margin 19.5%, all up over the last year [Certain]. P/E of 16.1x and EV/EBITDA of 10.8x sit below their own 5-year minimums, and the reverse DCF prices only 0.5% year-1 revenue growth [Certain]. FCF yield is 7.12% with no dilution [Certain]. Development know-how in functional knits makes brand relationships sticky [Guessing]. The 12-month change is only +0.2%, so the recent rally recovers lost ground rather than stretching a multiple [Likely]. Base fair value of 454.06 sits above the price, and the EV/EBITDA method at 552.69 is higher still [Certain].
## Decision
```json
{
  "ticker": "TPE:1476",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only the 3-year rolling FCF margin is falling (-1.4pp); the last year rose +3.5pp and FCF conversion swings with working capital (5.6% FY2021, 130.6% FY2025) [CF], so it is timing, not a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Order cuts from a few concentrated brand customers (unverified mix) that would also de-rate a price extended +36.6% in 3 months. Taiwan country risk is not the key risk: the TWD weakened, a translation tailwind, and no adverse rate or regulatory action was found (macro overlay).",
    "veto": null
  },
  "thesis": "A net-cash, 30%+ ROIC fabric maker for global sportswear brands trades below its own 5-year minimum P/E and EV/EBITDA, pricing almost no growth.",
  "rationale": "High quality and cheap on its own history, but customer concentration is unverified, returns sit below their 2025 peak and the price has already rallied sharply; the scorecard does not reach the buy bar. Good but not compelling: AVOID, watched at the entry price.",
  "price_at_decision": 394.00,
  "price_date": "2026-12-11",
  "research_note": "research/TPE-1476/2026-12-12.md",
  "triggers": [
    {"text": "TTM ROIC falls below 22%, under the five-year low of 26.5%, showing brand pricing pressure.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 22}},
    {"text": "TTM operating margin falls below 17%, under the FY2021 level of 17.8%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "TTM FCF margin falls below 10%, under the FY2024 level of 11.5%, showing cash generation breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA (ratios page) rises above 0.5x, losing the net cash position."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 552.69, "basis": "EV/EBITDA re-rates toward its own history, matching the fair-value EV/EBITDA base of 552.69 [fair value, RA] as ROIC holds at 32.7% [RA-T]."},
    "base": {"probability": 0.5, "target_price_12m": 430.00, "basis": "Margins hold near TTM 20.5% [IS-T] and multiples recover partly toward the blended base fair value of 454.06, held back by the premium to peers [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 300.00, "basis": "Brand order cuts push returns further below the 39.4% peak [RA-T] and the 3-month rally reverses toward the 311.00 swing low [HI]; the mechanical bear of 184.11 rests on a DCF bear of 54.80 that ignores the net cash and is not used."}
  },
  "entry_price": 385.95,
  "entry_basis": "valuation file: base 454.06 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
