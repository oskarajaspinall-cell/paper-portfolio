# Evaluation: Halliburton Company (HAL) — 2026-12-14
## Bear case
HAL is a price-taker in a cyclical industry whose cycle is still turning down [Likely]. Over the last 12 months ROCE fell from 16.0% to 14.8% and FCF margin from 8.5% to 7.1%; ROIC sits 4.7pp, operating margin 4.4pp and FCF margin 3.4pp below their 2024 highs (Direction change lines) [Certain]. The 5-year "rising" ROCE hides an earnings slide from a 2023-24 peak, and no trough is visible yet [Likely]. The stock fell 22.4% in 3 months against SPY at -7.7%, trades 21.6% below its 200-day average with RSI 24.9, and the note finds no company-specific cause, so a deeper cut to operator budgets may be what the market is pricing [Guessing]. FCF conversion fell to 80.0% from 130.3% [Certain]. A CEO handover lands mid-downturn, with results and guidance due Jan 20, 2027 [Certain]. Cheap multiples on falling earnings can stay cheap [Likely].

## Bull case
The price already discounts a downcycle: the reverse DCF implies -1.9% revenue growth in year 1, P/E 11.3x sits at 13% of its 5y range and 38% below peers, EV/EBITDA 7.1x at 21%, and EV/Sales and P/B are below their 5y minimums [Certain]. The balance sheet is intact: net debt/EBITDA 1.54x, Altman Z 3.51, Piotroski 7 [Certain]. ROIC rose 2.1pp over the last year to 14.6% [Certain]. A 6.95% FCF yield funds buybacks (shares down 2.96% YoY) and the board expanded the authorisation on 2026-12-02 [Certain], so per-share value compounds while the price is low [Likely]. Base fair value is 36.22 with the bear case only 4.1% below the close [Certain]. The successor CEO is the internal COO [Likely]. The decline reads as cyclical, not structural: the filing delta shows no Risk Factor change [Likely].

## Decision
```json
{
  "ticker": "HAL",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROCE, operating margin and FCF margin are falling from a 2024 cyclical peak as oilfield activity slows, with the balance sheet intact (net debt/EBITDA 1.54x, Altman Z 3.51, Piotroski 7 [ST]) and ROIC up 2.1pp over the last year [RA-T]; the filing delta shows no Risk Factor change (https://www.sec.gov/Archives/edgar/data/45012/000004501226000074/hal-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A deeper or longer cut to operator drilling and completion budgets pushes margins and FCF further below the 2024 highs before a trough; the unexplained 22.4% three-month fall may be the market pricing exactly that, with guidance due Jan 20, 2027. The macro overlay is context-only and finds no adverse country risk.",
    "veto": null
  },
  "thesis": "A cyclically depressed but well-financed oilfield-services leader trades low in its own and peers' multiples, pricing a revenue decline, while buybacks compound per-share value.",
  "rationale": "The entry-price hit brought no results, guidance or filing shock; the fall tracks a sector downcycle still visible in falling ROCE, operating and FCF margins. The evidence is unchanged since the 2026-12-12 AVOID: valuation scores well, but middling quality, a narrow moat and a price-taker key risk keep conviction at 3. No position.",
  "price_at_decision": 27.82,
  "price_date": "2026-12-11",
  "research_note": "research/HAL/2026-12-14.md",
  "triggers": [
    {"text": "TTM ROIC falls below 10%, showing the downturn is cutting returns beyond a normal cyclical dip.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "TTM operating margin falls below 10%, well under the FY2021 trough of 11.4%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 10}},
    {"text": "TTM FCF margin falls below 4%, showing cash generation is breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 4}},
    {"text": "Net debt/EBITDA rises above 2.5x, eroding the balance-sheet cushion.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 45.07, "basis": "Activity troughs and EV/EBITDA re-rates to the EV/EBITDA method's bull value 45.07 [RA], below the DCF-led blended bull 64.92, which assumes a growth recovery the rolling data do not yet show [RA-T]."},
    "base": {"probability": 0.5, "target_price_12m": 33.0, "basis": "EV/EBITDA moves back toward its 5y median 7.7x [RA] on modestly lower TTM EBITDA [IS-T], below the blended base 36.22 because margins are still falling from the 2024 high."},
    "bear": {"probability": 0.25, "target_price_12m": 22.52, "basis": "The downcycle deepens and EV/EBITDA stays near its 5y low 6.1x on falling EBITDA, the EV/EBITDA bear value 22.52 [RA], below the blended bear 26.68."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the price is already below the base fair value less the margin of safety and valuation already scores well, so a lower price would not change the decision. What holds conviction at 3 is middling quality, a narrow moat and the cyclical key risk; only a visible trough in ROCE and margins would change it.",
  "replaces": null,
  "replacement_reason": null
}
```
