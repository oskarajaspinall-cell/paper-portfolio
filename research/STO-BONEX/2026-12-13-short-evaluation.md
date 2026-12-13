# Short evaluation: Bonesupport Holding AB (publ) (STO:BONEX) — 2026-12-13

## Bear thesis
The stock trades at 86.2x P/E and 69.3x P/FCF with a 1.44% FCF yield, after rising 88.3% in 12 months and sitting 44.9% above its 200-day average [Certain]. Any slowdown in US CERAMENT G adoption or a less favourable CMS reimbursement outcome would hit a multiple that prices years of 30%+ growth [Guessing]. Operating margin is 25.5% TTM, slightly below its 26.3% two-year high, so margin expansion may be slowing as commercial and clinical spending rises [Likely]. The Feb 16, 2027 results could show that [Guessing]. Base fair value of 228.78 SEK on the P/E method is 34.9% below the close [Certain], although that model is unreliable for a company with a short profit history.

## Bull case against the short
This is not a cyclical peak. ROIC went from -122.2% to 56.3% because a high-gross-margin (91.9%) medtech product reached scale, not because of a commodity or pricing cycle [Certain]. Every rolling-12-month metric is still rising, FCF conversion is 121.8% and the balance sheet is net cash [Certain]. Management reaffirmed 33%–36% growth at Q3 [Likely]. On own history the stock is cheap: EV/EBITDA and P/FCF sit at the 4th percentile of their 5-year ranges [Certain]. The trend is still up, with the price 13.8% above a rising 50-day average and near its 362.20 high [Certain]. A profitable, growing bone-graft franchise worth $2.2bn is also a plausible orthopaedics takeover target [Guessing].

## Decision
```json
{
  "ticker": "STO:BONEX",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 0,
    "deterioration": 0,
    "capital_need": 0,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "The high multiple could compress if US growth slows, but the earnings jump comes from a medtech product reaching scale rather than a cyclical peak, and the price trend is still up.",
  "catalyst": {"text": "Q4 2026 results", "date": "2027-02-16"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 30%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 30}},
    {"text": "TTM gross margin rises above 94%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 94}},
    {"text": "TTM FCF margin rises above 28%", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 28}}
  ],
  "bull_case": "A net-cash medtech compounder with rising returns, 121.8% FCF conversion, guidance reaffirmed and an intact uptrend."
}
```
