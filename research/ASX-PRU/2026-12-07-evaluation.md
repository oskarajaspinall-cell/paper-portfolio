# Evaluation: Perseus Mining Limited (ASX:PRU) — 2026-12-07
## Bear case
Perseus is a price taker: its 48.0% operating margin is mostly the gold price, not a moat [Likely]. Every multiple sits above its own 5-year maximum (P/E 15.5x vs 10.3x, EV/EBITDA 6.9x vs 4.8x [RA]) and the mechanical base fair value is 4.35 AUD against a 6.74 close [Certain]. Price is extended: 18.8% above the 200-day, RSI 70.3, up 40.4% in six months [Certain]; any slowdown in gold or a Nyanzaga hiccup risks a de-rating toward its own history [Likely]. The macro overlay flags US real yields at 2.95% and rising with a firmer dollar, both against gold (tilt toward bear, moderate) [Likely]. FCF margin halved to 13.3% in a year and FCF conversion fell to 46.1% [Certain]; the CFO resigned just before Nyanzaga commissioning [Certain]. Ghana, Côte d'Ivoire and Tanzania fiscal or royalty risk is unverified [Guessing].

## Bull case
Returns are excellent and still improving: ROIC 31.8%, ROCE and operating margin at 2-year highs [Certain]. Net cash (net debt/EBITDA -1.11x) and Altman Z 8.30 fund Nyanzaga with no leverage [Certain]. The FCF drop coincides with Nyanzaga build capex while operating margin rose, so it looks like investment, not erosion [Likely]. Nyanzaga is on schedule for first gold in January 2027, which should lift ounces and restore conversion [Likely]. Against ASX gold peers it is cheaper on EV/EBITDA (peer median 9.1x) and P/E [Certain]; buybacks cut the share count 1.69% [Certain]. If real yields reverse, gold support plus new production could keep the multiple [Guessing].

## Decision
```json
{
  "ticker": "ASX:PRU",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, net-cash West African gold miner adding Nyanzaga, but priced above every own-history multiple on a gold price it does not control.",
  "rationale": "Quality, balance sheet and growth are strong and the FCF dip looks like Nyanzaga capex, but the stock trades above its 5-year multiple range and well above mechanical fair value, with macro (real yields, dollar) leaning against gold. Good but not compelling at this price; no position.",
  "price_at_decision": 6.74,
  "price_date": "2026-12-04",
  "research_note": "research/ASX-PRU/2026-12-07.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "FCF margin fell from 26.4% to 13.3% and FCF conversion to 46.1% [CF-T] while operating margin rose to a 2-year high of 48.0% [IS-T]: consistent with Nyanzaga build capex, which management says is on schedule for January 2027 first gold (https://stockanalysis.com/quote/asx/PRU/transcripts/739453-q1-2027/). ROIC is below its 2-year high but up over the last year [RA-T].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A softer gold price (rising US real yields and a firmer dollar per the macro overlay) compressing margin and de-rating a multiple that sits above its own 5-year max. West African country risk (Ghana, Côte d'Ivoire, Tanzania royalty/tax) is unverified rather than adverse in the overlay, so it is secondary to the gold/de-rating risk, not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 38%, i.e. costs or gold price erode the margin base", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 38}},
    {"text": "FCF margin (TTM) falls below 10%, showing the cash dip is not just Nyanzaga capex", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net cash lost: net debt/EBITDA rises above 0x without a funded acquisition", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0}},
    {"text": "Nyanzaga first gold slips beyond the quarter ending March 2027 or its capex is re-based higher in company releases"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 8.0, "basis": "Nyanzaga ramps on schedule and real yields reverse, so gold holds and EV/EBITDA moves toward the ASX peer median of 9.1x [P:ASX:NST,EVN,RMS,GMD]; above the mechanical bull because the model only uses own-history multiples."},
    "base": {"probability": 0.4, "target_price_12m": 5.6, "basis": "Earnings hold but the multiple drifts partway back from 6.9x toward its own 5y range (max 4.8x [RA]), offset by Nyanzaga ounces; above the 4.35 base fair value because new production is not in TTM EBITDA."},
    "bear": {"probability": 0.4, "target_price_12m": 3.27, "basis": "Macro overlay tilt toward bear (moderate, research/ASX-PRU/2026-12-07-macro.md): real yields above 3.25% press gold and the multiple returns to its own history, the mechanical bear fair value of 3.27 [valuation file]."}
  },
  "entry_price": 3.7,
  "entry_basis": "valuation file: base 4.35 x 0.85; at that level the same evidence would offer a real discount to the stock's own-history value.",
  "replaces": null,
  "replacement_reason": null
}
```
