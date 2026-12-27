# Evaluation: Provident Financial Services, Inc. (PFS) — 2026-12-27
## Bear case
PFS is an average-return regional bank, not a compounder: ROE was 5.4% in FY2024 and only 11.0% TTM, so earnings swing with the cycle and acquisition effects [Certain]. Credit is turning: non-performing loans rose to 0.69% of loans from 0.40% at year-end 2025, driven by four senior-housing loans in bankruptcy [company-reported] (https://www.sec.gov/Archives/edgar/data/1178970/000162828026071762/pfs-20260930.htm) [Certain]. Borrowed funds climbed to 9.2% of assets [company-reported] [Certain]. The Direction change line shows FCF margin down to 33.0% from 72.6% a year earlier; for a bank this is mostly loan-sale and working-capital timing, a temporary swing rather than a broken model [Likely], but it removes the cash-flow argument. The price is 14.3% below its 200-day average with negative 3m and 6m relative strength, so there is no trend support [Certain]. The macro overlay tilts small toward bear: rising fed funds and HY spreads widening +0.82pp in 3m pressure deposit costs and provisions [Likely].

## Bull case
P/E of 8.1x sits below its 5y minimum of 8.9x and 15% below the peer median [Certain]. P/B of 0.9x on an 11.0% ROE is undemanding, and buying back stock below book under the new 5,000,000-share programme is accretive [Likely]. Q3 adjusted net income rose 17.5% YoY with record revenue and PPNR, the core conversion is complete and loan and deposit growth guidance is 5%-6% (https://stockanalysis.com/stocks/pfs/transcripts/720025-q3-2026/) [Likely]. The senior-housing NPLs have court-approved sale and payoff stipulations with only one small specific reserve [company-reported] [Likely]. FCF yield is 11.99% and beta 0.81 [Certain]. The reverse DCF implies shrinking revenue, which looks too pessimistic for a bank growing net interest income [Likely].

## Decision
```json
{
  "ticker": "PFS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (72.6% to 33.0% TTM [CF-T]); bank cash flow swings with loan-held-for-sale and working-capital timing, while ROE rose to 11.0% TTM from 10.7% in FY2025 [RA] and Q3 adjusted net income rose 17.5% YoY with record revenue (https://stockanalysis.com/stocks/pfs/transcripts/720025-q3-2026/).",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Credit deterioration: NPLs rose to 0.69% from 0.40% on senior-housing loans in bankruptcy [company-reported] (https://www.sec.gov/Archives/edgar/data/1178970/000162828026071762/pfs-20260930.htm); further CRE losses plus rising funding costs (macro overlay: fed funds +0.26pp, HY spread +0.82pp in 3m) would push ROE back toward the FY2024 level. Domestic USD reporter, no adverse country risk.",
    "veto": null
  },
  "thesis": "A cheap-on-earnings New Jersey regional bank with an average ROE, a rising but resolvable credit issue and no price trend; good but not compelling.",
  "rationale": "Quality is middling (ROE 11.0%, narrow moat at best), the fair value is flagged unreliable, the price trend is negative and credit is a live risk, so the scorecard lands at 3, below the buy bar. The earnings discount is real but book value sits near its own median; cash is an acceptable outcome.",
  "price_at_decision": 19.28,
  "price_date": "2026-12-24",
  "research_note": "research/PFS/2026-12-27.md",
  "triggers": [
    {"text": "ROE TTM falls below 8% (statistics page)", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 8}},
    {"text": "Net (profit) margin TTM falls below 28% (statistics page)", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 28}},
    {"text": "Non-performing loans rise above 1.0% of total loans in a 10-Q/10-K credit quality table [company-reported]"},
    {"text": "Borrowed funds rise above 11% of total assets with deposits shrinking in a 10-Q/10-K [company-reported]"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 23.56, "basis": "Credit stabilises and ROE holds about 11% [RA]; P/B re-rates to its 5y max of 1.1x [RA] from 0.9x, matching the overlay's macro bull."},
    "base": {"probability": 0.45, "target_price_12m": 21.18, "basis": "P/E recovers only to its 5y minimum of 8.9x [RA] on TTM earnings as NIM holds and the buyback supports the share; set independently because the blended fair value is flagged unreliable (methods disagree 3.4x)."},
    "bear": {"probability": 0.30, "target_price_12m": 17.14, "basis": "Senior-housing NPLs spread and funding costs rise; P/B falls to its 5y min of 0.8x [RA]; probability raised for the macro overlay's small tilt toward bear (rising fed funds, widening HY spread)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: the scorecard is short of conviction 4 on quality (ROE 11.0%, quality level 1), a narrow moat, a medium credit risk and no trend support; even full valuation points would not reach the buy threshold, so a lower price would not change the decision.",
  "replaces": null,
  "replacement_reason": null
}
```
