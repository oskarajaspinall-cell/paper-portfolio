# Evaluation: Shanghai Zhonggu Logistics (SHA:603565) — 2026-12-27
## Bear case
Earnings sit near a cyclical high: operating margin is 26.2% TTM against 12.5% in FY2024, and ROIC fell from 62.5% (FY2021) to 13.0% (FY2024) before rebounding [Certain]. The FY2023-24 trough shows margins follow container freight rates; there is no moat in a price-taking, capacity-driven trade [Likely]. On peak-like earnings P/E 10.8x is at 86% of its 5y range and EV/Sales is above its 5y max, so the stock is fair, not cheap [Certain]. The mechanical bear value of 2.85 CNY shows how far value falls if margins revert [Certain]. Valuation support comes mostly from trend strength (+13.5% vs the 200-day); an extended price risks a de-rating the moment freight rates soften [Likely]. FCF margin is 2.7pp below its 2-year high, reflecting lumpy fleet capex (FY2023 FCF margin -4.5%) [Likely]. China-only earnings carry policy risk the overlay could not verify [Guessing].

## Bull case
The business is working: ROIC rose from 18.2% to 26.1% and operating margin by 7.2pp over the last 12 months, so the 5-year ROIC/ROCE decline reflects the FY2021 freight peak, not a broken model [Certain]. Net cash (net debt/EBITDA -0.95x), Piotroski F 7 and a falling share count give room through a downturn [Certain]. FCF yield 8.62% and P/FCF 11.6x versus peers at 16.5x, EV/EBITDA 6.6x at 30% of its 5y range and below the 7.7x peer median [Certain]. The reverse DCF implies -3.0% year-1 revenue growth, a low bar if margins hold [Likely]. Price is above both moving averages with +22.7% over 12 months and a 0.45 beta [Certain]. The slight FCF-margin dip is capex timing, not lost cash generation (FCF conversion 93.1% TTM) [Likely].

## Decision
```json
{
  "ticker": "SHA:603565",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash container logistics operator earning near-peak, freight-driven margins at a fair multiple, without a moat to hold those returns through the cycle.",
  "rationale": "Strong balance sheet, high current returns and a healthy trend, but margins follow freight rates with no moat; on peak-like earnings the stock is fairly priced, and the bear case shows large downside if margins revert. Good but not compelling: AVOID.",
  "price_at_decision": 12.96,
  "price_date": "2026-12-25",
  "research_note": "research/SHA-603565/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC and ROCE fell over 5 fiscal years from the FY2021 freight peak but rose over the last 12 months (ROIC 18.2% to 26.1%) [RA-T]; the FCF-margin dip (21.1% vs 22.1% a year earlier, 2.7pp below its 2-year high) reflects lumpy fleet capex, with FCF conversion 93.1% TTM [CF-T,IS-T]; the balance sheet stays net cash [BS].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Container freight rates normalise and operating margin reverts toward the FY2024 12.5% level, collapsing earnings and de-rating a price supported by trend strength (mechanical bear value 2.85 CNY). The macro overlay finds the CNY stable and no confirmed China policy event, so country risk is not the key risk; the freight cycle is.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 18%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 18}},
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "FCF margin (TTM) falls below 10%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA (debt less cash and short-term investments, fact sheet row) turns positive, i.e. the company moves to net debt"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 14.94, "basis": "Freight margins hold near the TTM 26.2% operating margin [IS-T] and EV/EBITDA moves toward its 5y range upper half, matching the EV/EBITDA bull value 14.94 [fact sheet fair value]."},
    "base": {"probability": 0.45, "target_price_12m": 13.48, "basis": "Margins ease modestly from TTM levels with net cash intact; DCF base value 13.48 [fact sheet fair value], consistent with EV/EBITDA near the 7.7x peer median [RA,P]."},
    "bear": {"probability": 0.30, "target_price_12m": 10.21, "basis": "Freight rates soften and margins head back toward the FY2024 trough (12.5% operating margin [IS]), giving the EV/EBITDA bear value 10.21 [fact sheet fair value]; the blended bear 2.85 is not used because the DCF bear goes negative on trough margins."}
  },
  "entry_price": 11.76,
  "entry_basis": "valuation file: base 13.83 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
