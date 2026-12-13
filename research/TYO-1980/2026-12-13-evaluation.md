# Evaluation: Dai-Dan Co., Ltd. (TYO:1980) — 2026-12-13
## Bear case
The thesis rests on a contracting margin that has tripled, from 4.7% to 15.4% operating, with no proven moat behind it [Certain]. This looks like pricing and mix in a construction upcycle that competitors can erode [Likely]. The market already pays for permanence: P/E 15.0x, EV/EBITDA 8.7x and P/B 3.3x all sit above their 5-year maxima, and the reverse DCF only works if today's margins hold [Certain]. A de-rating toward the 5-year median P/E of 9.1x on flat earnings would cost a large part of the price [Likely]. The Direction change is real: FCF margin fell from 22.7% to 11.1% over 12 months while profits rose [Certain]; in contracting that is usually working capital, but it can also signal looser terms on a bigger backlog [Guessing]. The price is +23.8% above its 200-day average after a +48.7% year, so a slowdown would be priced hard [Likely]. Fair value is flagged unreliable [Certain].

## Bull case
Returns have stepped up sharply: ROIC 53.8% TTM, ROE 23.6%, operating margin still rising over the last 12 months (12.3% to 15.4%) [Certain]. The balance sheet is net cash (net debt/EBITDA -2.09x), Piotroski 7, Altman Z 5.26 [Certain]. Against five Japanese contractor peers it trades in line on earnings (P/E -3%, EV/EBITDA -8% vs peers), so the premium is to its own history, not to the sector [Certain]. FCF yield is 6.37% and TTM FCF conversion 95.6%, so the FCF dip looks like normal working-capital lumpiness given the -222.8% to 215.3% conversion range over five years [Likely]. The DCF method's base of 4,696.37 suggests room if the margin holds [Guessing]. Momentum is strong (+41.3pp vs SPY over 3 months) with a low beta of 0.59 [Certain].

## Decision
```json
{
  "ticker": "TYO:1980",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash Japanese building-systems contractor whose margins and returns have stepped up sharply, but whose price already sits above every 5-year multiple and assumes the upcycle margin is permanent.",
  "rationale": "Quality and balance sheet are excellent, but there is no demonstrated moat, every multiple is above its 5-year maximum and fair value is unreliable, so the price leaves no margin of safety against margin mean reversion. Good but not compelling: AVOID.",
  "price_at_decision": 3545.00,
  "price_date": "2026-12-11",
  "research_note": "research/TYO-1980/2026-12-13.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "FCF margin fell from 22.7% to 11.1% over 12 months [CF-T,IS-T] while operating margin rose from 12.3% to 15.4% [IS-T] and TTM FCF conversion is 95.6% [CF,IS]; five-year conversion swings from -222.8% to 215.3% show working-capital lumpiness typical of contracting, not a broken model.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Margin mean reversion: the operating margin tripled in a construction upcycle with no researched durable advantage, and the price (every multiple above its 5-year max, +23.8% above the 200-day average) would de-rate if margins or growth slow. Macro overlay is context-only; yen weakness affects only USD translation, not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 10%, showing the upcycle margin is reverting.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 10}},
    {"text": "ROIC (TTM) falls below 25%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "FCF margin (TTM) falls below 5%, i.e. cash stops following earnings.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 4696, "basis": "Margins hold and the DCF method's base of 4,696.37 [IS,CF,RA] is reached as the market accepts the step-up in ROIC to 53.8% [RA]."},
    "base": {"probability": 0.45, "target_price_12m": 3400, "basis": "P/E eases slightly below today's 15.0x and the peer median of 15.4x [RA, peers] as FCF lags earnings, with margins near 15.4% [IS]."},
    "bear": {"probability": 0.30, "target_price_12m": 2150, "basis": "Margins revert toward history and P/E falls back to its 5-year median of 9.1x [RA], the de-rating risk named in the Bear case."}
  },
  "entry_price": 3000,
  "entry_basis": "P/E back near its 5-year max of 12.7x [RA] on TTM earnings, where the price would no longer sit above its own history; fair value is flagged unreliable so its base less 15% is not used."
}
```
