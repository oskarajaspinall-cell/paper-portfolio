# Evaluation: SpareBank 1 SMN (OSL:MING) — 2026-12-20
## Bear case
Returns are rolling over: ROE went from 15.5% in FY2024 to 14.0% in FY2025 and 12.9% TTM [Certain], below the 15% quality bar. The likely driver is margin pressure as Norwegian rates ease, but the researcher did not read the Q3 2026 filing, so net interest margin and loan losses are unchecked [Guessing]. On book value the stock is not cheap: P/B of 1.0x sits above its whole 5y range of 0.7x–0.9x [Certain], the right lens for a bank. The fair value is flagged unreliable (methods disagree 2.5x), and the dividend-discount figure of 173.19 is below the price [Certain]. The FCF margin falling 76.8pp below its 2-year high is lending and deposit flow, not a business signal [Likely]. The price is only +5.7% over its 200-day average; if earnings keep slipping, the P/E could fall to its 5y low of 8.5x [Likely]. Norway's policy-rate path is unverified [Certain].
## Bull case
This is a steady, low-beta (0.37) regional franchise with ROE of 11.6%–15.5% through five years [Certain] and a flat net margin of 46.2% TTM [Certain]. P/E of 8.8x is near the bottom of its 5y range (position 9%) and 31% below the peer median of 12.7x [Certain]. The share count is shrinking (-0.96% YoY), and the Q4 2025 call reported an increased dividend and robust capital [Likely]. The P/B + ROE method, the best fit for a bank, gives a base of 286.71 against a 217.90 close [Certain]. The price is above a rising 200-day average, and over 6 months the stock beat SPY by 17.2pp [Certain]. A P/E re-rating back to its 5y median of 9.9x would lift the price with no growth needed [Likely].
## Decision
```json
{
  "ticker": "OSL:MING",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A steady Norwegian savings bank priced at the bottom of its own P/E range, but with ROE slipping below the quality bar and P/B already above its 5y range, the discount is not compelling.",
  "rationale": "Quality is middling (ROE 12.9% TTM, down from FY2024), book value is not cheap, and the fair value is unreliable. The P/E discount alone does not make this high conviction, so no position.",
  "price_at_decision": 217.90,
  "price_date": "2026-12-18",
  "research_note": "research/OSL-MING/2026-12-20.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python lists nothing falling. For context, ROE eased from 15.5% (FY2024) to 12.9% TTM while net margin held at 46.2% and the share count shrank [RA, IS, ST]. That fits a rate-cycle margin squeeze, not lost share. FCF margin swings reflect lending and deposit flows, not business quality.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Net interest margin compression and rising loan losses as Norwegian rates fall, pushing ROE further down and the P/E to its 8.5x low. Country risk is not separately adverse: the macro overlay verified nothing (Norges Bank and NOK unverified), and this rate risk is the business form of it.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 10%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 10}},
    {"text": "Net margin (TTM) falls below 40%.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 40}},
    {"text": "Shares change YoY rises above +3% (dilutive capital raise).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 3}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 277.0, "basis": "P/E re-rates to its 5y max of 11.2x on TTM earnings [RA], still below the 12.7x peer median, as ROE holds near 13%."},
    "base": {"probability": 0.5, "target_price_12m": 245.0, "basis": "P/E returns to its 5y median of 9.9x on flat TTM earnings [RA]; set below the unreliable blended fair value because P/B is already above its 5y range."},
    "bear": {"probability": 0.25, "target_price_12m": 189.0, "basis": "ROE slips to the FY2022 level of 11.6% [RA] and P/E sits at its 5y low of 8.5x, toward the DDM value of 173.19 [fact sheet]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle. Even with full valuation points, the scorecard stays below conviction 4 because ROE is under the quality bar and the moat is narrow, so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
