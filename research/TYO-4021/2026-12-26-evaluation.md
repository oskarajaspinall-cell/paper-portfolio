# Evaluation: Nissan Chemical Corporation (TYO:4021) — 2026-12-26
## Bear case
The stock has fallen from 9,150.00 to 6,410.00, sits 13.1% below its 200-day average and trails SPY by 19.6pp over 3 months, and nobody has identified why [Certain]. An unexplained drawdown of that size in a semiconductor-materials and agrochemicals name can precede an earnings cut (chip-cycle destocking or an agrochemical inventory correction) that the trailing figures do not yet show [Guessing]. On the mechanical through-cycle DCF the base is 5,703.64, below the price, and the blended base of 6,582.66 offers only +2.7% [Certain]; the reverse DCF needs 7.9% year-1 revenue growth, demanding for a chemicals group [Likely]. It is dearer than peers on P/E (+21%) and EV/EBITDA (+14%) [Certain]. The five-year operating margin fell from 24.5% to 22.7% even if the last 12 months recovered to 23.1%; the recovery is one year old and segment mix is unverified [Likely].

## Bull case
This is a high-return, net-cash compounder: TTM ROIC 21.6% (up 2.5pp in a year), ROE 21.2%, operating margin 23.1%, net debt/EBITDA -0.22x, Altman Z 8.88 [Certain]. FCF conversion recovered to 97.7% from 39.7% in FY2024, so the earlier FCF dip was timing, not a broken model [Likely]. The direction change is benign: the five-year operating-margin slide reversed over the last 12 months (22.1% to 23.1%), and ROIC is at its 2-year high [Certain]. The de-rating puts P/E (17th percentile), EV/EBITDA (11%) and P/FCF (7%) near the bottom of their own five-year ranges with a 6.05% FCF yield and shares down 1.56% YoY [Certain]. A return of EV/EBITDA toward its 13.0x median would carry the stock well above today's price [Likely]. Niche materials qualification and agrochemical registrations plausibly protect returns [Guessing].

## Decision
```json
{
  "ticker": "TYO:4021",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, net-cash specialty chemicals business de-rated to the bottom of its own multiple range, but with an unexplained drawdown and little discount to mechanical fair value.",
  "rationale": "Quality and balance sheet are excellent and multiples are low versus own history, but the base fair value is barely above the price, the stock is below its 200-day average (no trend strength), and the cause of the fall is unknown. Good but not compelling: AVOID, watched at the entry price.",
  "price_at_decision": 6410.00,
  "price_date": "2026-12-25",
  "research_note": "research/TYO-4021/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; the five-year operating-margin slide (24.5% FY2022 to 22.7% FY2026 [IS]) has reversed over the last 12 months (22.1% to 23.1% [IS-T]) with ROIC at its 2-year high of 21.6% [RA-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "An earnings downturn behind the unexplained fall from 9,150.00 (chip-materials destocking or agrochemical inventory correction) that pushes operating margin back toward the FY2024 low of 21.3% [IS]; the next test is results on Feb 8, 2027. Country risk is not the key risk: the overlay rates it low (JPY premium 0.5%, a weaker yen is a mild tailwind).",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC TTM falls below 15% (ratios page, trailing).", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin TTM falls below 20%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "FCF conversion (FCF/NI) stays below 60% for a fiscal year (cash-flow statement)."},
    {"text": "Net debt/EBITDA rises above 1.0x.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 8340, "basis": "EV/EBITDA re-rates from 9.7x toward its 5y median 13.0x [RA] on TTM EBITDA, in line with the EV/EBITDA base method (8,340.71) on the fact sheet."},
    "base": {"probability": 0.5, "target_price_12m": 6900, "basis": "Margins hold at 23.1% [IS-T] and P/E recovers partway from 16.2x toward its 5y median 20.4x [RA]; above the DCF-heavy blended base because the multiple sits at the 17th percentile of its own range."},
    "bear": {"probability": 0.25, "target_price_12m": 5580, "basis": "An earnings cut behind the unexplained fall takes P/E to its 5y low 14.1x [RA]; close to the through-cycle DCF base 5,703.64 rather than its 2,137.62 bear, given net cash and a 6.05% FCF yield [ST]."}
  },
  "entry_price": 5595,
  "entry_basis": "valuation file: base 6,582.66 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
