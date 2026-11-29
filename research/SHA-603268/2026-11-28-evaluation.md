# Evaluation: Guangdong Songfa Ceramics Co.,Ltd. (SHA:603268) — 2026-11-28
## Bear case
Profits are not cash. TTM net margin is 16.9% but FCF margin is -25.3% and FCF/NI -149.8% [CF,IS] [Certain]; FCF has been negative in every one of the last five fiscal years [CF] [Certain]. Share count rose 14.89% YoY and Altman Z is 1.66 [ST] [Certain], so growth is being funded by dilution and balance-sheet strain. The turn is two years old after four loss years [RA] [Likely]. The Direction-change lines are artefacts of a near-zero base (ROIC 2-year high 276.9%, ROCE 18332.9% on 2025-03-31) [RA-T] [Certain], but they and the ceramics profile against 22.3% operating margin raise a data conflict the note could not resolve [Guessing]. Valuation: P/E 28.4x sits at the 75% position of its 5y range and +47% vs peers; base fair value 120.96 CNY is -32.0% vs the price, bull barely above it [Certain]. After a +154.0% year, slower growth risks a hard de-rating [Likely].
## Bull case
The operating turn is real on reported figures: operating margin went from -40.2% (FY2023) to 22.3% TTM and is still rising over the last 12 months (+5.3pp), ROIC 31.1% TTM [IS-T,RA-T] [Certain]. FCF margin improved sharply over 12 months, from -81.2% to -25.3% [CF-T] [Certain], consistent with heavy investment rolling off. Net debt/EBITDA fell from 10.19x (FY2024) to 1.41x [BS,IS] [Certain]. The trend is strong: price is 16.8% above its 200-day average, 50-day 19.9% above the 200-day, and the stock beat SPY by +146.8pp over 12 months [HI,ST] [Certain]. If cash conversion catches up with earnings, the multiple could hold at its 5y range [Guessing].
## Decision
```json
{
  "ticker": "SHA:603268",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "FCF margin is falling on the 5-year fiscal view but improved over the last 12 months from -81.2% to -25.3% [CF-T], with net debt/EBITDA down from 10.19x to 1.41x [BS,IS]: consistent with an investment phase rolling off, though the use of the cash is unverified.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Earnings that do not convert to cash (FCF/NI -149.8%) plus dilution (shares +14.89% YoY) after a +154.0% run: if the margin turn stalls, the extended multiple de-rates toward the 120.96 CNY base fair value.",
    "veto": {"code": "data_conflict", "reason": "The company profile (ceramic tableware) does not fit the reported margins and scale, and the trailing ROIC/ROCE history shows implausible spikes (276.9%, 18332.9%); the note could not verify the business mix from a primary filing."}
  },
  "thesis": "A sharp, two-year-old margin turn that is not yet backed by cash, priced near its mechanical bull fair value after a +154.0% year.",
  "rationale": "Reported profitability is strong but FCF is deeply negative, shares are being diluted, no moat is evidenced and the business profile conflicts with the numbers. The price sits near the bull fair value. Not a good business that is demonstrably working in cash terms; AVOID.",
  "price_at_decision": 177.95,
  "price_date": "2026-11-27",
  "research_note": "research/SHA-603268/2026-11-28.md",
  "triggers": [
    {"text": "TTM FCF margin turns positive and above 5% (cash conversion catches up with earnings).", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 5}},
    {"text": "A primary filing confirms the business and segment mix that produces the reported margins, resolving the data conflict."},
    {"text": "Share count growth stops: shares change YoY below 2%.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": "<", "value": 2}}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 180.69, "basis": "Margins hold and FCF turns, EV/EBITDA stays near the top of its 5y range: the mechanical bull fair value 180.69 CNY [IS,BS,CF,RA]."},
    "base": {"probability": 0.45, "target_price_12m": 120.96, "basis": "EV/EBITDA reverts toward its 5y median 15.2x [RA] as negative FCF and dilution weigh: the mechanical base fair value 120.96 CNY."},
    "bear": {"probability": 0.35, "target_price_12m": 61.22, "basis": "The margin turn stalls after four loss years and the multiple de-rates to the low end of its range: mechanical bear fair value 61.22 CNY [RA,IS]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: negative cash conversion, dilution and an unresolved data conflict on the business mix would keep this an AVOID at a lower price.",
  "replaces": null,
  "replacement_reason": null
}
```
