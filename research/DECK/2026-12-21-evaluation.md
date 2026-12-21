# Evaluation: Deckers Outdoor Corporation (DECK) — 2026-12-21
## Bear case
Deckers cut its full-year sales outlook on 2026-10-22, citing rivals' aggressive discounting, and the 10-Q adds softer domestic DTC traffic, consumers waiting for promotions and "mixed results" on product updates [Certain]. If that is HOKA losing share to On and others rather than a cyclical lull, today's 23.6% operating margin is a peak and the sub-range multiples are a value trap [Guessing]. IEEPA tariff refunds flattered the quarter and mitigation will not fully offset tariffs, so underlying earnings are lower than reported [Likely]. The **Direction change**: TTM ROIC fell from 72.7% to 66.5% and sits far below its 131.4% two-year high [Certain]; net cash has shrunk (net debt/EBITDA -0.48x vs -1.14x at FY2026) as buybacks absorb cash [Certain]. The price is 19.7% below its 200-day with -30.6% six-month momentum, so there is no trend support and the January 28 results are the next test [Certain].

## Bull case
This is a net-cash brand owner earning ROCE of 45.7% (a two-year high), a 58.9% gross margin and FCF conversion of 99.3% [Certain]. Operating and FCF margins are flat over twelve months, not falling, and Q2 revenue still grew to a record with margin expectations raised despite the sales cut [Certain]. The ROIC drop reflects an invested-capital swing (the 131.4% peak was a single quarter-end) while ROCE rose, so profitability is intact [Likely]. Yet every multiple sits below its own five-year minimum: P/E 10.0x, EV/EBITDA 6.8x, FCF yield 10.42%, and a steep discount to peers [Certain]. The reverse DCF implies -4.5% revenue growth against a guide that still grows [Certain]. Shares fell 6.97% in a year, so buybacks at single-digit earnings multiples compound per-share value if earnings merely hold [Likely].

## Decision
```json
{
 "ticker": "DECK",
 "decision": "ADD",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "ROIC fell 72.7% -> 66.5% TTM [RA-T] while ROCE rose to its 2-year high of 45.7% and operating margin is flat at 23.6% [IS-T], so the drop is an invested-capital swing (the 131.4% peak was one quarter-end) plus buybacks shrinking net cash, not lost profitability; FCF margin is down 1.1pp over 3 years but flat over 1 year at 18.9% [CF-T], with conversion near 100%; the guidance cut moderated growth while margin expectations rose (https://www.reuters.com/business/deckers-results-show-aggressive-discounts-rivals-are-hitting-premium-brands-2026-10-22/).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "HOKA losing share to discounting rivals so the guidance cut proves structural and margins fall from the 23.6% peak, with tariff costs not fully offset (10-Q, https://www.sec.gov/Archives/edgar/data/910521/000162828026068116/deck-20260930.htm). Country risk is not the key risk: the macro overlay finds no single foreign country disclosed at 10%+ and a USD home market.",
  "veto": null
 },
 "thesis": "A net-cash, very high-return footwear brand owner with flat margins and ROCE at its 2-year high trades below its own 5-year minimum multiples at a 10.42% FCF yield, pricing a revenue decline its slowed-but-positive outlook does not show.",
 "rationale": "Scorecard holds at conviction 4 with an ADD allowed: quality and balance sheet intact, the falling ROIC is explained by invested capital while ROCE and margins hold, and the price sits below every own-history multiple. Same evidence as the 2026-12-08 ADD; Python sizes any top-up to the vol-scaled target from available cash.",
 "price_at_decision": 75.7,
 "price_date": "2026-12-18",
 "research_note": "research/DECK/2026-12-21.md",
 "triggers": [
  {
   "text": "TTM gross margin falls below 55%, under the FY2024 level of 55.6%, showing rival discounting or markdowns are eroding full-price discipline.",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 55
   }
  },
  {
   "text": "TTM operating margin falls below 20%, showing tariffs and promotions are eroding profitability.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 20
   }
  },
  {
   "text": "TTM FCF margin falls below 14%, showing cash generation is breaking down.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 14
   }
  },
  {
   "text": "Management reports a revenue decline for HOKA in a quarterly release, confirming share loss rather than a cyclical slowdown."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.3,
   "target_price_12m": 126.0,
   "basis": "Growth resumes and the market accepts flat margins: value reaches the DCF base of 126.00 [IS,CF,RA], below the blended bull of 182.06 as brand-heat risk caps the re-rating."
  },
  "base": {
   "probability": 0.45,
   "target_price_12m": 98.0,
   "basis": "Margins hold near 23.6% [IS-T] and P/E recovers toward the low of its 5y range at 13.9x [RA] while buybacks continue (-6.97% shares [ST]); below the 112.28 blended base because the guidance cut tempers the rerating."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 60.0,
   "basis": "HOKA share loss and tariffs cut margins toward the 20% trigger and the P/E stays near 10.0x on lower earnings [RA]; above the 37.97 blended bear because net cash and a 10.42% FCF yield [ST] support the price."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/DECK/2026-12-21-evaluation-2.md",
  "conviction": 4
 }
}
```
