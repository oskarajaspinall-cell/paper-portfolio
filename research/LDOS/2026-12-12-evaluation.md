# Evaluation: Leidos Holdings, Inc. (LDOS) — 2026-12-12
## Bear case
Leidos depends on one customer: US government was ~83% of revenue [company-reported] (https://www.sec.gov/Archives/edgar/data/1336920/000133692026000293/ldos-20261002.htm) [Certain], and funding ran under a continuing resolution with shutdown risk to billing [Likely]. Management itself talks of a "VBA reset" in health (https://stockanalysis.com/stocks/ldos/transcripts/809574-goldman-sachs-industrials-and-materials-conference-2026/) [Likely]. ROCE fell from 19.3% to 17.1% in a year and sits 2.6pp below its 2-year high [Certain]; operating margin has plateaued at 11.8% after completed higher-margin contracts [company-reported] [Likely]. Leverage rose to 2.46x from 1.77x after debt-funded Entrust [Certain]. The 12-month change is -24.8% [Certain]: the market may be right that margins have peaked, and multiples below their 5y minimum can stay there if recompetes are lost [Guessing]. The DCF and EV/EBITDA values disagree widely, so the 262.79 base is fragile [Likely].
## Bull case
A high-return incumbent priced for decline: TTM ROIC 16.6% vs 9.9% in FY2021, FCF margin 11.0% vs 8.0% a year earlier [Certain]. P/E 12.7x, EV/EBITDA 9.6x and P/FCF 8.8x are all below their own 5y minimums and 31-42% below peers on earnings [Certain]; FCF yield 11.34% [Certain]. The reverse DCF implies -9.9% revenue growth in year 1 [Certain], while bookings run at a 1.1 book-to-bill (transcript, above) [Likely] and award flow continues (Navy UUVs, Eglin, Marines) [Likely]. The ROCE dip is the Entrust acquisition's capital in the denominator, not margin erosion: operating margin is flat [Likely]. Buybacks cut shares 3.42% [Certain]. Price is back above its 200-day average with positive 6-month relative strength of +20.4pp [Certain].
## Decision
```json
{
  "ticker": "LDOS",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A government-IT incumbent with ROIC well above its FY2021-23 levels and an 11.0% FCF margin trades below its own 5-year minimum on every earnings multiple and below peers, while the price implies a revenue decline that bookings do not show.",
  "rationale": "Quality and cash conversion intact; the one-year ROCE dip is acquisition capital, not erosion. Valuation remains deeply below own-history and peer multiples. The position already sits at its conviction-4 target size, so HOLD rather than ADD.",
  "price_at_decision": 141.58,
  "price_date": "2026-12-11",
  "research_note": "research/LDOS/2026-12-12.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds none of ROIC, operating margin or FCF margin falling; for context ROCE fell 19.3% -> 17.1% while operating margin is flat at 11.8% and FCF margin rose to 11.0% [RA-T, IS-T, CF-T], consistent with the debt-funded Entrust acquisition enlarging capital (leverage 1.77x -> 2.46x) [company-reported] (https://www.sec.gov/Archives/edgar/data/1336920/000133692026000293/ldos-20261002.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "US federal budget and recompete risk: a funding lapse or the health (VBA) reset deepening into lost contracts would cut revenue from a ~83% government base [company-reported]. Moderately likely to dent a year, less likely to break the incumbency model. No adverse country risk: the macro overlay rates macro as context only.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 10.5%, reversing most of the five-year expansion from 8.5% to 11.8%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 10.5}},
    {"text": "TTM ROIC falls below 13%, showing the decline from 16.6% is no longer an acquisition denominator effect.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 13}},
    {"text": "TTM FCF margin falls below 8%, losing the cash-conversion leg of the thesis.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Net debt/EBITDA rises above 3.0x, e.g. a further debt-funded acquisition.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 262.79, "basis": "Budget clarity and the 1.1 book-to-bill lift growth so the market accepts the mechanical base fair value 262.79 (DCF 67% / EV/EBITDA 33%) [IS,BS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 178.85, "basis": "EV/EBITDA moves back toward its 5y floor of 11.2x on flat margins, the EV/EBITDA method value 178.85 [RA]; below the blended base because the DCF looks optimistic against a plateaued margin."},
    "bear": {"probability": 0.25, "target_price_12m": 115.0, "basis": "A funding lapse plus the VBA reset cut EBITDA while multiples stay below their 5y minimums, back near the October swing low 112.07 [HI]; below the mechanical bear 141.92 because that assumes no earnings decline."}
  },
  "entry_price": null,
  "entry_basis": "Held at conviction 4; no entry price needed."
}
```
