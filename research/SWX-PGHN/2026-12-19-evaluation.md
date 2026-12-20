# Evaluation: Partners Group Holding AG (SWX:PGHN) — 2026-12-19
## Bear case
The fall to the entry level is not noise: the Global Value SICAV withdrawal cap, a drop in H1 performance income and a CEO change all hit the franchise that the moat rests on [Likely] (WSJ, Reuters headlines in fact sheet). If evergreen clients keep redeeming, management fees, not just performance fees, come under pressure, and the fee impact of the fund split is unverified [Guessing]. Operating margin is 59.7%, down 1.1pp over 12 months and 2.5pp below its 2-year high of 62.2% [Certain] (IS-T). The 78.2% FCF margin is flattered by realisation timing and should not be extrapolated [Likely]. Net debt/EBITDA has climbed from -0.03x to 1.76x while the company keeps buying assets [Certain] (BS,IS). Price sits 18.3% below its 200-day average with no sign of a turn [Certain] (HI). The 12.8x P/E partly reflects earnings risk, and P/B of 10.3x is far above peers [Certain] (RA).

## Bull case
At 586.20 CHF the stock trades at 12.8x P/E and 11.7x EV/EBITDA, both below their own 5-year minimums of 20.2x and 18.0x [Certain] (RA), with a 12.78% FCF yield [Certain] (ST). The reverse DCF implies only 0.5% year-1 revenue growth [Certain], so the price already assumes no recovery in fundraising or exits. ROIC of 28.4% is flat over the last year and ROCE rose from 39.2% to 51.3% [Certain] (RA-T): the 5-year ROIC fall is a normalisation from the FY2021 performance-fee peak, not a collapse [Likely]. Management reported record H1 fundraising and management income growth [Likely] (H1 2026 transcript headline). Shareholders approved the fund split, ending the acute phase of the overhang [Likely] (Reuters 2026-11-23). Share count is falling 1.06% a year and insiders own 17.63% [Certain] (ST). Mechanical base fair value is 864.73 CHF, with even the DCF leg at 673.75 above the price [Certain].

## Decision
```json
{
 "ticker": "SWX:PGHN",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "temporary",
  "decline_evidence": "Operating margin is down 1.1pp over 12 months (IS-T) and 5y ROIC fell from a FY2021 performance-fee peak; H1 2026 performance income fell while management income grew and fundraising was a record (WSJ and H1 2026 transcript headlines in the fact sheet), and ROIC is flat over the last year (RA-T), so the dip is a performance-fee trough with the balance sheet intact, not lost share.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "The evergreen Global Value SICAV withdrawal cap turns into lasting redemptions and slower fundraising, cutting management fees, the recurring base of the thesis; the fee impact of the fund split is unverified. Macro overlay is context only and finds no adverse CHF country risk.",
  "veto": null
 },
 "thesis": "A high-return private-markets manager trading below its own 5-year minimum multiples on a performance-fee trough, if the evergreen-fund problem does not erode management fees.",
 "rationale": "Scorecard gives conviction 4: high, flat ROIC, a temporary performance-fee dip and multiples below their own 5-year minimums. The fall to the entry level traces to the evergreen-fund cap and H1 results, which the price already discounts. Python sizes it; with little cash and no holding below the bar, it waits in the funding queue.",
 "price_at_decision": 586.2,
 "price_date": "2026-12-18",
 "research_note": "research/SWX-PGHN/2026-12-19.md",
 "triggers": [
  {
   "text": "Operating margin (TTM) falls below 55%, showing management fees, not just performance fees, are eroding.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 55
   }
  },
  {
   "text": "ROIC (TTM) falls below 20%.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 20
   }
  },
  {
   "text": "Net debt/EBITDA rises above 3.0x.",
   "check": {
    "source": "statistics",
    "field": "debtEbitda",
    "op": ">",
    "value": 3.0
   }
  },
  {
   "text": "The company reports net outflows or a further redemption cap on its evergreen programmes in its next results (Mar 16, 2027)."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 864.73,
   "basis": "Fundraising and exits recover so the blended DCF/P-E base fair value of 864.73 CHF is reached, still with P/E below its 5y minimum of 20.2x [RA]."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 673.75,
   "basis": "Management fees hold but performance fees stay subdued; price moves to the DCF base of 673.75 CHF, which uses AUM/fee cash flow rather than the P/E leg on the current earnings [factsheet fair value]."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 527.96,
   "basis": "Evergreen redemptions persist after the fund split (Reuters 2026-11-23 headline) and the price falls to the DCF bear value of 527.96 CHF [factsheet fair value]."
  }
 },
 "replaces": null,
 "replacement_reason": null,
 "second_opinion": {
  "file": "research/SWX-PGHN/2026-12-19-evaluation-2.md",
  "conviction": 4
 }
}
```
