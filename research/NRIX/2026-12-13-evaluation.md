# Evaluation: Nurix Therapeutics, Inc. (NRIX) — 2026-12-13
## Bear case
NRIX is a clinical-stage biotech, not a working business. The TTM operating margin of 41.3% and FCF margin of 52.7% come from the Roche upfront; in FY2025 the operating margin was -340.2% and the 10-Q expects future losses [Certain]. The **Direction change** lines (ROCE and FCF margin up over 12 months, down over five fiscal years) are one-off deal income, not a changed model [Likely]. The low EV/Sales of 1.0x and the 21.64% FCF yield are artefacts of that cash, and the mechanical fair value is flagged unreliable [Certain]. Value hinges on bexobrutideg's Phase 3, which is binary; the filing calls lead-candidate failure risk high [Certain]. Shares rose 32.80% YoY, short interest is 22.26% of float, and Sanofi handed back STAT6 [Certain]. The price is below its 200-day average, so there are no trend-strength points either [Certain].
## Bull case
Bexobrutideg showed an 83.3% response rate in 66 evaluable post-BTK-inhibitor CLL patients at ASH, is in Phase 3 and is co-funded by Roche, which validates the platform [Likely]. The balance sheet is net cash (net debt/EBITDA -3.30x) with runway guided into H2 2029, so no near-term financing is forced [Likely]. P/B of 1.8x sits near the bottom of its 5y range and below the peer median of 1.9x, and the price fell 37.7% in three months, so a good Phase 3 read could re-rate it sharply [Guessing]. Regained STAT6 rights add optionality at no cost [Guessing]. None of this is measurable earnings power today.
## Decision
```json
{
  "ticker": "NRIX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "thesis": "A pre-profit degrader platform whose value rests on a binary Phase 3 readout; TTM profits are a one-off Roche upfront, not a durable business.",
  "rationale": "The mandate is a good business that is working; NRIX has no durable earnings, its apparent cheapness is a cash artefact, fair value is unreliable, the price is in a downtrend, dilution is heavy. Scorecard conviction is low; price is not the obstacle, business model and binary clinical risk are.",
  "price_at_decision": 15.64,
  "price_date": "2026-12-11",
  "research_note": "research/NRIX/2026-12-13.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Python finds nothing falling over 1 or 3 years; TTM turned positive only on the Roche upfront [company-reported] (https://www.sec.gov/Archives/edgar/data/1549595/000154959526000049/nrix-20260831.htm), which is not recurring earnings.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Bexobrutideg Phase 3 failure or Roche exit would remove most of the value; the filing calls lead-candidate failure risk high. Macro is context only, no country risk flagged.",
    "veto": {"code": "binary_event", "reason": "Value depends on a single Phase 3 clinical outcome the scorecard cannot see."}
  },
  "triggers": [
    {"text": "Roche collaboration terminated, or bexobrutideg Phase 3 halted, placed on clinical hold or discontinued (company IR / 8-K)."},
    {"text": "Company-guided cash runway shortened from into H2 2029 (quarterly release)."},
    {"text": "Shares change YoY above 50% (further heavy dilution).", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 50}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 23.98, "basis": "Phase 3 enrollment progress and the ASH 83.3% ORR data re-rate the stock back to its October swing high of 23.98 [HI]; not the unreliable EV/Revenue fair value."},
    "base": {"probability": 0.45, "target_price_12m": 16.5, "basis": "Pipeline news is incremental; P/B drifts toward the peer median 1.9x from 1.8x [RA,ST] as cash is burned on R&D."},
    "bear": {"probability": 0.3, "target_price_12m": 10.0, "basis": "A clinical setback or further dilution (shares +32.80% YoY [ST]) breaks the 52-week low of 12.82 [HI], P/B falling below its 5y min of 1.5x [RA]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: there are no durable earnings and value depends on a binary Phase 3 outcome, so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
