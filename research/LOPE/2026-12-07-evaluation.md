# Evaluation: Grand Canyon Education, Inc. (LOPE) — 2026-12-07
## Bear case
LOPE is a single-customer business: GCU was 89.1% of service revenue [company-reported] (https://www.sec.gov/Archives/edgar/data/1434588/000110465926122668/lope-20260930x10q.htm) [Certain]. An unresolved government probe put the CFO on leave in August; its scope is unverified, and anything touching GCU's Title IV eligibility or the MSA would impair the whole cash flow, not a segment [Likely]. Unit economics are slipping: Q3 enrollments rose 5.2% but service revenue only 2.4%, new enrollments were flat and ground enrollments fell 4.1% [company-reported] [Likely]. The Direction change line shows TTM ROIC 7.1pp below its 2-year high of 48.0%, consistent with the Amended MSA's narrower fee base; operating margin is flat [Likely]. Net cash is thin (-0.14x), and short interest of 10.34% is rising [Certain]. The stock is below its 50- and 200-day averages and trails SPY by 34.0pp: the market may be pricing a probe outcome we cannot see [Guessing].
## Bull case
The price assumes shrinkage: the reverse DCF implies -3.7% year-1 revenue growth while partner enrollments grow and management outlines total enrollment growth above 7% (https://stockanalysis.com/stocks/lope/transcripts/720245-q3-2026/) [Likely]. P/E 11.7x, EV/EBITDA 7.7x and P/FCF 10.6x all sit below their 5-year minimums, with a 9.31% FCF yield [Certain]. Quality is intact: ROIC 40.9% (up 2.3pp in a year), ROCE 40.1%, FCF conversion 105.5%, Piotroski 6, Altman Z 17.50 [Certain]. The 15-year Amended MSA has no termination for convenience [company-reported], locking in the cash stream [Likely]. Buybacks cut shares 6.10% in a year, compounding per-share value at a low multiple [Certain]. The CFO's reinstatement on 7 December (https://www.tipranks.com/news/the-fly/grand-canyon-cfo-bachus-reinstated-thefly-news) suggests the probe's internal review did not find against him [Guessing]. Base fair value is 162.94 [Certain].
## Decision
```json
{
 "ticker": "LOPE",
 "decision": "AVOID",
 "position_type": "CORE",
 "conviction": 3,
 "scorecard": {
  "decline_cause": "none",
  "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC is +2.3pp year on year, operating margin flat (-0.1pp), FCF margin +0.9pp [RA-T, IS-T, CF-T]. ROIC sits 7.1pp below its 2-year high, which coincides with the Amended MSA effective 1 July 2026 narrowing the fee base [company-reported] (https://www.sec.gov/Archives/edgar/data/1434588/000110465926122668/lope-20260930x10q.htm), a contractual reset with enrollments still growing.",
  "moat": "narrow",
  "key_risk": "high",
  "key_risk_text": "An unresolved government probe (CFO placed on leave 2026-08-24, reinstated 2026-12-07; scope unverified) against a business with 89.1% of service revenue from one partner, GCU: an adverse finding on GCU's Title IV eligibility or the MSA would hit nearly all cash flow. Macro overlay is context only; no adverse country risk (US, 0.0% premium).",
  "veto": null
 },
 "thesis": "A 40%-ROIC, net-cash education services business priced below its 5-year multiple lows, implying revenue shrinkage while enrollments grow, with a 15-year contractual MSA locking in cash flow if the government probe resolves benignly.",
 "rationale": "Scorecard gives conviction 4 despite the maximum key-risk penalty: top quality, net cash and a deep discount to both own history and base fair value. Cash sits near the 1.5% floor, so it is funded by selling JKHY; Python sizes it. [Second opinion: conviction 3; a  BUY needs both evaluations at 4+.]",
 "price_at_decision": 112.79,
 "price_date": "2026-12-04",
 "research_note": "research/LOPE/2026-12-07.md",
 "triggers": [
  {
   "text": "TTM ROIC falls below 30% (ratios page)",
   "check": {
    "source": "statistics",
    "field": "roic",
    "op": "<",
    "value": 30
   }
  },
  {
   "text": "TTM operating margin falls below 24%",
   "check": {
    "source": "statistics",
    "field": "operatingMargin",
    "op": "<",
    "value": 24
   }
  },
  {
   "text": "GCU enrollments turn negative year on year in a 10-Q, or GCU's share of service revenue falls below 85%"
  },
  {
   "text": "An 8-K or 10-Q discloses a government action threatening GCU's Title IV eligibility or the MSA"
  }
 ],
 "scenarios": {
  "bull": {
   "probability": 0.25,
   "target_price_12m": 175,
   "basis": "Probe closes without action and multiples revert toward the 5y lows (P/E 13.0x, EV/EBITDA 11.1x [RA]), between the base 162.94 and bull 181.58 fair values in the valuation file."
  },
  "base": {
   "probability": 0.5,
   "target_price_12m": 140,
   "basis": "Enrollment growth continues but revenue per enrollment stays squeezed (Q3 enrollments +5.2% vs revenue +2.4% [company-reported]) and the probe lingers, so only a partial re-rating toward the base fair value 162.94, held back by the overhang."
  },
  "bear": {
   "probability": 0.25,
   "target_price_12m": 75,
   "basis": "The probe escalates into an action touching GCU (89.1% of service revenue [company-reported]), close to the valuation file's bear fair value 72.74 where the DCF bear case is 33.88."
  }
 },
 "replaces": "JKHY",
 "replacement_reason": "Cash is near the 1.5% floor, so a full-size buy needs funding. JKHY is held at conviction 3 with a price that already implies growth above its own framework; LOPE scores 4 with similar returns quality but a price implying revenue decline.",
 "second_opinion": {
  "file": "research/LOPE/2026-12-07-evaluation-2.md",
  "conviction": 3
 },
 "entry_price": null,
 "entry_basis": "Second opinion at conviction 3: no entry price set."
}
```
