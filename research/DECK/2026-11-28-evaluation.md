# Evaluation: Deckers Outdoor Corporation (DECK) — 2026-11-28
## Bear case
The guidance cut on 2026-10-22 says HOKA and UGG growth is slowing while rivals discount aggressively [Likely]. If HOKA's brand heat is fading, the 5y multiples are the wrong anchor and the stock is cheap for a reason [Guessing]. ROIC fell to 66.5% from 72.7% over the last year, far below its 2-year high of 131.4%; margins are flat, so this is a bigger capital base rather than erosion, but it ends the improving-returns story [Likely]. Current margins are flattered by non-recurring tariff refunds booked in cost of sales, and tariff mitigation won't fully offset the cost this year [Certain]. The Europe 3PL disruption raised chargeback reserves [Certain]. Price is 10.5% below its 200-day average, with no trend support [Certain]. FCF margin is down over 3 years [Certain]. The P/E method's base value of 84.84 sits under the price [Certain].

## Bull case
This is a net-cash business (net debt/EBITDA -0.48x) with ROCE at its 2-year high of 45.7%, a 58.9% gross margin, a 23.6% operating margin and FCF conversion of 99.3% [Certain]. It trades below its own 5y minimum P/E (11.5x vs 13.9x) and EV/EBITDA (7.9x vs 9.3x), and on FCF multiples it is well below peers, at a 9.07% FCF yield [Certain]. The reverse DCF implies -1.1% year-1 revenue growth, but Q2 revenue still grew and margin expectations rose [Likely]. Management kept full-price discipline rather than matching rival promotions, which protects brand equity [Likely]. Buybacks cut the share count 6.97% in a year, funded from internal cash [Certain]. Base fair value is 112.74 (+29.7%) [Certain]. The thesis behind the 2026-11-23 HOLD is unchanged: no trigger has fired [Certain].

## Decision
```json
{
  "ticker": "DECK",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A net-cash, very high-return footwear brand owner with flat margins and ROCE at its 2-year high trades below its own 5-year minimum P/E and EV/EBITDA at a 9.07% FCF yield, pricing a revenue decline its slowed-but-positive outlook does not show.",
  "rationale": "No trigger has fired and the evidence matches the 2026-11-23 HOLD: quality is intact and the valuation is deeply below its own history, but slowing growth, tariff costs and fading brand heat keep the stock short of an ADD. Hold at the current size.",
  "price_at_decision": 86.94,
  "price_date": "2026-11-27",
  "research_note": "research/DECK/2026-11-28.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "TTM ROIC fell 72.7% -> 66.5% [RA-T] while operating margin was flat at 23.6% [IS-T] and ROCE rose to its 2-year high of 45.7% [RA-T]: a larger capital base and lower net cash (net debt/EBITDA -0.48x vs -1.14x FY2026 [BS,IS]), not margin erosion; the FCF margin fall over 3 years is small and flat over the last year [CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "HOKA/UGG brand heat fades as rivals discount, turning the guided growth slowdown (sales guidance cut 2026-10-22, https://www.wsj.com/business/earnings/deckers-cuts-sales-outlook-amid-slower-hoka-ugg-growth-84f46d5c) into a structural decline that breaks full-price discipline and gross margin.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM gross margin falls below 55%, under the FY2024 level of 55.6%, showing rival discounting or markdowns are eroding full-price discipline.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 55}},
    {"text": "TTM operating margin falls below 20%, showing tariffs and promotions are eroding profitability beyond the flat 23.6% today.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 12%, under the FY2023 level of 12.6%, showing cash generation is breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 12}},
    {"text": "TTM revenue (income statement page) declines year on year for two consecutive quarters, showing the brands have stopped growing."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 130, "basis": "Growth holds and P/E re-rates toward its 5y median 17.6x [RA] on TTM earnings, between the base and bull fair values (112.74 / 182.77)."},
    "base": {"probability": 0.5, "target_price_12m": 105, "basis": "Slower but positive growth with flat margins; P/E recovers part way toward its 5y min 13.9x [RA], a little below the 112.74 base fair value because the guidance cut tempers the DCF's growth."},
    "bear": {"probability": 0.25, "target_price_12m": 65, "basis": "HOKA brand fade and rival discounting compress margins; value near the P/E method's bear value of 67.01 [IS,RA] as earnings fall from flattered levels (tariff refunds, note section 5)."}
  },
  "entry_price": 82.0,
  "entry_basis": "The valuation file's default (base 112.74 x 0.85) sits above today's price, so it can't be used. Instead: at about this price the value blend of the valuation file's base fair value [IS,BS,CF,RA,ST,HI] and these scenarios reaches the scorecard's top upside band (30%), which lifts the total to the buy threshold of 9 on the same evidence."
}
```
