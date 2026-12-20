# Evaluation: Ambev S.A. (BVMF:ABEV3) — 2026-12-19
## Bear case
The price is falling for a political reason the numbers can't yet show. Shares slumped after Lula's runoff win on 2026-10-26 and sit -5.5% below the 200-day average, so the discount is a policy discount [Likely]. A new government could tax beverages, change interest-on-capital rules (a core channel of Ambev's payouts) or lean on pricing; any of these would cut the cash return that makes the stock cheap [Guessing]. Brazil beer volume grew only 0.5% in Q3, so growth is price/mix, which a squeezed consumer under a 13.75% Selic may not keep absorbing [Likely]. Argentina, a material exposure, saw Q3 volume fall on a soft consumer [Likely]. For a USD holder, a weaker BRL erodes returns, and the currency check was unavailable [Certain]. P/B 2.5x is in line with peers, so the market is not giving the franchise away [Certain].
## Bull case
A net-cash (-0.72x net debt/EBITDA), 24.9% ROIC franchise whose last twelve months are all improving: ROIC +1.3pp, operating margin 26.1%, FCF margin up 4.9pp to 27.7% [Certain]. Q3 organic revenue grew 7.6% with normalized EBITDA up 8.9% and share gains, so the fall since October is not operational [Likely]. Valuation is low against both history and peers: P/FCF 9.3x sits at 8% of its 5y range, EV/EBITDA 7.5x vs peers 10.2x, a 10.79% FCF yield [Certain]. The reverse DCF prices -3.4% year-one revenue growth, inconsistent with current results [Likely]. Capital returns are concrete: a 190,000,000-share buyback and interest on capital plus dividends payable 2026-12-30, funded from net cash [Likely]. Scale and route-to-market density in Brazil are hard to replicate [Likely]. Beta 0.20 diversifies the book [Certain].
## Decision
```json
{
  "ticker": "BVMF:ABEV3",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling: rolling ROIC +1.3pp, operating margin +0.6pp and FCF margin +4.9pp over twelve months [RA-T, IS-T, CF-T]; no direction change flagged.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A post-election Brazilian policy move (a beverage tax, curbs on interest on capital, or pricing pressure) cutting margins and cash returns. This country risk IS the key risk: the overlay finds the Selic flat at 13.75% and the BRL and politics unverified, so it is not confirmed adverse, but the share fall since 2026-10-26 is its pricing. Medium: no decree is confirmed and net cash cushions it.",
    "veto": null
  },
  "thesis": "A net-cash, 25%-ROIC Latin American brewer with improving rolling margins and cash conversion trades low in its own multiple ranges and below peers because of a Brazil political discount its results do not show.",
  "rationale": "Quality is high and rising, the balance sheet is net cash, and multiples sit low in their 5y ranges and below peers with a reverse DCF pricing revenue decline. The key risk is Brazilian policy, unconfirmed so far. Standard conviction-4 size set by Python; cash near the floor, so it waits in the funding queue rather than displacing a conviction-4 holding.",
  "price_at_decision": 14.84,
  "price_date": "2026-12-18",
  "research_note": "research/BVMF-ABEV3/2026-12-19.md",
  "triggers": [
    {"text": "TTM ROIC falls below 20%, well under the five-year range of 23.5% to 26.9%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 22%, reversing the rise from 22.1% in FY2022 to 26.1%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 22}},
    {"text": "TTM FCF margin falls below 18%, under the FY2022 low of 17.7% area, showing cash conversion breaking.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}},
    {"text": "A Brazilian federal law or decree raises beverage excise or abolishes interest-on-capital deductibility, as disclosed in an Ambev filing or release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 19.0, "basis": "EV/EBITDA rerates toward its 5y median 8.7x [RA] as rolling margins keep rising [IS-T], close to the mechanical bull fair value 19.29 [valuation]."},
    "base": {"probability": 0.5, "target_price_12m": 17.5, "basis": "Results continue per Q3 (revenue +7.6%, transcript) and P/E moves toward its 5y median 14.9x [RA] on growing earnings, a little below the mechanical base 18.02 given the unresolved Brazil policy discount."},
    "bear": {"probability": 0.25, "target_price_12m": 12.0, "basis": "A Brazilian tax or payout-rule change cuts earnings and P/E falls toward its 5y low 12.8x [RA], near the mechanical bear 11.33 (overlay country_risk, macro context only)."}
  },
  "replaces": null,
  "replacement_reason": "Cash is near the floor but every holding is at conviction 4 and this idea does not clearly beat one by 15pp on both upside measures; the BUY waits in the funding queue."
}
```
