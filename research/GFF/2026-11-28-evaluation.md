# Evaluation: Griffon Corporation (GFF) — 2026-11-28
## Bear case
The price already discounts a recovery management has not guided to. EV/EBITDA of 13.0x sits above its own 5-year maximum of 12.0x and EV/Sales 3.2x is above its range and well above peers [Certain]. The reverse DCF implies 13.1% first-year revenue growth against FY27 guidance for flat revenue and adjusted EBITDA [Likely]. The cheap 15.3x P/E is flattered by a net margin jump to 17.4% from 2.8% [Likely]. The Direction change lines are real: operating margin fell to 22.3% from 23.8% and FCF margin to 14.5% from 17.5% over twelve months, on weaker volume absorption and higher material costs [Likely]; tariffs and sole-source China supply could make part of that lasting [Guessing]. The stock is +43.7% over twelve months and +18.5% above its 200-day average: if growth stays flat, an extended multiple de-rates [Likely]. Even the mechanical bull fair value of 68.94 is below the 108.01 close [Certain].

## Bull case
Griffon is now a focused building-products business with category leadership in garage doors and big-box shelf position [Likely]. TTM ROIC is 21.5% against 6.4% a year earlier, ROCE 27.2% and gross margin 46.4% [Certain]. Net debt/EBITDA fell to 2.24x from 3.75x in FY2022 while shares outstanding fell 2.82% [Certain], with an added buyback authorization and a raised dividend (https://www.businesswire.com/news/home/20261116709044/en/Griffon-Announces-Additional-400-Million-Share-Buyback-Authorization/) [Certain]. The FCF yield is 5.50% and the trend is strong: relative strength versus SPY is +36.5pp over twelve months [Certain]. The margin dip looks cyclical (volume absorption in weak housing markets), so a housing-repair recovery would lift both volume and margins from a lean cost base [Guessing].

## Decision
```json
{
  "ticker": "GFF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 10-K attributes the gross-margin pressure to weaker volume absorption and higher material costs in weak markets, while the balance sheet improved (net debt/EBITDA 2.24x from 3.75x) and FY27 guidance is flat, not lower (https://www.sec.gov/Archives/edgar/data/50725/000162828026074580/gff-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "De-rating: EV/EBITDA above its own 5-year max and a price implying 13.1% growth against flat FY27 guidance; flat EBITDA would compress the multiple.",
    "veto": null
  },
  "thesis": "A high-return, deleveraging garage-door and fan franchise whose price already sits above its own historical EV/EBITDA range and implies growth that flat FY27 guidance does not support.",
  "rationale": "Quality, deleveraging and buybacks are real, but the price is roughly twice the mechanical base fair value, EV multiples sit above their own 5-year range and guidance is flat, so the scorecard gives no valuation or trend-strength points. Paying for an unguided recovery is not compelling: AVOID.",
  "price_at_decision": 108.01,
  "price_date": "2026-11-27",
  "research_note": "research/GFF/2026-11-28.md",
  "triggers": [
    {"text": "TTM gross margin falls below 44%, showing pricing no longer offsets cost inflation and tariffs.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 44}},
    {"text": "TTM ROIC falls below 15%, giving up the step-up from 6.4% a year earlier to 21.5%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 11%, extending the slide from 17.5% to 14.5% into a structural cash decline.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 11}},
    {"text": "Net debt/EBITDA rises above 3.0x from 2.24x, meaning buybacks are being funded with leverage.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 118, "basis": "EV/EBITDA holds near today's 13.0x, in line with the 13.2x peer median [RA], while buybacks (shares -2.82% YoY [ST]) and a 5.50% FCF yield [ST] add per-share value; above the mechanical bull of 68.94 because the market is paying peer multiples for the reshaped business."},
    "base": {"probability": 0.45, "target_price_12m": 95, "basis": "Flat FY27 revenue and adjusted EBITDA guidance (https://www.tipranks.com/news/the-fly/griffon-sees-fy27-revenue-consistent-with-the-prior-year-consensus-1-9b-thefly-news) pulls EV/EBITDA back toward its 5-year max of 12.0x [RA]; above the mechanical base of 52.66 because the DCF leg is penalised by the FCF-margin dip."},
    "bear": {"probability": 0.30, "target_price_12m": 73.09, "basis": "EV/EBITDA de-rates to the own-history EV/EBITDA method's base value of 73.09 [fact sheet fair value] as operating margin keeps sliding from 22.3% on volume absorption and material costs (10-K, https://www.sec.gov/Archives/edgar/data/50725/000162828026074580/gff-20260930.htm)."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
