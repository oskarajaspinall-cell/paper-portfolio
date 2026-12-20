# Evaluation: Columbia Banking System (COLB) — 2026-12-20
## Bear case
The fall is unexplained, and that is the problem: from the 32.14 swing high to a 24.80 low with no company news, which may mean the market sees what filings don't [Guessing]. Loans shrank 861 million since December 2025 and growth is guided subdued into H1 2027 [company-reported]; a shrinking book caps earnings [Likely]. The MD&A newly flags stablecoin and deposit-attrition risk, which would hit the deposit franchise that is the only moat [Likely]. ROE fell from 15.4% (FY2021) to 11.2% TTM; Piotroski F is 4 [Certain]. Shares rose 33.02% YoY from the Pacific Premier issuance, so per-share gains are diluted [Certain]. The FCF margin jump to 52.5% is bank cash-flow noise, not a quality signal [Likely]. The fair value is flagged unreliable (2.6x method spread) and the dividend model gives only 24.01 [Certain]. The price is below its 200-day average, so there is no trend support [Certain].
## Bull case
Q3 beat, NIM rose to 4.11% from 3.93% on cheaper customer deposits [company-reported], integration is complete and the dividend was raised 3% [Certain]. ROE recovered to 11.2% TTM from 8.5% in FY2025: the 5-year fall is the 2023 rate shock plus merger costs, now reversing [Likely]. P/E 8.9x sits below its 5-year minimum of 9.9x and P/B 1.0x below its 5-year minimum of 1.1x [Certain]; the P/B + ROE method alone gives 31.82 base [Certain]. The reverse DCF implies -11.1% year-1 revenue growth, too pessimistic for a bank growing NIM with buybacks [Likely]. Beta is 0.69 and the overlay finds no macro cause, so a stock-specific overreaction is plausible [Guessing].
## Decision
```json
{
  "ticker": "COLB",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A western regional bank at book value with recovering ROE and NIM, but a shrinking loan book and an unexplained sell-off leave the discount without a catalyst.",
  "rationale": "Cheap on own history and P/B + ROE, but quality is only mid-tier (ROE 11.2%), loans are shrinking and the fall has no identified cause. Scorecard sets the conviction; below the buy bar, so AVOID.",
  "price_at_decision": 25.51,
  "price_date": "2026-12-18",
  "research_note": "research/COLB/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years. For context, ROE fell from 15.4% (FY2021) to 8.5% (FY2025) on the rate shock and Pacific Premier merger costs and is back to 11.2% TTM; Q3 NIM rose to 4.11% and integration is complete [company-reported] (https://www.sec.gov/Archives/edgar/data/887343/000088734326000188/colb-20260930.htm).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Deposit attrition (newly flagged stablecoin risk in the MD&A) plus loan runoff compressing NIM and earnings; the unexplained fall may be pricing it. Macro weight is context; no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE TTM falls below 8%", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net (profit) margin TTM falls below 22%", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 22}},
    {"text": "Tax-equivalent net interest margin (10-Q MD&A) falls below 3.8%"},
    {"text": "Total loans and leases (10-Q) fall below $44bn"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 40.97, "basis": "ROE recovery and NIM gains re-rate the stock to the P/B + ROE bull value 40.97 [IS,BS,RA], below the unreliable blended bull because the FCFE DCF is distorted by bank cash flow."},
    "base": {"probability": 0.5, "target_price_12m": 31.82, "basis": "P/B + ROE base 31.82 (the best-suited method) with ROE held near 11.2% TTM [RA]; the blended 41.92 is flagged unreliable (2.6x method spread)."},
    "bear": {"probability": 0.25, "target_price_12m": 23.64, "basis": "Loan runoff and deposit attrition hold ROE down and P/B stays near the 0.9x peer median: P/B + ROE bear 23.64 [RA], close to the dividend discount value 24.01."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the valuation points are near their cap already, and mid-tier quality (ROE 11.2%), a narrow moat and the deposit-attrition risk keep the score below 4 at any price."
}
```
