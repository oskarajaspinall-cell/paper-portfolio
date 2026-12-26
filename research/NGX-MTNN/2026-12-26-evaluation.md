# Evaluation: MTN Nigeria Communications PLC (NGX:MTNN) — 2026-12-26
## Bear case
Every return is earned in naira, and the last devaluation cycle turned net margin negative in FY2023 (-5.4%) and FY2024 (-11.9%) while operating margin fell to 22.8% [Certain]. The current peak (ROIC 59.8%, operating margin 43.2%) may be the best part of the cycle, not a new level [Likely]. The macro overlay could not verify the naira, the CBN rate path or any NCC tariff or tax action, so the key country risk is unchecked rather than benign [Certain]. The stock is in a downtrend: 7.5% below its 200-day average, -12.7% over 3 months and -9.2pp behind SPY [Certain]. The mechanical fair value is flagged unreliable (methods disagree 9.1x), so the apparent discount is not evidence [Certain]. Near-zero equity makes ROE and P/B unusable, and institutional ownership is 0.1%, a liquidity and governance-visibility concern [Likely].

## Bull case
This is Nigeria's largest mobile operator in a licensed oligopoly, with scale and spectrum as the moat [Likely]. Every rolling-12-month metric is rising: ROIC +10.2pp, operating margin +6.7pp, FCF margin +11.3pp to 32.0% [Certain]. Q3 service revenue growth accelerated, led by data demand and subscriber gains [Likely] (https://stockanalysis.com/quote/ngx/MTNN/transcripts/717814-q3-2026/). Net debt/EBITDA has fallen from 2.76x to 0.68x, cutting the foreign-currency debt sensitivity that caused the FY2023-24 losses [Certain]. Valuation is undemanding: P/E 10.2x sits at 16% of its 5y range, EV/EBITDA 5.3x is below its 5y minimum and FCF yield is 12.47% [Certain]. The reverse DCF implies revenue falling 10% in year 1, which contradicts accelerating service revenue [Likely]. Piotroski F 7 and Altman Z 4.05 confirm a sound balance sheet [Certain].

## Decision
```json
{
  "ticker": "NGX:MTNN",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-return, deleveraged Nigerian mobile leader at a low multiple, but its returns are hostage to an unverified naira and regulatory backdrop and the stock is in a downtrend.",
  "rationale": "Quality, direction and balance sheet score fully, but the scorecard lands at conviction 3: a narrow moat and a high, unverified naira and regulatory risk offset a modest discount, and the stock is below its 200-day average. Below the buy bar, so AVOID; cash is acceptable.",
  "price_at_decision": 746.00,
  "price_date": "2026-12-24",
  "research_note": "research/NGX-MTNN/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds ROIC, operating margin and FCF margin all rising over the last year (RA-T, IS-T, CF-T); nothing is falling.",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "A renewed naira devaluation or a Nigerian regulatory action (tariff, tax, licence) that compresses naira margins, as in FY2023-24 when net margin went negative. The macro overlay's country risk is unverified rather than shown adverse; it is the key risk regardless, because the whole business is Nigerian and the last cycle proved the earnings sensitivity.",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 30%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "ROIC (TTM) falls below 30%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "Net debt/EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FCF margin (TTM) falls below 15%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 1050, "basis": "Rising TTM ROIC and FCF margin [RA-T, CF-T] carry earnings higher and P/E re-rates to its 5y max 13.4x [RA]; below the unreliable DCF-led bull fair value, which is weighted lightly."},
    "base": {"probability": 0.5, "target_price_12m": 900, "basis": "P/E returns towards its 5y median 12.4x [RA] on TTM earnings as the reverse DCF's -10.0% growth proves too bleak; well below the unreliable blended base, which a 9.1x method gap discredits."},
    "bear": {"probability": 0.25, "target_price_12m": 600, "basis": "A repeat of the FY2023-24 naira shock (net margin -5.4% / -11.9% [IS]) cuts earnings and the multiple sits near its 5y min 9.6x [RA], back towards the 52-week low of 503.00 [HI]."}
  },
  "entry_price": 700,
  "entry_basis": "P/E back near its 5y low of 9.6x [RA] on TTM earnings; the base fair value is flagged unreliable, so its margin-of-safety level (above the price) is not used.",
  "replaces": null,
  "replacement_reason": null
}
```
