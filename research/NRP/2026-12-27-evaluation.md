# Evaluation: Natural Resource Partners L.P. (NRP) — 2026-12-27
## Bear case
The price already capitalises a strong cash yield while the cash is shrinking. P/E 16.1x and EV/EBITDA 10.3x sit above their own 5-year maxima (10.3x, 9.2x) and above the peer median [Certain]. Every rolling-12-month figure is falling: operating margin 69.0% to 63.1%, ROCE 20.8% to 17.0%, FCF margin 85.7% to 82.4%, all well below 2-year highs [Certain]. This is the coal price cycle feeding straight into royalties, and management expects no meaningful pricing change in 2027 [company-reported] (https://www.sec.gov/Archives/edgar/data/1171486/000143774926034832/nrp20260930_10q.htm). Soda ash is in a prolonged downturn, with capital tied up in Sisecam Wyoming and no distributions expected until the market rebalances [company-reported]. The uptrend carries its own risk: the price is +9.4% above its 200-day average, and if earnings keep sliding the multiples can de-rate back toward the 5-year median [Likely]. Thermal coal also faces structural demand erosion [Likely].
## Bull case
NRP is a near-costless royalty owner: gross margin is 88.5%, FCF margin 82.4% and FCF/net income 162.3% TTM [Certain]. The balance sheet is net cash (net debt/EBITDA -0.22x), so the Q3 distribution of $2.34 per unit, enabled by debt repayment, can pass free cash flow straight to holders [Likely]. The FCF yield is 10.13% and P/FCF of 9.9x sits below peers [Certain]. The reverse DCF implies -8.8% year-1 revenue growth, which is undemanding if coal prices merely hold [Likely]. The finite mineral rights, about 13 million acres [company-reported], cannot be replicated [Likely]. The through-cycle DCF base of 160.46 sits well above the price [Certain]. Beta 0.09 and a healthy uptrend (above both its 50-day and 200-day averages, +16.6% over 12 months) show a business that is working [Certain].
## Decision
```json
{
  "ticker": "NRP",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A net-cash coal royalty owner with an exceptional cash yield, but earnings are falling with the coal cycle while multiples sit above their own 5-year maxima.",
  "rationale": "Cash generation and balance sheet are excellent, but margins and returns are falling on weak coal and soda ash pricing with no 2027 recovery guided, and the stock trades above its own historical multiple range. The mechanical fair value is unreliable and the base upside is thin. Good but not compelling: AVOID.",
  "price_at_decision": 121.25,
  "price_date": "2026-12-24",
  "research_note": "research/NRP/2026-12-27.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin, ROCE and FCF margin are falling with met and thermal coal prices and a soda ash downturn (management: continued pricing pressure, no meaningful change expected in 2027, https://www.sec.gov/Archives/edgar/data/1171486/000143774926034832/nrp20260930_10q.htm); a cyclical trough in a commodity royalty with the balance sheet intact (net debt/EBITDA -0.22x [BS,IS]), though thermal coal demand has a structural element.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A prolonged coal price slump keeps royalties falling while P/E and EV/EBITDA, already above their own 5-year maxima [RA], de-rate toward the median: the valuation event that would break the thesis. Macro overlay is context only; no adverse country risk (all-US business).",
    "veto": null
  },
  "triggers": [
    {"text": "Operating margin (TTM) falls below 55%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 55}},
    {"text": "FCF margin (TTM) falls below 70%.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 70}},
    {"text": "Net debt/EBITDA rises above 1.0x (distributions or acquisitions funded with debt).", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.0}},
    {"text": "Units outstanding grow more than 3% YoY (dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 160.46, "basis": "Coal prices stabilise and the through-cycle DCF base of 160.46 [IS,BS,CF,RA,ST] is recognised as FCF stays near the 82.4% margin [CF,IS]."},
    "base": {"probability": 0.45, "target_price_12m": 120.0, "basis": "Margins drift as management guides flat 2027 pricing (10-Q, sec.gov); the 10.13% FCF yield [ST] is paid out and the price holds near today's level as multiples stay above their 5-year range [RA]."},
    "bear": {"probability": 0.30, "target_price_12m": 99.92, "basis": "Royalties keep falling and EV/EBITDA de-rates toward its range, giving the EV/EBITDA method's bull value of 99.92 [IS,BS,CF,RA,ST], near the 52-week low of 95.51 [HI]."}
  },
  "entry_price": 111.79,
  "entry_basis": "valuation file: base 131.52 x 0.85.",
  "replaces": null,
  "replacement_reason": null
}
```
