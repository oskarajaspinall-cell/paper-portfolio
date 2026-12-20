# Evaluation: Ambev S.A. (BVMF:ABEV3) — 2026-12-19
## Bear case
The fall from the 17.00 high (2026-10-23) followed Lula's runoff win, not results [Likely]: the risk is policy, which no model sees. A new government can raise beverage excise, tax interest on capital (the main payout route) or pressure prices, hitting Brazil beer, the core profit pool [Guessing]. Neither the BRL move nor the election outcome is officially verified in the overlay, so a USD holder carries unmeasured currency risk [Certain]. Brazil beer volume grew only 0.5% in Q3 and Argentina's volume fell on a soft consumer [Likely]; growth is price/mix, which a squeezed consumer can reverse [Guessing]. The 27.7% TTM FCF margin is a 2-year high above every fiscal year shown, so part may be timing [Likely]. P/B 2.5x is level with peers; the discount is concentrated in earnings multiples that a country risk premium of 3.0% partly justifies [Likely].
## Bull case
A net-cash (net debt/EBITDA -0.72x) franchise with ROIC 24.9% and operating margin 26.1%, both up over the last year, no direction change flagged [Certain]. P/FCF 9.3x sits at 8% of its 5-year range, EV/EBITDA 7.5x at 27%, and below peers on every earnings multiple; FCF yield is 10.79% [Certain]. The reverse DCF prices -3.4% year-one revenue growth while Q3 organic revenue rose 7.6% with margin expansion [Likely]. The fall is a political discount with no earnings reaction in 10 sessions, so it is the overreaction the entry price was set to catch [Likely]. Shares are shrinking, a buyback of up to 190,000,000 shares and December distributions show cash returns continuing [Certain]. Scale and distribution density defend share [Likely]. Beta 0.20 makes it a diversifier [Certain].
## Decision
```json
{
 "ticker": "BVMF:ABEV3",
 "decision": "BUY",
 "position_type": "CORE",
 "conviction": 4,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "Nothing is falling: ROIC, operating margin and FCF margin are all higher than a year earlier on the rolling table [RA-T, IS-T, CF-T].",
  "moat": "narrow",
  "key_risk": "medium",
  "key_risk_text": "Brazil policy under the re-elected government (beverage excise, taxation of interest on capital, price pressure) cutting Brazil beer profits; this adverse country risk IS the key risk, since operations are intact and the price fall followed the 2026-10-26 runoff, not results. Medium: unverified officially and partly priced in a 30%-of-range P/E.",
  "veto": null
 },
 "thesis": "A net-cash, high-ROIC brewer with rising margins trades low in its own earnings-multiple ranges after a political, not operational, sell-off.",
 "rationale": "Scorecard conviction 4: high and rising returns, net cash, and earnings multiples low in their own ranges after a political sell-off that left results intact. Brazil policy risk keeps it at the standard size, set by Python. Cash is at the floor and every holding is at the buy bar, so it waits in the funding queue.",
 "price_at_decision": 14.84,
 "price_date": "2026-12-18",
 "research_note": "research/BVMF-ABEV3/2026-12-19.md",
 "triggers": [
  {
   "text": "TTM ROIC falls below 20%, well under every fiscal year shown since FY2021.",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 20
   }
  },
  {
   "text": "TTM operating margin falls below 22%, under the FY2022 low of 22.1%.",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 22
   }
  },
  {
   "text": "TTM FCF margin falls below 17%, under the FY2022 low of 17.7%.",
   "check": {
    "source": "statistics",
    "field": "fcfMargin",
    "op": "<",
    "value": 17
   }
  },
  {
   "text": "A company filing or release discloses a new Brazilian federal tax on beer or on interest on capital, or a price control, that management says reduces Brazil beer EBITDA or shareholder distributions."
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 19.29,
   "basis": "Fair-value bull 19.29 [IS,RA,ST]: the political discount fades and the DCF bull of 20.11 on rising FCF margin is approached."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 17.0,
   "basis": "Between the EV/EBITDA base 16.08 and the blended base 18.02 [RA,ST], back to the 17.00 pre-election high [HI] as Q3-style organic growth continues; set below the DCF base for unverified Brazil policy risk (macro overlay, context weight)."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 11.98,
   "basis": "EV/EBITDA bear 11.98 [RA,ST]: a beverage-tax or interest-on-capital change compresses the multiple toward its 5y low of 6.3x [RA]."
  }
 },
 "replaces": null,
 "replacement_reason": "Stopped only by cash: no holding is below the buy bar, and no conviction-4 holding is named since this idea is not shown to beat one by 15pp on both upside measures; the BUY waits in the funding queue.",
 "second_opinion": {
  "file": "research/BVMF-ABEV3/2026-12-19-evaluation-2.md",
  "conviction": 4
 }
}
```
