# Short evaluation: Aya Gold & Silver Inc. (TSX:AYA) — 2026-12-13

## Bear thesis
TTM operating margin of 57.7% and ROIC of 35.1% compare with a 5-year record that never cleared 28.0% and 10.5% [Certain]. A single-asset silver producer earns this from the silver price, which it cannot control; any pullback in silver goes straight to margins [Likely]. The 3-month move of -16.4% and the price below its 50-day average suggest the metal-driven rally has stalled [Likely]. Boumadine development will need capex, and the share count already rose 10.68% in a year [Likely]. The amended Q3 MD&A, which corrected cash costs, is a small warning on reporting quality [Guessing]. Q4 results (est. Mar 29, 2027) could show the fade if silver softens [Guessing].

## Bull case against the short
Much of the step-up is volume, not price: the Zgounder expansion lifted production to a record and FY26 guidance was raised [Likely]. That is a lasting change in the business, not only a cyclical peak [Likely]. The stock trades at 25.4x P/E and 12.5x EV/EBITDA, below the bottom of its own 5-year range, so the peak is partly priced [Certain]. It holds net cash (net debt/EBITDA -0.44x), Altman Z 9.68 and Piotroski 8, so there is no balance-sheet stress [Certain]. The price is still above a rising 200-day average with the 50-day 12.2% above the 200-day [Certain]. A $3.2bn net-cash silver miner is a plausible takeover target [Guessing].

## Decision
```json
{
  "ticker": "TSX:AYA",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 0,
    "peak_cycle": 1,
    "deterioration": 0,
    "capital_need": 1,
    "catalyst": 1,
    "momentum": -1,
    "takeover_appeal": -1,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Record margins rest partly on the silver price, but a production step-up, multiples below the 5-year range, net cash and an intact long-term uptrend leave too little edge for a put.",
  "catalyst": {"text": "Q4 2026 results", "date": "2027-03-29"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 65%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 65}},
    {"text": "TTM ROIC rises above 45%", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 45}},
    {"text": "Short interest rises above 10% of float", "check": {"source": "statistics", "field": "shortInterestFloat", "op": ">", "value": 10}},
    {"text": "Q4 results show production and cash costs ahead of guidance with margins holding"}
  ],
  "bull_case": "The Zgounder expansion is a lasting volume step-up, and the stock already trades below its own 5-year multiples with net cash."
}
```
