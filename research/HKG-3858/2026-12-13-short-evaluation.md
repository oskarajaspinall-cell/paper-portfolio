# Short evaluation: Jiaxin International Resources Investment (HKG:3858) — 2026-12-13
## Bear thesis
A single-asset tungsten miner that lost money in FY2021-FY2024 now earns TTM ROIC of 97.4% and an operating margin of 64.8% [Certain]. That is a commodity price at work, not a better business [Likely]. If tungsten falls, earnings go back toward the old losses [Likely]. Shares outstanding rose 32.23% YoY, so holders are being diluted [Certain]. The FY2025 results are due Mar 25, 2027 and could show margins coming off the peak [Guessing]. The trouble for a short is that the price has already fallen most of the way. It closed at 29.72 HKD against a 52-week high of 176.20, with -46.1% over three months and -65.8% over six [Certain]. At 7.0x P/E the market already prices a fade [Likely].
## Bull case against the short
The fall has already happened: the stock is down more than 80% from its high and 56.4% below its 200-day average [Certain], so a further 3-6 month drop relative to its sector is unlikely and the bounce risk is high [Likely]. The company is cheap on cash flow: 8.0x P/FCF, a 12.44% FCF yield and net cash (net debt/EBITDA -0.43x) [Certain]. That leaves room for a bid or a re-rating [Likely]. Insiders own 31.35% [Certain]. Earnings are still rising on every rolling measure [Certain]. Puts on an HKD stock with no US listing may also be impractical [Guessing].
## Decision
```json
{
  "ticker": "HKG:3858",
  "decision": "NO",
  "conviction": 1,
  "parts": {
    "overvaluation": 0,
    "peak_cycle": 2,
    "deterioration": 0,
    "capital_need": 1,
    "catalyst": 1,
    "momentum": -2,
    "takeover_appeal": -2,
    "crowding": 0,
    "insider_support": 0
  },
  "thesis": "Peak tungsten earnings will fade, but the stock already fell over 80% from its high and trades at 7x earnings with a 12% FCF yield, so little is left to give.",
  "catalyst": {"text": "FY2025 results (estimated)", "date": "2027-03-25"},
  "falsifiers": [
    {"text": "TTM operating margin stays above 60% (no fade)", "check": {"source": "statistics", "field": "operatingMargin", "op": ">", "value": 60}},
    {"text": "TTM FCF margin rises above 50%", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 50}},
    {"text": "TTM ROIC rises above 100%", "check": {"source": "statistics", "field": "roic", "op": ">", "value": 100}}
  ],
  "bull_case": "After an 80%+ fall the stock is cheap on real free cash flow with net cash, so bounce and bid risk outweigh the remaining fade."
}
```
