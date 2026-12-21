# Evaluation: Leidos Holdings, Inc. (LDOS) — 2026-12-21
## Bear case
Leidos depends on one customer: the U.S. government was about 83% of the latest quarter's revenue [company-reported] (https://www.sec.gov/Archives/edgar/data/1336920/000133692026000293/ldos-20261002.htm) [Certain], and funding ran only to December 11, 2026 under a continuing resolution, so a lapse could delay awards [company-reported] [Likely]. Management refers to a "VBA reset" in health [Likely]. The Direction change: ROCE fell from 19.3% to 17.1% in a year, 2.6pp below its 2-year high [Certain]; operating margin is flat at 11.8%, so gains have plateaued [Certain]. Leverage rose to 2.46x from 1.77x on debt-funded Entrust [Certain], and SES's divestiture lowers fourth-quarter revenue [Certain]. The 12-month change is -23.3% [Certain]: multiples below their 5y minimums can stay there if recompetes are lost [Guessing]. DCF and EV/EBITDA values disagree widely, so the 261.00 base is fragile [Likely].
## Bull case
A high-return incumbent priced for decline: TTM ROIC 16.6% against 9.9% in FY2021, FCF margin 11.0% against 8.0% a year earlier [Certain]. P/E 12.4x, EV/EBITDA 9.5x and P/FCF 8.7x all sit below their own 5y minimums, P/E 25% under the peer median, with an 11.55% FCF yield [Certain]. The reverse DCF implies revenue shrinking 10.1% in year 1 [Certain], while bookings show a 1.1 book-to-bill (Goldman Sachs conference transcript, fact-sheet news) [Likely] and awards keep coming (Eglin, Sea Dart, Army surveillance) [Likely]. The ROCE dip reflects Entrust's added capital, not margin erosion: operating margin is flat [Likely]. Shares fell 3.42% on buybacks [Certain]. Price is above its 200-day average with 6-month relative strength of +32.4pp versus SPY [Certain].
## Decision
```json
{
  "ticker": "LDOS",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A government-IT incumbent with ROIC well above its FY2021-23 levels and an 11.0% FCF margin trades below its own 5-year minimum on every earnings multiple and below peers, while the price implies a revenue decline that bookings do not show.",
  "rationale": "Quality and cash conversion are intact; the one-year ROCE dip is acquisition capital, not erosion. Valuation stays below own-history and peer multiples. Nothing material has changed since the 2026-12-12 HOLD; the position sits at its conviction-4 size, so HOLD rather than ADD.",
  "price_at_decision": 139.03,
  "price_date": "2026-12-18",
  "research_note": "research/LDOS/2026-12-21.md",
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
    "bull": {"probability": 0.25, "target_price_12m": 261.0, "basis": "Budget clarity and the 1.1 book-to-bill lift growth so the market accepts the mechanical base fair value 261.00 (DCF 67% / EV/EBITDA 33%) [IS,BS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 178.85, "basis": "EV/EBITDA moves back toward its 5y floor of 11.2x on flat margins, the EV/EBITDA method value 178.85 [RA]; below the blended base because the DCF looks optimistic against a plateaued margin."},
    "bear": {"probability": 0.25, "target_price_12m": 115.0, "basis": "A funding lapse plus the VBA reset cut EBITDA while multiples stay below their 5y minimums, back near the October swing low 112.07 [HI]; below the mechanical bear 141.04 because that assumes no earnings decline."}
  },
  "entry_price": null,
  "entry_basis": "Held at conviction 4; no entry price needed."
}
```
