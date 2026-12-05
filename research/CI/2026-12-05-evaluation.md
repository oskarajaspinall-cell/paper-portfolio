# Evaluation: The Cigna Group (CI) — 2026-12-05
## Bear case
CI is a low-margin intermediary whose economics sit in the political crosshairs [Likely]. Gross margin has slid from 13.2% to 9.1% and FCF margin is down 2.8pp over three years as mix shifts to pass-through pharmacy revenue [Certain]. Management itself flagged 2027 rebate and GLP-1 headwinds, specialty launch timing and the ACA exit on the Q3 call [Likely]. ROIC is 2.1pp below its 2-year high of 14.7%, so the peak may be behind it [Certain]. A legislated rebate ban or a major PBM client loss would hit Evernorth directly; the reverse DCF already implies -3.5% year-1 revenue growth, so the market prices exactly that squeeze [Likely]. The DCF range is very wide (bear 261.67 to bull 824.44), so the base fair value is fragile [Certain]. The 2026-11-18 CMS selloff shows sector sentiment can drag CI regardless of its limited Medicare exposure [Likely].
## Bull case
The price sits below its own 5-year minimum P/E (12.1x vs 12.3x) and EV/EBITDA (7.5x vs 8.4x), with an 11.46% FCF yield [Certain]. ROIC (12.6%) and ROCE (10.7%) are up on a year ago, so the ROIC dip from its 2-year high is a pullback, not a break [Likely]. Net debt/EBITDA fell from 2.84x to 1.87x and the share count is down 2.66%, so cash goes to holders [Certain]. Q3 2026 raised full-year EPS guidance, and management targets specialty-led long-term growth [Likely]. FCF conversion of 138% of net income shows earnings are cash-backed [Certain]. The Medicare Advantage audit rule that hit UNH and HUM touches CI little after its Medicare sale [Guessing]. Mechanical base fair value is 409.87, well above the price [Certain].
## Decision
```json
{
  "ticker": "CI",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Python flags the 3-year FCF margin fall (-2.8pp, CF-T/IS-T). It tracks the gross-margin slide from 13.2% to 9.1% as mix shifts to low-margin pharmacy revenue [IS], while ROIC (+0.8pp) and ROCE (+1.0pp) rose over the last year [RA-T], FCF margin was flat over the last 12 months, and FCF conversion is 138% [CF,IS]; Q3 2026 raised full-year guidance (https://stockanalysis.com/stocks/ci/transcripts/719833-q3-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "PBM rebate reform or a major client loss cutting Evernorth earnings; management already flagged 2027 rebate and GLP-1 headwinds (https://stockanalysis.com/stocks/ci/transcripts/719833-q3-2026/). Plausible but partly priced, with the reverse DCF implying -3.5% year-1 revenue growth. Country risk is not adverse: US-only USD reporter (macro overlay).",
    "veto": null
  },
  "thesis": "A deleveraging PBM and employer-health franchise with ROIC of 12.6% and an 11.46% FCF yield trades below its own 5-year minimum P/E and EV/EBITDA, pricing a revenue decline that raised 2026 guidance does not show.",
  "rationale": "Cheap on its own history and cash-generative, with leverage falling and buybacks, but low margins, a 3-year FCF-margin decline and 2027 rebate and GLP-1 headwinds keep it below the buy bar. Hold at the conviction-3 size; no new evidence since the 2026-11-23 HOLD.",
  "price_at_decision": 273.82,
  "price_date": "2026-12-04",
  "research_note": "research/CI/2026-12-05.md",
  "triggers": [
    {"text": "Operating margin (TTM) falls below 3.0%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 3.0}},
    {"text": "ROIC (TTM) falls below 10%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "A reported loss of a major PBM client, or a legislated PBM rebate ban that the company says will cut Evernorth earnings, per the Q4 2026 10-K or an 8-K."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 342.42, "basis": "FY26 guidance is delivered and P/E re-rates toward its 5y median 15.1x [RA]; target is the P/E method base 342.42, below the DCF-led blend because the DCF range is very wide (bull 824.44)."},
    "base": {"probability": 0.5, "target_price_12m": 300.0, "basis": "The 2027 rebate and GLP-1 headwinds flagged on the Q3 call (https://stockanalysis.com/stocks/ci/transcripts/719833-q3-2026/) cap the re-rating, so the price sits between the P/E bear 279.67 and base 342.42 rather than the 409.87 blended base [RA]."},
    "bear": {"probability": 0.3, "target_price_12m": 240.0, "basis": "PBM rebate reform or CMS policy (https://www.tipranks.com/news/healthcare-stocks-unitedhealth-unh-humana-hum-cigna-ci-and-others-fall-on-proposed-crush-rule) cuts profit on a 3.8% operating margin [IS], below the mechanical bear 261.67 since the 5y P/E minimum 12.3x [RA] gives no floor under lower earnings."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: even maximum valuation points leave the scorecard total below the buy threshold, held back by quality level, balance sheet, moat and PBM policy risk [RA], so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
