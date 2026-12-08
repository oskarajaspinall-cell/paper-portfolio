# Evaluation: Deckers Outdoor Corporation (DECK) — 2026-12-08
## Bear case
The fall has no identified cause: no headline after 2026-11-20 explains the 12.6% six-session drop, so the market may be pricing holiday sell-through weakness we cannot see before the Jan 28, 2027 report [Guessing]. Demand is the weak point: the 10-Q cites softer US DTC demand, heavier athletic promotions and mixed reception of product updates, and October brought a guidance cut [Certain]. Reuters reports rival discounting hitting premium brands; if HOKA must follow, the 58.9% gross margin is the first casualty [Likely]. ROIC is falling over 12 months (72.7% to 66.5%), far below its 131.4% 2-year high [Certain]. Recent EPS included non-recurring IEEPA tariff refunds [company-reported] [Certain]. The price is 20.7% below its 200-day average with no trend support, and the mechanical bear fair value of 37.93 shows how far a brand-fade case can run [Likely]. Brand heat, not a structural moat, carries returns [Likely].
## Bull case
Nothing in the business changed since our 2026-11-28 HOLD: margins and cash flow are the same TTM figures [Certain]. Operating margin is flat at 23.6%, ROCE is at its 2-year high of 45.7% and FCF margin is stable at 18.9%, so the ROIC fall is the capital base, not profitability [Likely]. The stock trades at 10.1x P/E and 6.8x EV/EBITDA, below its 5y minimums of 13.9x and 9.3x and well below peers, with a 10.38% FCF yield [Certain]. The reverse DCF implies -4.3% year-1 revenue growth while the company still guides growth, only slower [Likely]. Net cash and a 6.97% YoY share-count reduction compound per-share value at these prices [Certain]. A stock-specific drop with no new fundamental news looks like an overreaction to an already-known slowdown [Likely]. Base fair value 112.02 sits well above the price [Certain].
## Decision
```json
{
 "ticker": "DECK",
 "decision": "ADD",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Python flags TTM ROIC falling (72.7% to 66.5%) and the 3-year FCF margin slip, but operating margin is flat at 23.6% and ROCE is at its 2-year high of 45.7% [RA-T, IS-T]; FCF margin is flat year on year at 18.9% [CF-T]. The slowdown is a guided growth reset from the October cut (10-Q https://www.sec.gov/Archives/edgar/data/910521/000162828026068116/deck-20260930.htm) with net cash intact, not lost profitability.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "HOKA/UGG demand fades and rival discounting forces markdowns that break the 58.9% gross margin (Reuters 2026-10-22; 10-Q). The unexplained December drop may foreshadow weak holiday sell-through at the Jan 28, 2027 report. Macro is context only (overlay: dollar and real-yield headwinds likely priced), so country risk is not the key risk.",
  "veto": null
 },
 "thesis": "A net-cash, very high-return footwear brand owner with flat margins and ROCE at its 2-year high trades below its own 5-year minimum multiples at a 10.38% FCF yield, pricing a revenue decline its slowed-but-positive outlook does not show.",
 "rationale": "The drop has no new fundamental cause: TTM margins and cash flow are unchanged since the 2026-11-28 HOLD, so the lower price only deepens the discount to own history and peers. The scorecard sets conviction 4; Python sizes the add, which deployable cash above the floor will limit.",
 "price_at_decision": 75.99,
 "price_date": "2026-12-07",
 "research_note": "research/DECK/2026-12-08.md",
 "triggers": [
  {
   "text": "TTM gross margin falls below 55%, under the FY2024 level of 55.6%, showing rival discounting or markdowns are eroding full-price discipline.",
   "check": {
    "source": "statistics",
    "field": "grossMargin",
    "op": "<",
    "value": 55
   }
  },
  {
   "text": "TTM operating margin falls below 20%, showing tariffs and promotions are eroding profitability beyond the flat 23.6% today.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 20
   }
  },
  {
   "text": "TTM FCF margin falls below 12%, under the FY2023 level of 12.6%, showing cash generation is breaking down.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 12
   }
  },
  {
   "text": "TTM revenue (income statement page) declines year on year for two consecutive quarters, showing the brands have stopped growing."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 125,
   "basis": "Growth stabilises and the market prices the DCF base of 125.61 [IS,CF,ST], consistent with margins held at 23.6% operating [IS-T]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 100,
   "basis": "Slower but positive growth lets P/E recover toward its 5y minimum of 13.9x [RA] on flat TTM earnings, below the blended base fair value of 112.02 because the P/E method (84.84) discounts the guidance cut."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 60,
   "basis": "Rival discounting (Reuters 2026-10-22) forces HOKA markdowns, earnings fall and P/E stays near today's 10.1x [RA]; above the mechanical bear 37.93 because net cash and a 10.38% FCF yield [ST] support the price."
  }
 },
 "new_evidence": {
  "type": "price_move",
  "text": "The close fell 12.6% in 6 sessions since the 2026-11-28 HOLD (dip radar), with no new fundamental news; the business evidence is unchanged and the scorecard on today's fact sheet decides."
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/DECK/2026-12-08-evaluation-2.md",
  "conviction": 4
 }
}
```
