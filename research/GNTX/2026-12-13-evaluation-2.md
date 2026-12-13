# Evaluation: Gentex Corporation (GNTX) — 2026-12-13
## Bear case
The cheapness may be a value trap. Mirror unit shipments fell 15% in Q3 and the Volkswagen program loss cut sales by about $16.6m [company-reported] (https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm), so the core franchise is losing share, not just riding a production dip [Likely]. ROIC (17.6%) and operating margin (18.8%) sit 2.6pp and 2.5pp below their 2-year highs, and FCF margin fell from 19.4% to 17.2% in the last 12 months [Certain]; precious-metal and DRAM cost inflation squeeze gross margin [Likely]. The price is 10.7% below its 200-day average with a -16.9% 12-month change, and short interest is rising (9.67% of float) [Certain]. On EV/EBITDA and EV/Sales Gentex is dearer than its auto-parts peers [Certain]. Growth now leans on newer lines (audio, aerospace, in-cabin sensing) whose margins are unproven at scale, and a rising loan-loss allowance plus an impairment hint at capital-allocation slippage [Guessing].
## Bull case
The price implies revenue falling 7.3% in year 1 (reverse DCF) for a net-cash business (net debt/EBITDA -0.23x, Altman Z 9.13) still earning a 17.6% ROIC [Certain]. Every multiple is below its 5-year minimum: P/E 10.8x vs a 13.4x low, P/FCF 9.2x, FCF yield 10.91% [Certain]. The mechanical base fair value is 35.17 against a 20.06 close, and even the bear 18.95 is close to the price [Certain]. FCF conversion of 113.3% funds buybacks: shares are down 5.04% YoY, with $270.2m repurchased in nine months [company-reported] (https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm), accretive at these multiples [Likely]. The margin dip traces largely to input costs, delayed launches and weak operating leverage rather than a broken model, and management kept its FY2027 revenue guidance [Likely] (https://stockanalysis.com/stocks/gntx/transcripts/715210-q3-2026/).
## Decision
```json
{
  "ticker": "GNTX",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and operating margin fell over 3 years mainly on precious-metal and DRAM cost inflation, delayed launches and weak operating leverage on lower production (Q3 2026 10-Q, https://www.sec.gov/Archives/edgar/data/355811/000035581126000065/gntx-20260930.htm); the balance sheet is net cash, FCF margin is up over 3 years and FY2027 revenue guidance was kept (https://stockanalysis.com/stocks/gntx/transcripts/715210-q3-2026/). The Volkswagen program loss is a genuine but small share loss.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Structural share loss in auto-dimming mirrors (mirror shipments down 15% in Q3, a lost Volkswagen program, China pressure) turning the margin dip permanent; plausible but not yet shown in ROIC, which is flat over the last 12 months. The macro overlay weight is context with no adverse country risk.",
    "veto": null
  },
  "thesis": "A net-cash, high-ROIC auto-electronics franchise priced below its 5-year minimum multiples, where the market discounts a revenue decline the evidence does not yet show.",
  "rationale": "The scorecard gives 4: high ROIC, net cash and a deep discount to own-history multiples outweigh a margin dip driven mostly by costs and production. Python sizes it. Cash sits near the floor, so the buy replaces ZTS, a conviction-3 holding below the buy bar.",
  "price_at_decision": 20.06,
  "price_date": "2026-12-11",
  "research_note": "research/GNTX/2026-12-13.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 17%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "FCF margin (TTM) falls below 14%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 14}},
    {"text": "Gross margin (TTM) falls below 31%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 31}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 35.17, "basis": "Margins stabilise and the price reaches the mechanical base fair value of 35.17 (valuation file, DCF and EV/EBITDA blend [IS,CF,RA])."},
    "base": {"probability": 0.5, "target_price_12m": 25.0, "basis": "Earnings hold near TTM and P/E recovers only to its 5y minimum of 13.4x [RA], below the base fair value because mirror share-loss fears keep the multiple depressed."},
    "bear": {"probability": 0.25, "target_price_12m": 16.36, "basis": "Mirror share loss continues and the price falls to the DCF bear value of 16.36 [IS,CF,RA]."}
  },
  "replaces": "ZTS",
  "replacement_reason": "ZTS is held at conviction 3, below the buy bar, while GNTX scores conviction 4; with cash at the floor, the sale funds the new idea."
}
```
