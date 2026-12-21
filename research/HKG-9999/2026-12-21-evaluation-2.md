# Evaluation: NetEase, Inc. (HKG:9999) — 2026-12-21
## Bear case
The market is not pricing current results; it is pricing what comes next. A games franchise is hit-driven: the moat is studio talent and franchises, not contracts, and a pipeline miss can take margins back towards the FY2021-22 levels quickly [Likely]. TTM ROIC fell from 144.6% to 33.7% and sits 203.5pp below its 2-year high; FCF margin is 3.3pp below its 2-year high [Certain]. China is the home market and PRC game regulation (approvals, monetisation limits) or a VIE action is a real, unpriced-by-model tail risk; the macro overlay could not verify the currency, policy-rate or regulatory picture [Certain]. Insiders own 45.31%, so minorities depend on a controlling holder [Certain]. The price is 11.1% below its 200-day average with a 12-month change of -21.0%: no trend support [Certain]. Buybacks only offset awards (shares +0.39%) [Likely].

## Bull case
This is a net-cash (net debt/EBITDA -3.84x), 68.2% gross-margin, 36.6% operating-margin business whose operating margin is at its 2-year high and up 5.0pp in the last year [Certain]. The ROIC collapse is a denominator effect of a cash-heavy, shrinking invested-capital base: ROCE rose to 23.2% and ROE is 19.4% over the same period, so profitability did not fall [Likely]. FCF margin of 41.7% is flat year on year, with FCF at 149.9% of net income [Certain]. At 6.5x EV/EBITDA and 9.4x P/FCF it trades below its own 5-year minimums, at a 10.66% FCF yield, and the reverse DCF implies revenue shrinking 8.4% in year 1, which rising margins do not support [Certain]. The base fair value of 217.04 already carries the 3.5% China premium [Certain]. Dividends and repurchases continue [Certain].

## Decision
```json
{
  "ticker": "HKG:9999",
  "decision": "ADD",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A net-cash games franchise with operating margin at a 2-year high and a 41.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF while the price implies shrinking revenue.",
  "rationale": "Quality and cash generation are intact; the ROIC fall is a capital-base effect, not lower profitability. The discount to own history is deep. China game regulation is the key risk, already carried in the country premium. Scorecard allows an ADD; Python sizes any top-up to the target.",
  "price_at_decision": 166.00,
  "price_date": "2026-12-18",
  "research_note": "research/HKG-9999/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling (144.6% to 33.7% TTM, RA-T) while ROCE rose 1.7pp to 23.2%, operating margin rose 5.0pp to 36.6% (IS-T) and FCF margin is flat at 41.7% (CF-T): a shrinking invested-capital denominator on a cash-heavy balance sheet, not lost profitability (note section 2).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A PRC regulation restricting game monetisation or approvals, or a VIE action, that breaks margins. The overlay's China check is unverified rather than adverse (no confirmed currency slide, rate move or regulator action); it is the key risk, but the 3.5% country premium is already in fair value and no new event is confirmed. A second risk is a pipeline miss in a hit-driven business.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below the FY2024 level of 28.1%, reversing the five-year expansion.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 28.1}},
    {"text": "TTM FCF margin falls below the FY2024 level of 36.5%, showing cash generation is weakening.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 36.5}},
    {"text": "TTM gross margin falls below the FY2024 level of 62.5%, showing game mix or monetisation deteriorating.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 62.5}},
    {"text": "A new PRC regulation materially restricts game monetisation, or a VIE-related action forces deconsolidation, as disclosed in a company filing or release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 243.61, "basis": "Margins hold at the 2-year high and the market stops pricing shrinking revenue, reaching the mechanical bull fair value of 243.61 (DCF bull 248.08) [IS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 217.04, "basis": "Cash generation stays near the 41.7% FCF margin [CF-T] and the price converges on the base fair value of 217.04, which already includes the 3.5% China premium (fact sheet Fair value)."},
    "bear": {"probability": 0.25, "target_price_12m": 146.28, "basis": "A regulatory or hit-cycle scare (Bear case) holds multiples below their 5-year minimums and the price slips to the mechanical bear fair value of 146.28, near the 52-week low of 150.30 [HI]."}
  },
  "replaces": null,
  "replacement_reason": null
}
```
