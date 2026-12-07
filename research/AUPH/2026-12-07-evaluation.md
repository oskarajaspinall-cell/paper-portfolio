# Evaluation: Aurinia Pharmaceuticals (AUPH) — 2026-12-07
## Bear case
This is one drug in one disease: LUPKYNIS earns essentially all revenue, and biologics (belimumab, obinutuzumab) already compete in lupus nephritis [Likely]. Headline returns overstate the business: net margin of 97.7% and ROIC of 103.1% include recognition of deferred tax assets, cash taxes now apply, and P/E of 6.3x is flattered [Likely]. Piotroski F is only 4 and the CFO left in September [Certain]. EV/Sales of 4.7x sits above the peer median of 3.2x, and the mechanical bear fair value of 7.49 shows how far a single-asset franchise can de-rate if growth stalls [Certain]. R&D on aritinercept is rising, so the margin peak may be near [Guessing]. The price is 6.3% below its 200-day average with 12-month relative strength of -13.4pp vs SPY: the market is not yet rewarding the results, and there is no trend support [Certain].
## Bull case
Profitability is real at the cash level: TTM FCF margin 55.0% and operating margin 51.6%, both up over the last year, with no direction-change warning [Certain]. Product sales grew 12% in Q3 [company-reported] and 2026 revenue guidance was raised [Likely]. The Teva settlement means no generic before December 2036 [company-reported], a long runway for a drug earning these margins [Certain]. Cash and investments of $486.9M [company-reported] give net cash (net debt/EBITDA -2.31x), funding R&D and buybacks that cut shares 4.00% YoY [Certain]. At 14.76 the stock trades on 11.0x P/FCF (peers 23.7x, own 5y minimum 15.5x) and 8.2x EV/EBITDA, below its 5y minimum of 13.5x, a 9.09% FCF yield [Certain]. Base fair value of 17.26 sits above the price [Certain].
## Decision
```json
{
 "ticker": "AUPH",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "Python lists no falling ROIC, operating margin or FCF margin: all rose over the last year (fact sheet Recent direction, RA-T, IS-T, CF-T).",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Single-product concentration: LUPKYNIS faces biologic competition in lupus nephritis, so a sales stall would de-rate the stock toward the EV/Revenue bear value; generic risk is deferred to 2036 by the Teva settlement [company-reported]. Macro overlay weight is context; no adverse country risk.",
  "veto": null
 },
 "thesis": "A highly cash-generative, net-cash single-drug franchise protected from generics until 2036 trades below its own 5-year minimum P/FCF and EV/EBITDA, pricing a fade that raised guidance does not show.",
 "rationale": "Rising cash margins, net cash, a long patent runway and a deep discount to its own multiple history outweigh single-product risk. Scorecard sets conviction 4; Python sizes it. Cash sits near the floor, so it replaces JKHY, a conviction-3 holding whose own thesis says the price already implies its growth. [Second opinion: conviction 3; a  BUY needs both evaluations at 4+.]",
 "price_at_decision": 14.76,
 "price_date": "2026-12-04",
 "research_note": "research/AUPH/2026-12-07.md",
 "triggers": [
  {
   "text": "TTM operating margin falls below 40% (income-statement trailing page).",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 40
   }
  },
  {
   "text": "TTM FCF margin falls below 40% (cash-flow trailing page).",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 40
   }
  },
  {
   "text": "Quarterly LUPKYNIS net product sales growth turns negative year on year (10-Q MD&A)."
  },
  {
   "text": "A generic voclosporin launch date earlier than the Teva-settlement date, or a new patent loss (8-K / 10-Q legal proceedings)."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 20.8,
   "basis": "Sales growth continues under raised guidance and P/FCF re-rates to its 5y minimum of 15.5x [RA], above the mechanical bull 18.44 because net cash and FCF yield are not captured by EV/Revenue."
  },
  "base": {
   "probability": 0.55,
   "target_price_12m": 17.26,
   "basis": "Margins hold near TTM 51.6% operating [IS-T] and the stock reaches the mechanical base fair value 17.26 (EV/Revenue, fact sheet Fair value)."
  },
  "bear": {
   "probability": 0.2,
   "target_price_12m": 10.5,
   "basis": "Biologic competition stalls LUPKYNIS sales and the single-asset discount widens toward the EV/Revenue bear 7.49; held above it by net cash (net debt/EBITDA -2.31x [BS,IS]) and buybacks."
  }
 },
 "replaces": "JKHY",
 "replacement_reason": "Cash is barely above the 1.5% floor (owner rule), so a full-size buy needs funding. JKHY is held at conviction 3 below the buy bar and its latest thesis says the price already implies growth above the company's framework; AUPH is a conviction-4 idea trading below base fair value and its own 5-year multiple minimums.",
 "second_opinion": {
  "file": "research/AUPH/2026-12-07-evaluation-2.md",
  "conviction": 3
 },
 "entry_price": 14.67,
 "entry_basis": "Second opinion at conviction 3: valuation file: base 17.26 x 0.85"
}
```
