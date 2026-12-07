# Evaluation: PT Adaro Andalan Indonesia (IDX:AADI) — 2026-12-07
## Bear case
AADI is a price-taking thermal coal miner with no evidenced moat [Likely]. The 5-year record is a down-cycle: ROIC from 79.9% (FY2022) to 29.6% TTM, operating margin from 45.9% to 24.3%, FCF margin from 39.0% to 13.2% [Certain]. The last-12-month rebound (ROIC 24.4% -> 29.6%) tracks the coal price, not anything the company controls, and FCF margin still sits below its 2-year high of 20.1% [Likely]. On its own history it is not cheap: P/E 4.8x is above the 5-year max of 4.3x [Certain]; low EV/EBITDA mainly reflects net cash. The mechanical fair value is flagged unreliable (methods disagree 2.3x) [Certain]. Indonesian royalty and domestic-supply rules are unverified in both the note and the macro overlay [Certain], and price momentum has turned: 3-month -11.6%, 8.2% below the 50-day [Certain]. Thermal coal also faces long-run demand erosion [Guessing].
## Bull case
The business is highly profitable and debt-free: TTM ROIC 29.6%, net debt/EBITDA -0.87x, Piotroski F 7, Altman Z 3.07 [Certain]. Returns, operating margin and FCF margin are all rising over the last 12 months, so the cyclical trough may be behind it [Likely]. FCF yield is 17.02% and the stock trades at a discount to Indonesian coal peers on P/E, EV/EBITDA and P/B [Certain]. FCF conversion recovered to 80.9% of net income from 28.3% in FY2023 [Certain]. The 12-month change is +30.9% with the price at its 200-day average, and USD revenue insulates earnings from rupiah weakness [Likely]. Vertical integration into barging and ports could support a low-cost position [Guessing].
## Decision
```json
{
  "ticker": "IDX:AADI",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year falls in ROIC, operating and FCF margin are a coal-price normalisation from the FY2022 peak (ROIC 79.9%, operating margin 45.9% [RA][IS]) with the balance sheet intact (net debt/EBITDA -0.87x [BS,IS]); all four metrics rose over the last 12 months [RA-T][IS-T][CF-T]. Cyclical, not lost share.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "The coal price and Indonesian policy (royalties, domestic-supply obligations) set the margins; neither is controllable and the regulatory status is unverified (macro overlay: country_risk unverified, premium 0.0%, not adverse). A further coal-price fall or a royalty rise would cut ROIC and FCF, and P/E is already above its 5y max [RA].",
    "veto": null
  },
  "thesis": "A net-cash, high-return Indonesian coal miner at a low FCF multiple, but a commodity price-taker with no moat whose earnings track an unpredictable coal price and unverified local regulation.",
  "rationale": "Quality and balance sheet are strong and cash yield is high, but there is no moat, earnings are cyclical, P/E sits above its own 5-year range and the fair value is flagged unreliable. The scorecard gives 2; good but not compelling is an AVOID.",
  "price_at_decision": 9950,
  "price_date": "2026-12-04",
  "research_note": "research/IDX-AADI/2026-12-07.md",
  "triggers": [
    {"text": "TTM ROIC falls below 15% (coal-price downturn deeper than a normal cycle)", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "TTM operating margin falls below 15%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 15}},
    {"text": "TTM FCF margin falls below 5%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 5}},
    {"text": "Indonesia raises coal royalties or tightens domestic-supply price caps in a way the company says cuts its margins (company release or official decree)"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 14043, "basis": "Coal margins hold at TTM levels and EV/EBITDA moves toward the mechanical EV/EBITDA base of 14,043.52 [fact sheet fair value], still below the peer median 5.3x [RA,P]."},
    "base": {"probability": 0.45, "target_price_12m": 10700, "basis": "Margins flat near TTM 24.3% [IS-T]; price near the mechanical bear fair value 10,705.62, ignoring the unreliable through-cycle DCF base (methods disagree 2.3x) [fact sheet fair value]."},
    "bear": {"probability": 0.30, "target_price_12m": 7900, "basis": "Coal price eases and P/E reverts to its 5y median 3.8x [RA] on TTM earnings, consistent with the 3-year falling direction in ROIC and margins [RA-T]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: no moat and a high commodity/regulatory key risk keep the scorecard short of 4; a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
