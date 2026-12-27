# Evaluation: MIXI, Inc. (TYO:2121) — 2026-12-27
## Bear case
Returns are rolling over. TTM ROIC fell from 17.3% to 15.6%, 7.0pp below its 2-year high of 22.6%; operating margin fell from 16.5% to 14.3% in twelve months [Certain]. The Q4 FY2026 call tied lower operating income to PointsBet amortization, but gross margin has slid every year from 75.0% to 65.8%, a likely lasting mix shift to lower-margin betting [Likely]. The games franchise is hit-driven and its moat hard to underwrite [Guessing]. The FCF jump to 15.9% may be partly one-off around the bitbank sale [Guessing]. Net cash has shrunk from -5.43x to -1.56x EBITDA [Certain]. There is no reliable discount: the fair value is flagged unreliable, EV/EBITDA sits above its 5y max, and the price is 30.2% above its 200-day average after +55.6% in a year, so a growth slowdown would de-rate it [Likely]. AUD weakness and a rising RBA rate weigh on PointsBet [Likely].
## Bull case
On earnings and cash it is cheap: P/E 12.5x sits at 10% of its 5y range against a 27.8x peer median, P/FCF 8.6x is below its 5y minimum and the FCF yield is 11.58% [Certain]. The reverse DCF prices in revenue falling 18.4% in year 1, while Q2 sales rose and EBITDA grew strongly on digital entertainment [Likely]. The balance sheet is still net cash, Altman Z is 3.56, and shares fell 3.72% YoY on buybacks [Certain]. The 1-year ROIC and margin dip is explained by acquisition amortization rather than lost share [Likely], and FCF margin rose to 15.9% from 4.8% [Certain]. Founder control (insiders 51.62%) aligns owners [Likely]. The trend is strong without being parabolic (RSI 59.9) [Certain].
## Decision
```json
{
  "ticker": "TYO:2121",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A cash-generative, net-cash Japanese games and betting operator on a low earnings multiple, but with falling returns, eroding gross margin and a hit-driven franchise whose durability is unproven.",
  "rationale": "Cheap on P/E and P/FCF, but ROIC and operating margin are falling, gross margin erodes yearly, the moat is unproven, the fair value is unreliable and EV/EBITDA sits above its own 5y range, so neither a discount nor trend strength earns points. Not a buy.",
  "price_at_decision": 4215.0,
  "price_date": "2026-12-25",
  "research_note": "research/TYO-2121/2026-12-27.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The Q4 FY2026 call links lower operating income to higher amortization from the PointsBet consolidation (https://stockanalysis.com/quote/tyo/2121/transcripts/535270-q4-2026/), while FCF margin rose to 15.9% TTM and the balance sheet stays net cash [CF-T, BS]; the gross margin slide is a mix shift, not lost share.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "The digital entertainment franchise fading while PointsBet's lower-margin betting keeps diluting margins, which would de-rate a stock trading 30.2% above its 200-day average. The adverse Australian country risk (AUD/JPY down, RBA hike) is not the key risk: the overlay finds only a translation effect on a segment whose share is unverified.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM ROIC falls below 12% (ratios page)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 12}},
    {"text": "TTM operating margin falls below 11%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 11}},
    {"text": "TTM FCF margin falls below 8%, showing the jump was one-off", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 8}},
    {"text": "Gross margin falls below 62%, continued mix or cost erosion", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 62}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 5250, "basis": "P/E returns to its 5y median 15.6x [RA] on TTM earnings as Q2 growth in digital entertainment holds (transcript Q2 2027); the unreliable DCF-led blend is not used."},
    "base": {"probability": 0.5, "target_price_12m": 4700, "basis": "P/FCF edges back toward its 5y minimum of 10.7x [RA] on a partly one-off FCF base, with ROIC holding near 15.6% [RA-T]."},
    "bear": {"probability": 0.25, "target_price_12m": 3000, "basis": "Growth slows and the stock de-rates to the EV/Revenue method base of 2,999.44 [fact sheet fair value], erasing the premium over the 200-day average 3,238.01 [ST,HI]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
