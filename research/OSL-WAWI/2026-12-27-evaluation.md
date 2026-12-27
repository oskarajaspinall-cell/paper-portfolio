# Evaluation: Wallenius Wilhelmsen ASA (OSL:WAWI) — 2026-12-27
## Bear case
This is a cyclical shipper that looks past its peak. TTM ROIC fell from 24.9% to 15.0%, operating margin from 23.4% to 16.1% and FCF margin from 30.0% to 18.6% in one year. Net debt/EBITDA went back up from 1.16x to 2.23x [Certain]. Fuel is the reason management gives. Newbuild car-carrier supply and Chinese-owned carriers could push rates down further [Guessing]. Yet the stock has re-rated, not de-rated. It is up 75.1% in 12 months and trades 15.7% above its 200-day average [Certain]. EV/EBITDA is 7.8x against a 5y median of 4.1x, and P/B is 2.2x, above its 5y max of 1.3x [Certain]. If the cycle normalises, an extended price risks a falling multiple on falling earnings at the same time [Likely]. There is no mechanical fair value to anchor the price [Certain]. Revenue exposure to China is [data unavailable], so the tariff risk cannot be sized.
## Bull case
Even after the margin fall, cash generation is strong. The FCF yield is 12.31% and P/FCF is 8.1x, against a peer median of 32.7x [Certain]. EV/EBITDA is in line with peers [Certain]. The balance sheet is far stronger than in FY2021: leverage is 2.23x against 5.05x then, Piotroski F is 7, and the share count is flat [Certain]. Management kept its full-year EBITDA guidance at Q3 and reported a sequential rise in Q3 EBITDA [Likely]. It cites Chinese vehicle exports and contract cover as support for utilisation [Likely] (https://stockanalysis.com/quote/osl/WAWI/transcripts/485280-q3-2026/). The trend is healthy, not parabolic: the price is 2.4% above its 50-day average with an RSI of 56.7 [Certain]. If the rate cycle holds near current levels, the high FCF yield can fund large dividends [Likely].
## Decision
```json
{
  "ticker": "OSL:WAWI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A strongly cash-generative car-carrier whose returns are rolling over from a cyclical freight peak while its multiples sit at or above the top of their own 5-year range.",
  "rationale": "Cash yield and balance sheet are real, but every return and margin metric fell sharply over the last year. Earnings look cyclical and past peak. The price has re-rated above its own history and there is no fair value to anchor it. That is not a high-conviction buy, so we avoid it.",
  "price_at_decision": 171.70,
  "price_date": "2026-12-23",
  "research_note": "research/OSL-WAWI/2026-12-27.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Cyclical, not structural. Management attributes the margin fall to higher fuel and capacity costs, kept FY guidance and reported a sequential Q3 EBITDA rise (https://stockanalysis.com/quote/osl/WAWI/transcripts/485280-q3-2026/). The balance sheet is intact at 2.23x net debt/EBITDA [RA]. There is no evidence of lost share or a broken model, but this is a normalisation from a FY2023-25 peak rather than a trough.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Freight rates normalise as newbuild car-carrier capacity arrives, taking margins back towards FY2021-22 levels. That would de-rate a multiple already above its own 5y history (EV/EBITDA 7.8x vs a 4.1x median, P/B above its 5y max) [RA]. Country risk is not adverse in the overlay (macro_weight context, China policy unverified, CNY flat), so it is not the key risk. A Chinese export or tariff shock would act through this same rate and utilisation channel.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 12%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 12}},
    {"text": "TTM ROIC falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA rises above 3.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}},
    {"text": "TTM FCF margin falls below 12%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 200, "basis": "Rates hold with Chinese export demand and guidance is met (Q3 transcript), so the uptrend runs past the 186.00 52-week high [HI] on a 7.8x EV/EBITDA that is still in line with peers [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 160, "basis": "Margins stabilise near TTM levels (operating margin 16.1% [IS-T]) while the multiple drifts down from the 81st percentile of its 5y range [RA], leaving the price near its recent swing lows [HI]."},
    "bear": {"probability": 0.30, "target_price_12m": 110, "basis": "The rate cycle normalises towards FY2021-22 margins [IS] and EV/EBITDA moves towards its 4.1x 5y median [RA], taking the price back towards the 97.50 52-week low [HI]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the only obstacle. Returns and margins are falling at a cyclical turn, the scorecard is far short of 4 and there is no fair value to anchor a level, so a lower price alone would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
