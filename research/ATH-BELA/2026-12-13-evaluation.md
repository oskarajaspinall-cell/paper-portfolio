# Evaluation: Jumbo S.A. (ATH:BELA) — 2026-12-13
## Bear case
Returns are rolling over. ROIC fell from 31.4% to 28.0% over 12 months and sits 4.0pp below its 2-year high. Operating margin is 2.1pp below its 2-year high [Certain]. Management blames Romanian VAT and currency, but low-cost online platforms and discount chains are named risks too. If they are taking gross margin (54.1% TTM, down from 55.2%), the decline is structural, not a one-off [Likely]. The multiples are full against the stock's own history: P/E sits at the 90th percentile of its 5y range and EV/EBITDA at the 82nd [Certain]. The second valuation method's base, 27.19, is at the price, so the upside depends on the DCF [Certain]. The price is 10.8% above its 200-day average. If growth slows, a de-rating toward the 5y median multiples would erase that trend gain [Likely]. The Romanian build-out and a Greek election next year add execution and risk-premium noise [Guessing].

## Bull case
This is a net-cash retailer (net debt/EBITDA -1.14x) with a 28.0% ROIC and a 31.3% operating margin. Even after the dip, those returns are well above the scorecard's top quality bar [Certain]. The FCF margin rebounded from 16.3% to 24.8% over 12 months, and FCF/NI is back at 96.2%, so cash generation is improving while reported margins drift [Certain]. The 8.50% FCF yield and P/FCF at the middle of its range price a -6.2% year-1 revenue decline. Guidance for 5% sales growth contradicts that [Likely]. The stock is 27% and 36% below peers on P/E and EV/EBITDA, and the base fair value is 37.85 against 27.28 [Certain]. The price is in a healthy uptrend: above both moving averages, an RSI of 49.3 and +25.4pp relative strength over 6 months [Certain]. The margin drag is attributed to a specific Romanian VAT change, and the balance sheet is intact [Likely].

## Decision
```json
{
  "ticker": "ATH:BELA",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC and operating margin fell over 12 months, which management attributes to Romanian VAT and currency pressure on gross margin, calling it temporary (https://stockanalysis.com/quote/ath/BELA/transcripts/656892-h1-2026/). Net cash is intact (-1.14x [BS,IS]) and FCF margin rose from 16.3% to 24.8% [CF-T,IS-T], which argues against a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Low-cost online platforms and discount chains erode the 54.1% gross margin, making the ROIC slide structural and de-rating a stock whose multiples sit high in their own 5y range. Romanian and Greek country risk is not the key risk: Romania's share is [data unavailable] and its VAT drag is already in reported margins, per the macro overlay.",
    "veto": null
  },
  "thesis": "A net-cash specialty retailer earning 28.0% ROIC with recovering cash conversion trades at an 8.50% FCF yield and below peers, pricing a revenue decline that its guided growth does not show.",
  "rationale": "The scorecard gives conviction 3: top quality and net cash, but ROIC and operating margin are falling, the multiples sit high in their own 5y range and the value upside is moderate. Good but not compelling, so AVOID with no position; cash is an acceptable outcome.",
  "price_at_decision": 27.28,
  "price_date": "2026-12-11",
  "research_note": "research/ATH-BELA/2026-12-13.md",
  "entry_price": 22.10,
  "entry_basis": "The 6-month low of 22.10 [HI]. There the value-blend discount would be wider and P/E and EV/EBITDA would sit in the lower part of their 5y ranges [RA], which the same evidence needs for conviction 4.",
  "triggers": [
    {"text": "TTM ROIC falls below 22%, showing the slide from 31.4% is structural margin erosion, not a Romanian VAT one-off.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 22}},
    {"text": "TTM operating margin falls below 28%, under the five-year range of 31.3% to 33.4%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28}},
    {"text": "TTM FCF margin falls below 15%, under the 16.3% of a year earlier, showing cash conversion is breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "TTM gross margin falls below 52%, showing online and discount competitors are taking pricing power.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 52}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 40.0, "basis": "Margins recover as the Romanian VAT drag laps and guided 5% sales growth is delivered, moving the price toward the DCF base of 43.19 [IS,CF] (Bull case)."},
    "base": {"probability": 0.5, "target_price_12m": 32.0, "basis": "Returns stabilise near 28.0% ROIC [RA] and the price moves partway from the EV/EBITDA base of 27.19 toward the blended base fair value of 37.85; I am below the blend because the multiples already sit high in their own 5y range [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 21.22, "basis": "Gross margin erosion from online and discount rivals proves structural and multiples de-rate toward the EV/EBITDA bear value of 17.31, held near the 52-week low of 21.22 by net cash [HI,BS] (Bear case)."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
