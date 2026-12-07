# Evaluation: Resolute Mining Limited (ASX:RSG) — 2026-12-07
## Bear case
Resolute is a price-taker whose returns are a gold-price story: ROIC was -6.1% in FY2024 and negative in FY2021-FY2022 before reaching 39.0% TTM [Certain]. The cheap multiples (P/E 10.0x, EV/EBITDA 4.5x, about half the peer median) likely price Mali jurisdiction risk and peak margins, not a bargain [Likely]. The mechanical base fair value of 0.71 AUD sits well below the 1.22 close because TTM EBITDA is far above its own history [Certain]. Management and a 2026-12-07 headline cite ongoing Mali production, security and supply-chain problems, and FY26 guidance was revised [Likely]. The macro overlay tilts small toward bear: the 10y TIPS yield rose +0.53pp in 3 months and the dollar strengthened, both headwinds for bullion [Likely]. Shares outstanding rose 6.59% YoY [Certain]. The 3-month move is -17.6% with the 50-day below the 200-day: the trend is not clearly healthy [Certain].
## Bull case
The business is working now: operating margin 30.7% TTM vs 11.2% a year earlier, FCF margin 22.3%, FCF/NI 112.8% [Certain]. Net cash (net debt/EBITDA -0.72x), Altman Z 3.77, and $276 million net cash at Q3 fund Doropo and Senegal, which management says are on budget and could lift output toward 500,000 ounces by 2028 [Likely]. P/E, EV/EBITDA and P/FCF sit at or below the bottom of their own 5-year ranges, with an FCF yield of 11.63% [Certain]. If gold holds and Mali stays operable, the multiple could re-rate toward peers, as in the fair-value bull of 1.66 AUD [Guessing].
## Decision
```json
{
  "ticker": "ASX:RSG",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {"decline_cause": "none", "decline_evidence": "Python finds no falling ROIC, operating margin or FCF margin: all rose over the last year [RA-T, IS-T, CF-T].", "moat": "none", "key_risk": "high", "key_risk_text": "Mali jurisdiction risk (security, supply chain, government relations at Syama) combined with gold-price leverage on peak margins. Country risk IS the key risk: the overlay could not verify Mali's politics or policy from an official source, the revenue share is unpublished, and management cites ongoing Mali problems; a gold fall (macro tilt toward bear, small) would compound it.", "veto": null},
  "thesis": "A net-cash African gold miner at the bottom of its own multiple range, but its returns rest on the gold price and an unquantified Mali exposure.",
  "rationale": "Cheap on own history and peers with strong cash conversion, but a price-taker with no moat, peak-cycle margins, dilution and a high, unverifiable Mali risk. The scorecard does not reach the buy bar; good but not compelling is an AVOID.",
  "price_at_decision": 1.22,
  "price_date": "2026-12-04",
  "research_note": "research/ASX-RSG/2026-12-07.md",
  "triggers": [
    {"text": "Gross margin TTM falls below 40%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 40}},
    {"text": "ROIC TTM falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "FCF margin TTM falls below 10%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 10}},
    {"text": "Net cash lost: net debt/EBITDA rises above 0.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 0.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 1.66, "basis": "Gold holds, Doropo stays on budget and EV/EBITDA re-rates toward its own 5y max of 6.3x [RA], matching the fair-value bull of 1.66 [valuation file]."},
    "base": {"probability": 0.4, "target_price_12m": 1.1, "basis": "Multiples stay near the 5y low (EV/EBITDA 4.5x [RA]) while revised FY26 guidance and Mali problems trim earnings; above the 0.71 mechanical base, which assumes TTM EBITDA fully reverts to its history; macro overlay tilt toward bear (small) lowers this target."},
    "bear": {"probability": 0.35, "target_price_12m": 0.6, "basis": "Rising real yields and a stronger dollar hit gold while Mali disruption worsens, so EBITDA reverts toward history and the price meets the fair-value bear of 0.60 [valuation file]; probability raised for the overlay's small bear tilt and the unverified Mali risk."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the stock already trades at the bottom of its own multiple range; the issue is an unverified, unquantified Mali jurisdiction risk and peak-cycle gold margins, which a lower price would not resolve.",
  "replaces": null,
  "replacement_reason": null
}
```
