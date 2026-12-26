# Evaluation: Teradata Corporation (TDC) — 2026-12-26
## Bear case
Teradata is a legacy warehouse being migrated away from slowly. Total ARR grew only 1% to $1,512 million [company-reported], and Total ARR was redefined to include AI services and hardware rental, so even that is not like-for-like [Certain]. Cloud ARR growth is replacing a shrinking on-premises base, not expanding it [Likely]. Every headline multiple is flattered: the SAP settlement ($480 million gross, about $359 million net [company-reported]) drives the 43.8% TTM FCF margin, 27.2% net margin and 24.50% FCF yield, so "below the 5-year minimum" overstates the discount [Certain]. Gross margin is down 2.6pp over five years [Certain]. The fair value is flagged unreliable (methods 2.4x apart); the EV/Revenue method's base of 37.83 is far below the DCF's 92.60 [Certain]. Short interest of 12.41% shows a crowd betting on erosion [Certain]. If ARR turns negative, a low multiple is a value trap [Likely].

## Bull case
Underlying quality is real: ROIC 52.4% in FY2025 before the settlement, operating margin rising to 14.5% TTM (+1.6pp on a year earlier) and near its 15.0% two-year high [Certain]. The business is now debt-free after repaying the $450 million term loan, with $432 million of cash [company-reported] [Certain]. Management raised 2026 non-GAAP EPS guidance after a Q3 beat and reiterates 2%-4% total ARR growth, while the reverse DCF implies revenue falling 25.5% in year 1 [Certain]. Even ex-settlement, EV/Sales of 1.6x sits below its 5-year minimum of 1.8x [Certain]. Switching costs on mission-critical regulated workloads are a narrow moat [Likely]. Public Cloud ARR up 11% to $700 million [company-reported], plus sovereign/on-prem AI demand and Dell-led selling, could restore modest growth in 2027 [Guessing]. Price is above its 200-day average (30.73) with a +10.4% 50/200 spread [Certain].

## Decision
```json
{
  "ticker": "TDC",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A debt-free, high-ROIC data-warehouse franchise priced for steep decline, but with near-zero underlying ARR growth and TTM figures inflated by a one-off SAP settlement.",
  "rationale": "Scorecard gives 3: top quality, net cash and no falling metric, but the discount is small once the one-off SAP settlement is stripped out and ARR barely grows. Good but not compelling, so AVOID; cash is an acceptable outcome.",
  "price_at_decision": 32.73,
  "price_date": "2026-12-24",
  "research_note": "research/TDC/2026-12-26.md",
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "Nothing is falling over the last 1 or 3 years: ROIC, operating margin and FCF margin all rose on the rolling-12-month table [RA-T, IS-T, CF-T]. The FCF-margin direction change (17.2% -> 43.8%) is the one-off SAP settlement, not operations (note section 2, sec.gov 10-Q); underlying FCF margin is near the FY2025 17.2%.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Total ARR stalls or declines as legacy on-premises workloads migrate to cloud-native rivals faster than Public Cloud ARR grows, turning the low multiple into a value trap; ARR grew only 1% [company-reported] on a redefined basis. Macro is context only (overlay): the dollar translation drag is modest and no single foreign country is material, so country risk is not the key risk.",
    "veto": null
  },
  "triggers": [
    {"text": "TTM operating margin falls below 11%, giving up the rise from 9.8% in FY2023 to 14.5%.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 11}},
    {"text": "TTM ROIC falls below 30%, back under the FY2023 level of 31.0%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 30}},
    {"text": "Total ARR (10-Q/10-K MD&A) declines year over year for two consecutive quarters."},
    {"text": "Public Cloud ARR growth (10-Q MD&A) falls below 5% year over year."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 45.24, "basis": "The EV/Revenue method's bull value 45.24 [fair value table]: EV/Sales recovers toward its 5y median 2.0x [RA] as raised EPS guidance and 2%-4% ARR growth (UBS transcript, /stocks/tdc/transcripts/798458-30th-annual-ubs-global-technology-and-ai-conference/) are delivered."},
    "base": {"probability": 0.45, "target_price_12m": 37.83, "basis": "The EV/Revenue method's base value 37.83 [fair value table]: EV/Sales returns to around its 5y minimum 1.8x [RA] on flat revenue; the DCF's 92.60 is ignored because the fair value is flagged unreliable and TTM cash flow includes the one-off SAP settlement (sec.gov 10-Q)."},
    "bear": {"probability": 0.30, "target_price_12m": 24.0, "basis": "Total ARR turns negative and the market treats the settlement cash as spent: the price revisits its 52-week low area of 23.86 [HI], consistent with the reverse DCF already implying decline [fair value table]."}
  },
  "entry_price": 30.73,
  "entry_basis": "The 200-day average of 30.73 [ST]: the fair value is flagged unreliable, so base x 0.85 is not usable; at that level the scenario-weighted value implies enough discount for the scorecard to reach 4 on this same evidence.",
  "replaces": null,
  "replacement_reason": null
}
```
