# Evaluation: NVR, Inc. (NVR) — 2026-12-25
## Bear case
The fall is earned, not an overreaction. Every rolling-12-month return line is falling: ROIC 48.9% -> 32.6%, operating margin 17.9% -> 14.9%, FCF margin 12.2% -> 8.7% [RA-T, IS-T, CF-T] [Certain]. The Q3 10-Q blames lower absorption, weaker price mix and higher lot and construction costs, with Mid Atlantic segment profit down 38% [company-reported] (https://www.sec.gov/Archives/edgar/data/906163/000090616326000104/nvr-20260930.htm) [Certain]. With the 10y at 5.02% and no cuts priced, incentives can keep squeezing margins (macro overlay, tilt toward bear) [Likely]. On falling earnings the stock is not cheap: P/E 13.4x is mid-range and in line with peers, base fair value 4,420.95 sits below the price, and the price implies 7.2% year-1 revenue growth while revenue shrinks [Likely]. Buybacks now exceed FCF, taking net cash to neutral [Likely]. No country risk: US-only.

## Bull case
NVR remains a high-return builder: TTM ROIC 32.6% and ROE 28.3% at a cyclical low, with net debt/EBITDA about zero and Altman Z 12.87 [RA, ST] [Certain]. The lot-option model keeps land risk off the balance sheet, so a downturn compresses margins without impairments [Likely]. The decline reads as cyclical (rates, absorption, incentives), not lost share or a broken model [Likely]. Shares are down 8.32% a year, and FCF yield is 6.37% [ST] [Certain]. If the 10y falls below ~4.6%, orders recover and the P/E returns toward its 14.8x median, giving the P/E method's 5,378.03 [Guessing].

## Decision
```json
{
  "ticker": "NVR",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A high-return, asset-light homebuilder in a rate-driven margin downturn whose price still sits above base fair value on falling earnings.",
  "rationale": "The dip follows real deterioration in margins and orders, not an overreaction; the price is above base fair value, below its 200-day average, and the macro tilt is toward bear. Quality and balance sheet are intact, so it stays watched, but nothing here is compelling.",
  "price_at_decision": 4857.21,
  "price_date": "2026-12-24",
  "research_note": "research/NVR/2026-12-25.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Q3 10-Q attributes the fall to lower sales absorption, weaker price mix and higher lot and construction costs in a high-rate market (https://www.sec.gov/Archives/edgar/data/906163/000090616326000104/nvr-20260930.htm); a cyclical trough with the balance sheet intact (net debt/EBITDA 0.01x [BS,IS], Altman Z 12.87 [ST]), not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Mortgage rates stay high (10y 5.02%, no cuts priced per the macro overlay) and incentives keep compressing margins, so earnings fall further and the mid-range P/E derates; the margin trend has fallen for a year with orders down in Q3.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 13% (structural margin loss, not a cyclical dip)", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 13}},
    {"text": "TTM ROIC falls below 25%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "New orders fall year on year for a second consecutive quarter in the 10-Q MD&A, with sales absorption down again"},
    {"text": "Net debt/EBITDA (ratios page) rises above 1.0x as buybacks outrun free cash flow"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 5378.03, "basis": "Rates ease and the P/E returns to its 5y median 14.8x [RA], the fact sheet's P/E-method base value 5,378.03; probability trimmed for the macro overlay's moderate tilt toward bear."},
    "base": {"probability": 0.45, "target_price_12m": 4420.95, "basis": "Margins stabilise near TTM 14.9% [IS-T] and the stock converges on the blended base fair value 4,420.95 (DCF 67% + P/E 33%)."},
    "bear": {"probability": 0.35, "target_price_12m": 3251.4, "basis": "10y holds above 5% (macro overlay bear, probability raised for its moderate tilt), incentives cut margins again and the stock falls to the bear fair value 3,251.40."}
  },
  "entry_price": 3757.81,
  "entry_basis": "valuation file: base 4,420.95 x 0.85",
  "replaces": null,
  "replacement_reason": null
}
```
