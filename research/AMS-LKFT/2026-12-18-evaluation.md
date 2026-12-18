# Evaluation: Lakefront Biotherapeutics (AMS:LKFT) — 2026-12-18
## Bear case
The reported quality is an accounting artefact: TTM ROIC 28.0% and operating margin 63.6% come from collaboration income, while FCF margin is -21.7% and FCF yield -10.42% [Certain]. FY2024 ROIC was -4.8%, so returns have no history of persistence [Certain]. ROIC already sits 4.6pp below its 2-year high of 32.6%, the first sign the collaboration-income tailwind is fading [Likely]. There is no product franchise and no durable moat; value hinges on gamgertamig, whose registrational studies only start in 2027, a binary outcome beyond our horizon [Likely]. The fall after the ASH poster shows the market expected more from the data than it got; we could not verify the data on an allowlisted domain [Guessing]. P/E 2.6x is not cheap on non-recurring earnings [Likely]. Buybacks barely offset issuance (shares +0.53% YoY) [Certain]. No fair value is computable [Certain].

## Bull case
The market prices the company near book: P/B 0.6x at the bottom of its 5y range against a peer median of 4.2x, with net cash (net debt/EBITDA -3.51x) and Altman Z 18.57 [Certain]. Management cites a large cash pile and Gilead cost-sharing, so the pipeline is close to a free option [Likely]. The ASH update described high response rates in ITP and AIHA with mainly Grade 1 CRS, i.e. the fall looks like sell-the-news after the run to 36.48, not a safety or regulatory break [Likely]. A second EUR 50M buyback supports the shares [Likely]. The price remains 14.6% above its 200-day average with RSI 44.8, so the uptrend is intact [Certain]. Beta -0.04 means returns are idiosyncratic [Certain].

## Decision
```json
{
  "ticker": "AMS:LKFT",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cash-rich, pre-commercial biotech trading near book whose reported profits are non-recurring collaboration income; the post-ASH fall does not create a quality business at a discount.",
  "rationale": "The dip looks like sell-the-news rather than a thesis break, but the obstacle was never price: earnings are one-off collaboration income, cash flow is negative, there is no moat and the value rests on a 2027 binary trial. No fair value is computable. Good optionality, not a high-conviction core holding.",
  "price_at_decision": 30.20,
  "price_date": "2026-12-17",
  "research_note": "research/AMS-LKFT/2026-12-18.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Over the last year ROIC, operating margin and FCF margin all rose (RA-T, IS-T, CF-T); ROIC sits 4.6pp below its 2-year high of 32.6%, which reflects lumpy collaboration income rather than a structural decline.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Collaboration income proves one-off and the gamgertamig programme disappoints in registrational studies, leaving a cash-burning biotech whose book value erodes. Country risk is not relevant: the macro overlay finds no adverse country risk for this EUR reporter.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 20%, showing collaboration income was one-off.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin worsens below -50%, i.e. cash burn accelerates.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": -50}},
    {"text": "Shares change YoY exceeds 3%: dilution outruns the buybacks.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}},
    {"text": "Gamgertamig registrational studies in ITP or wAIHA start in 2027 as planned with durable responses confirmed in a company release (would raise conviction); a delay or safety signal confirms the AVOID."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 45.30, "basis": "P/B re-rates to its 5y median 0.9x [RA] as gamgertamig registrational studies start on the ASH data (Bull case)."},
    "base": {"probability": 0.5, "target_price_12m": 30.00, "basis": "P/B stays near its 5y-low 0.6x [RA] while cash burn (FCF margin -21.7% [CF]) offsets the buyback; no fair value is computable, so this is a book-value anchor."},
    "bear": {"probability": 0.3, "target_price_12m": 22.32, "basis": "Collaboration income does not recur and clinical sentiment sours, taking the price back to its 52-week low 22.32 [HI], below the 5y-min P/B (Bear case)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: earnings are non-recurring collaboration income, FCF is negative, there is no moat and no fair value is computable; a lower price would not change the decision until the clinical programme or recurring revenue is proven.",
  "replaces": null,
  "replacement_reason": null
}
```
