# Evaluation: Southern Publishing and Media Co.,Ltd. (SHA:601900) — 2026-12-27
## Bear case
The price has already run: +45.3% over 6 months, +23.6% above the 200-day average and RSI 70.5, with P/B (1.5x) and EV/Sales (1.5x) at or above their 5-year maximums [Certain]. Much of the valuation case now rests on trend strength, not discount: base fair value is only +9.0% above the 15.98 close [Certain]. If margin expansion stalls, the stock can de-rate toward its 5-year median P/E of 8.9x, and the mechanical bear fair value is 8.95 [Likely]. The moat (provincial textbook distribution rights) is unverified, and publishing is state-influenced and content-regulated: an education-policy or textbook-procurement change could cut the core earnings stream, and no official source was read on it [Guessing]. Segment mix and dividend policy are unavailable, so the quality of the margin jump to 16.6% from 13.3% cannot be decomposed [Certain]. Institutions own only 8.5% [Certain].
## Bull case
A net-cash publisher (net debt/EBITDA -1.47x) with TTM ROIC of 17.3% and FCF conversion of 99.4% is improving on every rolling-12-month metric: operating margin 16.6% against 13.3%, FCF margin 14.6% against 12.6%, gross margin up to 39.6% from 31.3% in FY2021 [Certain]. At 11.1x P/E and 7.6x EV/EBITDA it trades mid-range in its own history and well below peers at 19.8x and 14.5x, with an 8.96% FCF yield [Certain]. The reverse DCF prices -1.2% year-1 revenue growth, a decline the rising margins and returns do not show [Likely]. Educational materials in its home province give recurring, low-cyclicality demand, consistent with a beta of 0.15 [Likely]. A stable share count and Piotroski F of 6 support capital discipline [Certain]. Bull fair value is 23.62 [Certain].
## Decision
```json
{
 "ticker": "SHA:601900",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "No metric is falling: ROIC, operating margin and FCF margin all rose over the last 12 months [RA-T, IS-T, CF-T].",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "A de-rating after the 6-month run if margin expansion stalls, compounded by Chinese education or textbook-procurement policy changes that could cut the core earnings stream. The macro overlay finds the yuan stable and the policy rate unverified, so country risk is not adverse on macro grounds; regulation is the China-specific part of the key risk, unsized because no official source confirms it.",
  "veto": null
 },
 "thesis": "A net-cash, high-ROIC Guangdong publisher with margins rising on every rolling metric trades mid-range in its own multiples and well below peers, in a healthy uptrend with a real FCF yield.",
 "rationale": "Scorecard conviction 4: high and rising returns, net cash, and trend strength with a real FCF yield, below peers on earnings multiples. The thin discount and unverified regulatory moat keep it at the standard size, set by Python. Cash is at the floor and China/HK sits near its cap, so it names a replacement. [Second opinion: conviction 3; a  BUY needs both evaluations at 4+.]",
 "price_at_decision": 15.98,
 "price_date": "2026-12-25",
 "research_note": "research/SHA-601900/2026-12-27.md",
 "triggers": [
  {
   "text": "TTM ROIC falls below 12%, giving up the improvement to 17.3%.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 12
   }
  },
  {
   "text": "TTM operating margin falls below 12%, reversing the rise from 13.3% a year earlier to 16.6%.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 12
   }
  },
  {
   "text": "TTM FCF margin falls below 8%, under every fiscal year since FY2021 bar FY2024.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 8
   }
  },
  {
   "text": "A company release discloses the loss or reduction of textbook distribution rights in its home province, or net debt/EBITDA (ratios page) turns positive above 1.5x."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 23.62,
   "basis": "Margin gains hold and P/E moves toward its 5y high of 16.5x [RA], matching the mechanical bull fair value of 23.62 (fact sheet fair value)."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 17.42,
   "basis": "Rolling margins and ROIC hold at current levels [RA-T, IS-T] and the stock trades at the mechanical base fair value of 17.42 (DCF 17.17, EV/EBITDA 17.91)."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 12.8,
   "basis": "Margin expansion stalls after the run and P/E de-rates to its 5y median of 8.9x [RA] on TTM earnings, above the EV/EBITDA bear of 11.25 because net cash cushions the downside [BS]."
  }
 },
 "replaces": "SHA:603939",
 "replacement_reason": "Cash is at the floor and a new China/HK position would breach the 25% country cap; SHA:603939 is the largest China/HK holding, so selling it frees both. It is at conviction 4, so the swap stands only if this idea passes the 15pp fair-value and expected-value test; otherwise the BUY waits in the funding queue.",
 "second_opinion": {
  "file": "research/SHA-601900/2026-12-27-evaluation-2.md",
  "conviction": 3
 },
 "entry_price": 14.81,
 "entry_basis": "Second opinion at conviction 3: valuation file: base 17.42 x 0.85"
}
```
