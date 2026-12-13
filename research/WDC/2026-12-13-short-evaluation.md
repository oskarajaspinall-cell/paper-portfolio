# Short evaluation: Western Digital Corporation (WDC) — 2026-12-13

## Bear thesis
Hard-drive economics are at a record: TTM operating margin 40.9% and ROIC 66.3% against FY2023's -6.1% and -2.2% [Certain]; storage is a commodity cycle and capacity investment is now being added [Likely]. Reported earnings flatter: net margin 69.2% sits far above operating margin, and FCF conversion fell to 42.8% [Certain], so the 11.8x P/E overstates cheapness; P/FCF of 26.5x is above its 5y median of 17.9x [Certain]. Memory peers sold off on 2027 flash-price-fall worries (stockanalysis.com headline, 2026-11-20) and WDC's trend has turned: below a falling 50-day, which sits 21.2% under the 200-day [Certain]. Q2 results on Jan 28, 2027 could show pricing peaking [Guessing].

## Bull case against the short
The move has already happened: the stock is 62% below its 799.87 high and 6-month momentum is -42.6% [Certain], leaving high bounce risk with a beta of 2.37. Margins are still rising quarter after quarter, with no direction change on the rolling 12 months [Certain]. Management says customers seek agreements through 2031 with no inventory build (company transcript, 2026-12-08) [Likely], which argues the HDD duopoly may have stepped up for AI-era bulk storage, not only peaked. Net cash and an Altman Z of 18.28 mean no capital need [Certain]. The fade is plausible but largely priced, so a put pays only if the cycle cracks fast.

## Decision
```json
{
  "ticker": "WDC",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 1,
    "peak_cycle": 1,
    "deterioration": 1,
    "capital_need": 0,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": 0,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Record HDD margins and non-cash-backed earnings look cyclical, but the stock is already 62% off its high, so most of the fade is priced and bounce risk is high.",
  "catalyst": {"text": "FQ2 2027 results", "date": "2027-01-28"},
  "falsifiers": [
    {"text": "TTM operating margin rises above 45%", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 45}},
    {"text": "TTM gross margin rises above 56%", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 56}},
    {"text": "Short interest rises above 10% of float (crowded)", "check": {"source": "statistics", "field": "shortInterestPctFloat", "op": ">", "value": 10}},
    {"text": "Company announces multi-year take-or-pay supply agreements through 2031 with hyperscalers"}
  ],
  "bull_case": "Already down 62% from its high with margins still rising and customers seeking contracts through 2031, the short has little left to give and large bounce risk."
}
```
