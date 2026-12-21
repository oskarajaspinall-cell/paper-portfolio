# Evaluation: Bosideng International Holdings Limited (HKG:3998) — 2026-12-21
## Bear case
Bosideng is a single-category, weather-dependent brand: one warm winter or a weaker Chinese consumer can hit sell-through and force discounting [Likely]. Gross margin has already slipped from 60.1% to 56.9% over five years [Certain], which may be early brand fatigue or channel mix rather than noise [Guessing]. The rolling FCF margin fell from 20.8% to 17.2% over the last year [Certain], and TTM ROIC sits 20.4pp below its 68.7% 2-year high [Certain]; if inventory is building into the season, both could fall further [Guessing]. It trades at a premium to Anta, Li Ning, Xtep and Topsports on P/E, EV/EBITDA and P/B [Certain]. China country risk is real but unverified: CNY and the LPR were [data unavailable] in the overlay, and no official source confirmed a regulatory event [Certain]. The H1 FY2027 results (2026-11-25) were not analysed in the note [Certain].
## Bull case
A net-cash brand (net debt/EBITDA -1.53x, Altman Z 4.73) earning TTM ROIC of 48.3% and ROCE of 31.5% [Certain]. The rolling ROIC rose 10.5pp on a year earlier and the operating margin is at its 2-year high of 20.1% [Certain]; the gap to the FY2026 ROIC peak compares a September TTM (pre-season inventory) with a March year-end, so it reads as seasonal rather than structural [Likely]. FCF conversion is still 116.7% [Certain], so the FCF-margin dip looks like working-capital timing [Likely]. The stock is cheap on its own history: P/E 11.3x at the 12th percentile of its 5y range, EV/EBITDA 5.3x below its 5y minimum, a 10.37% FCF yield, while the reverse DCF implies -4.8% revenue growth [Certain]. Base fair value is 6.51 HKD, and the price sits above its 200-day average with positive relative strength vs SPY [Certain].
## Decision
```json
{
  "ticker": "HKG:3998",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "China's leading down-jacket brand, net cash with high ROIC and a 20% operating margin at its 2-year high, trades at the bottom of its own 5-year P/E and EV/EBITDA ranges while the price implies shrinking revenue.",
  "rationale": "Quality and balance sheet intact; the ROIC and FCF-margin gaps read as seasonal working capital with conversion above 100%. The discount to own-history multiples remains. Gross-margin drift and weather dependence keep it at the standard size; Python sizes nothing new.",
  "price_at_decision": 4.56,
  "price_date": "2026-12-18",
  "research_note": "research/HKG-3998/2026-12-21.md",
  "entry_price": null,
  "entry_basis": "Already conviction 4 at today's price on the scorecard; price is not the obstacle, so a lower price would not change the decision.",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The rolling FCF margin fell 20.8% -> 17.2% while FCF conversion stayed at 116.7% and the operating margin is flat at its 2-year high of 20.1% [CF-T, IS-T]; ROIC is up 10.5pp on a year earlier and its gap to the 68.7% FY2026 peak compares a September TTM with a March year-end, consistent with pre-season inventory, not lost share [RA-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A warm winter or weaker Chinese discretionary demand forces discounting, extending the gross-margin slide (60.1% -> 56.9%) into operating margin. China country risk (CNY, LPR, regulation) is unverified in the overlay, not adverse, and the 3.5% premium is already in fair value, so it is not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Gross margin (TTM) falls below 54%, showing brand discounting.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 54}},
    {"text": "Operating margin (TTM) falls below 17%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 17}},
    {"text": "ROIC (TTM) falls below 30%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "FCF margin on the trailing cash-flow page falls below 10% for a reported period, or net debt/EBITDA rises above 0x (net cash gone)."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 7.19, "basis": "Winter sell-through holds margins and the market pays the DCF base value of 7.19 HKD [fact sheet Fair value], consistent with P/E moving back above its 12.8x 5y median [RA]."},
    "base": {"probability": 0.5, "target_price_12m": 5.8, "basis": "Flat 20.1% operating margin [IS-T] and partial re-rating toward the 6.51 HKD blended base fair value, held back by the peer premium on P/E and EV/EBITDA [RA, peers]."},
    "bear": {"probability": 0.25, "target_price_12m": 3.9, "basis": "A warm winter extends the gross-margin slide and P/E falls to its 10.3x 5y minimum on lower earnings [RA, IS], below the 4.54 HKD bear fair value."}
  }
}
```
