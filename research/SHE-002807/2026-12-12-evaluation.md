# Evaluation: Jiangsu Jiangyin Rural Commercial Bank (SHE:002807) — 2026-12-12
## Bear case
Returns are mediocre and stalled: ROE 10.3% TTM against 13.2% at the FY2023 peak, flat over five years [RA] [Certain]. Net margin has slipped from 62.5% to 56.6% [IS] [Certain], consistent with Chinese net interest margin compression [Likely]. The fact sheet shows no capital adequacy, NPL or provisioning data, so asset quality, the variable that decides a rural bank's value, is invisible [Certain]. The FCF margin direction change (falling over five fiscal years, rising to 308.9% TTM) is deposit and loan flow noise, not earnings power, so it neither helps nor threatens the thesis [Likely]. P/B 0.6x and P/E 5.5x sit mid-range of their own history [RA] [Certain]: no discount, and the mechanical fair value is flagged unreliable. The only valuation support is a mild trend above the 200-day average; if earnings slip, that fades and the shares de-rate toward 0.5x book [Likely]. A single county-level franchise has no evident moat [Guessing].
## Bull case
The stock trades at 5.5x earnings, 10% below the peer median of 6.2x, at 0.6x book for a bank still earning a ~10% ROE [RA] [Certain]. Shares outstanding fell 3.00% YoY, a modest capital return [ST] [Certain]. Beta of 0.13 makes it a low-correlation holding [ST] [Certain]. The price sits above its 200-day average (+4.2%) with relative strength of +9.4pp versus SPY over three months [HI] [Certain]. The reverse DCF implies -13.2% year-1 revenue growth, a pessimistic bar for a bank with flat ROE [Likely]. If NIM stabilises, a re-rating toward the 5y P/E max of 6.6x is plausible [Guessing].
## Decision
```json
{
  "ticker": "SHE:002807",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A cheap-looking but mid-range-valued rural Chinese bank with flat ~10% ROE, easing net margin and no visible asset-quality data: no edge.",
  "rationale": "Valuation is in line with its own five-year history and only modestly below peers; the fair value is flagged unreliable. Returns are flat, net margin is easing and credit quality cannot be checked on the fact sheet. No moat. Scorecard conviction 2, so AVOID.",
  "price_at_decision": 4.29,
  "price_date": "2026-12-11",
  "research_note": "research/SHE-002807/2026-12-12.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROE is flat over five years (10.1% FY2021 to 10.3% TTM) [RA]; the FCF margin swings are balance-sheet flows for a bank, not an earnings trend.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "Regional credit quality and net interest margin compression in China, which the fact sheet cannot show (no NPL or capital data), plus a de-rating if earnings slip. Country risk is part of the key risk, but the overlay found no confirmed adverse change, so it is rated medium.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 8%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net margin (TTM) falls below 50%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 50}},
    {"text": "Shares outstanding rise more than 5% YoY (dilution or recapitalisation)", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 5.1, "basis": "P/E re-rates toward its 5y max of 6.6x [RA] on stable TTM earnings if NIM stabilises; still below the unreliable P/B+ROE base of 7.05."},
    "base": {"probability": 0.55, "target_price_12m": 4.4, "basis": "P/E stays near its 5y median of 5.3x and P/B at 0.6x [RA] with ROE flat around 10.3%; well below the mechanical base of 7.72 because that value is flagged unreliable and the stock has traded in a narrow P/B band for five years."},
    "bear": {"probability": 0.25, "target_price_12m": 3.65, "basis": "Net margin keeps sliding from 62.5% toward the low 50s [IS] and P/B falls to its 5y low of 0.5x [RA], back to the 52-week low of 3.65 [HI]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
