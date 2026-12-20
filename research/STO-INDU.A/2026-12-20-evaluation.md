# Evaluation: AB Industrivärden (STO:INDU.A) — 2026-12-20
## Bear case
The P/E of 4.2x is an accounting artefact, not a discount: earnings are marked-to-market gains on listed Nordic holdings, so TTM ROE of 27.2% reflects a strong equity year, not repeatable profit [Certain]. FY2022 showed the reverse, ROIC -9.8% [Certain]. On book, the stock trades at 1.0x against a 1.1x peer median, a near-zero discount [Certain], and NAV is [data unavailable], so the real valuation input cannot be tested [Certain]. The Direction change lines matter: ROIC is 5.1pp below its 2-year high of 31.9% and ROCE 3.7pp below 27.5%, which is the investment result cooling from the mid-2026 peak as the price drifted (3-month momentum -2.0%) [Likely]; it is market-driven, not structural, but it shows the earnings line will mean-revert [Likely]. The mechanical fair value is flagged unreliable (methods disagree 5.4x) [Certain]. FCF and dividend cover are unavailable [Certain]. Sweden's policy rate and SEK are unverified in the overlay [Certain].
## Bull case
Industrivärden is a conservatively financed, long-term owner of a concentrated portfolio of Nordic industrial leaders; net debt/EBITDA is 0.07x [Certain] and the share count is stable at -0.01% YoY [Certain]. The stock is in a healthy uptrend: 2.1% above its 200-day average and +31.5% over 12 months, while beating SPY by 2.5pp over 3 months [Certain]. A holding company trading at about book (1.0x) with ROE averaging high-teens in four of five years compounds book value at an attractive rate without needing a re-rating [Likely]. Peers trade on a 9.3x median P/E [Certain]. Insiders own 6.26% [Certain]. Earnings volatility is the holdings' volatility, not business fragility [Likely].
## Decision
```json
{
  "ticker": "STO:INDU.A",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years: ROIC 26.7% and ROCE 23.8% TTM are up 18.7pp and 15.9pp on a year earlier [RA-T]; they sit below their 2026-06-30 highs of 31.9% and 27.5%, which tracks the holdings' marked-to-market result as 3-month momentum turned -2.0% [HI], not a structural decline.",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A Nordic equity drawdown reverses the marked-to-market gains that make the 4.2x P/E look cheap (FY2022 ROIC -9.8% [RA]); with P/B at 1.0x near peers' 1.1x there is little real discount to absorb it. Sweden's country risk is unverified rather than adverse in the overlay (no confirmed currency, rate or regulatory event), so it is not the key risk.",
    "veto": null
  },
  "thesis": "A low-leverage Swedish holding company whose headline P/E is depressed by marked-to-market gains, trading at about book with no verifiable NAV discount.",
  "rationale": "The cheap P/E reflects revaluation earnings, not a real discount: P/B is in line with peers, NAV and FCF are unavailable, and the mechanical fair value is unreliable. Balance sheet and trend are sound, but no moat of its own and no testable discount; good but not compelling, so AVOID.",
  "price_at_decision": 528.50,
  "price_date": "2026-12-18",
  "research_note": "research/STO-INDU.A/2026-12-20.md",
  "triggers": [
    {"text": "ROE TTM (statistics page) falls below 10%, showing the portfolio result has turned.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net debt/EBITDA rises above 1.5x, i.e. leverage used to fund the portfolio.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}},
    {"text": "Shares outstanding grow more than 3% YoY (dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 650, "basis": "The P/E re-rates toward its 5y median 5.2x [RA] on TTM earnings as the holdings keep their 2026 gains; set from P/E, not the unreliable blended fair value."},
    "base": {"probability": 0.5, "target_price_12m": 545, "basis": "P/B stays about 1.0x [RA] while book compounds modestly with ROE reverting from 27.2% TTM toward its high-teens fiscal-year level [RA]."},
    "bear": {"probability": 0.25, "target_price_12m": 420, "basis": "A Nordic equity drawdown like FY2022 (ROIC -9.8% [RA]) cuts book and P/B returns to its 5y 0.9x [RA], toward the 52-week low of 400.80 [HI]; the P/E method's 304.14 is the deeper tail."}
  },
  "entry_price": 449,
  "entry_basis": "P/B back at its 5y level of 0.9x [RA] would give a real discount to book; the valuation file's base x 0.85 is unusable because the fair value is flagged unreliable.",
  "new_evidence": null
}
```
