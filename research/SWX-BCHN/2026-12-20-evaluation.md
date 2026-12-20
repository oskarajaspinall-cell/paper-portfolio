# Evaluation: Burckhardt Compression Holding AG (SWX:BCHN) — 2026-12-20
## Bear case
This is a lumpy, order-driven capex supplier, and the multiples may be low because earnings sit near a cyclical high [Guessing]. H1 sales fell 11.1% on backlog and delivery timing, and the June call guided lower sales and margins for the year [Likely]. ROIC is 4.7pp below its 2-year high of 44.0% and ROCE fell from 29.3% to 26.0% over 12 months, so part of the ROIC gain reflects a smaller capital base rather than better returns on it [Likely]. FCF is volatile: -0.1% of sales in FY2024, so the 9.28% FCF yield may not persist through a weak order year [Certain]. The fair-value range is very wide (DCF bear 27.58), and P/B of 5.2x sits above peers [Certain]. The geographic revenue split is [data unavailable], so foreign and energy-cycle exposure is unverified [Certain]. If growth slows, a stock 5.0% above its 200-day average could de-rate further [Guessing].
## Bull case
A net-cash niche leader (net debt/EBITDA -0.53x) earning 39.3% ROIC and 32.6% ROE, with operating margin up from 10.9% in FY2022 to 13.7% TTM [Certain]. It trades at 16.9x P/E and 10.6x EV/EBITDA, near the bottom of its own 5-year ranges and below peer medians of 23.0x and 12.6x; P/FCF of 10.8x is about half the peer median [Certain]. The reverse DCF implies -7.4% year-1 revenue growth, while H1 order intake grew 5.4%, adjusted EBIT margin held at 12.8% and guidance was confirmed [Likely]. The rolling FCF margin recovered to 16.4% from 13.8%, so the 5-year FCF decline looks like project working-capital timing, not a broken model [Likely]. Installed-base services in safety-critical compressors and wins like Uniper Bierwang support recurring revenue [Likely]. The price is above both its 50- and 200-day averages and has beaten SPY over 3 and 6 months [Certain].
## Decision
```json
{
 "ticker": "SWX:BCHN",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "Over the last year ROIC rose (35.0% to 39.3%), operating margin was flat and FCF margin rose (13.8% to 16.4%) [RA-T, IS-T, CF-T]; the ROCE dip and ROIC sitting below its 2-year high reflect H1 delivery timing (sales down 11.1% while orders grew 5.4%, H1 transcript), not lost share.",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "An order-intake downturn in gas, LNG and hydrogen projects turns the H1 sales dip into a multi-year earnings decline, showing current margins were a cyclical peak. Country risk is not the key risk: the overlay finds no adverse country signal for a CHF reporter with a 0.0% premium.",
  "veto": null
 },
 "thesis": "A net-cash, high-ROIC compressor specialist trades near the bottom of its own 5-year P/E and EV/EBITDA ranges and below peers, while the price implies a revenue fall that confirmed guidance and growing H1 orders do not show.",
 "rationale": "Scorecard conviction 4: high returns, net cash, stable rolling margins and a real discount to its own history and peers. The cyclical order risk keeps it at the standard size, set by Python. Cash is at the floor, so it names BUD:RICHTER, a conviction-3 holding being sold, as the replacement.",
 "price_at_decision": 524.0,
 "price_date": "2026-12-18",
 "research_note": "research/SWX-BCHN/2026-12-20.md",
 "triggers": [
  {
   "text": "TTM ROIC falls below 25%, giving up most of the rise from 17.8% in FY2022.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 25
   }
  },
  {
   "text": "TTM operating margin falls below 11.5%, reversing most of the expansion from 10.9% in FY2022 to 13.7%.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 11.5
   }
  },
  {
   "text": "TTM FCF margin falls below 8%, showing cash generation is breaking down beyond project timing.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 8
   }
  },
  {
   "text": "The H2 results (Jun 3, 2027) report a year-on-year fall in order intake, or net debt/EBITDA (ratios page) rises above 1.5x without an acquisition."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 754.53,
   "basis": "Orders convert and EV/EBITDA re-rates toward its 5y median of 13.8x [RA]: the EV/EBITDA method's bull value 754.53 [IS,BS,RA]."
  },
  "base": {
   "probability": 0.45,
   "target_price_12m": 675.9,
   "basis": "Guidance holds and the multiple moves partway back from the 14% position in its 5y range: the EV/EBITDA method's base value 675.90 [IS,BS,RA], below the blended base because the DCF leg depends on lumpy FCF."
  },
  "bear": {
   "probability": 0.3,
   "target_price_12m": 469.88,
   "basis": "Sales keep falling on delivery timing and EV/EBITDA stays near its 5y low of 9.4x [RA]: the EV/EBITDA method's bear value 469.88; the DCF bear (27.58) is set aside as it extrapolates the FY2024 negative FCF."
  }
 },
 "replaces": "BUD:RICHTER",
 "replacement_reason": "Cash is at the floor; BUD:RICHTER was re-scored to conviction 3 (below the buy bar) and its sale is pending, while this idea is conviction 4 with a larger discount to its own history.",
 "second_opinion": {
  "file": "research/SWX-BCHN/2026-12-20-evaluation-2.md",
  "conviction": 4
 }
}
```
