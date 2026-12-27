# Evaluation: West African Resources Limited (ASX:WAF) — 2026-12-27
## Bear case
All of the revenue comes from one commodity in one country, Burkina Faso. The government is already raising its stake in Kiaka, a sign of resource nationalism [Likely] (https://stockanalysis.com/quote/asx/WAF/transcripts/652528-q1-2026/). The macro overlay calls sovereign risk the bigger bear driver, and local politics is unverified [Certain]. TTM ROIC of 55.2% against 20.9% in FY2024 is a peak in the gold price and the ramp-up, not a structural edge [Likely]. A price taker has no moat [Likely]. The direction change is real but cyclical: the last 12 months rose because Kiaka capex ended and gold rose [Likely], and a gold reversal would undo it. Rising real yields (2.86%) and a stronger dollar are gold headwinds the stock has ignored [Certain]. The stock is 25.2% above its 200-day after +31.6% in 12 months, with P/E above its 5y max. The mechanical base fair value of 1.87 sits far below the 4.17 close, so the price is extended [Certain].
## Bull case
The business generates large amounts of cash and is cheap on it: FCF yield 19.58%, EV/EBITDA 3.0x against 7.7x for peers, and P/FCF 5.1x below its 5y min [Certain]. The balance sheet is net cash (-0.32x), with Piotroski F 8 and Altman Z 5.02 [Certain]. Production is at a record and Toega is set to add volume from Q1 2027 [Likely] (https://stockanalysis.com/quote/asx/WAF/transcripts/742289-q3-2026/). The rise in FCF margin from -30.3% to 37.0% is the payoff from finishing the capex, not a one-off [Likely]. Dividends and a special dividend return cash [Likely] (https://stockanalysis.com/quote/asx/WAF/transcripts/751894-mining-forum-americas-2026/). The EV/EBITDA fair value is blind to the gold price, and NAV is unavailable [Certain], so the base figure may understate value [Guessing].
## Decision
```json
{
  "ticker": "ASX:WAF",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A low-cost, net-cash gold producer at peak-cycle margins whose single-country Burkina Faso exposure and lack of a moat make its low multiple a fair price for the risk, not a discount.",
  "rationale": "The stock is cheap on cash flow, but those earnings are cyclical and come from a jurisdiction where the government is taking stakes. The value blend sits below the price and the moat is none, so the scorecard is well short of 4. No position.",
  "price_at_decision": 4.17,
  "price_date": "2026-12-24",
  "research_note": "research/ASX-WAF/2026-12-27.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over 1 or 3 years. The 5-year fall in ROIC, ROCE and FCF margin is the FY2023-FY2024 Kiaka build (FCF margin -32.3% in FY2024), and the rolling 12 months are rising (ROIC 24.5% -> 55.2%, FCF margin -30.3% -> 37.0%) as capex ended and production ramped [RA-T, CF-T] (https://stockanalysis.com/quote/asx/WAF/transcripts/742289-q3-2026/).",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "The key risk is Burkina Faso country risk: a further forced stake sale, a mining-code, royalty or licence change, or an export restriction. The government is already raising its Kiaka stake, local politics is unverified (macro overlay), and all production is there. A gold-price fall on rising real yields would compound it.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 25%: the ramp-up and margin gains have reversed", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 25}},
    {"text": "FCF margin (TTM) falls below 15%: renewed heavy capex or margin compression", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "Burkina Faso government or company announces a further forced stake sale, a mining-code/royalty/licence change, or an export restriction"},
    {"text": "Government or company releases show the sovereign risk easing (a stable fiscal regime confirmed), or reserves outside Burkina Faso are added"}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 5.33, "basis": "Margins hold and Toega adds volume, so EV/EBITDA moves toward the top of its 5y range (4.1x [RA]), matching the mechanical bull fair value of 5.33 [IS,RA]."},
    "base": {"probability": 0.45, "target_price_12m": 4.17, "basis": "Gold and margins stay near current levels and the market keeps the jurisdiction discount, so EV/EBITDA stays near 3.0x [RA] on TTM EBITDA [IS]."},
    "bear": {"probability": 0.35, "target_price_12m": 1.87, "basis": "Rising real yields and the dollar push gold lower (macro overlay tilt toward bear, small) or Burkina Faso takes more of the economics, so EBITDA reverts toward its own-history level, which is the mechanical base fair value of 1.87 [IS,RA]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle. The scorecard falls short on moat and on sovereign key risk, and the earnings are at a cyclical peak. A lower price would also mean a lower gold price and a lower fair value, so it would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
