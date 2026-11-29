# Evaluation: Cintas Corporation (CTAS) — 2026-11-28
## Bear case
The business is excellent but the price already assumes it stays flawless [Likely]. P/E is 45.1x against a 5y median of 35.8x and a peer median of 31.8x; EV/EBITDA is 30.0x vs 24.2x median and 17.2x for peers; FCF yield is only 2.24% [Certain]. The reverse DCF needs 31.5% year-1 revenue growth, far above the record [Likely]. The stock sits +18.3% above its 200-day average after a +34.6% six-month run, so any growth slowdown invites a de-rating towards its own median multiples rather than a drift [Likely]. The UniFirst deal adds event risk either way: the FTC reportedly intends to sue to block it (unconfirmed by a filing), while a close would add debt and shares [Likely]. Earnings on Dec 17, 2026 are a near-term test of a priced-for-perfection multiple [Certain]. FCF conversion has slipped over five years, 98.7% TTM vs 105.0% FY2022 [Certain].

## Bull case
Cintas is a route-density compounder with returns still climbing: ROIC 29.2% TTM vs 21.5% FY2022, operating margin 23.6% vs 20.2%, and the rolling 12 months also up (ROIC +1.8pp, FCF margin +1.5pp) [Certain]. There is no direction change to explain: nothing is falling on ROIC, operating or FCF margin [Certain]. Density and scale give a cost edge sub-scale rivals cannot match [Likely]. The balance sheet is conservative at 0.76x net debt/EBITDA, Piotroski F 7, and the share count fell 1.23% YoY [Certain]. Q1 delivered record revenue with fiscal 2027 guidance raised on 2026-09-23 [Certain]. The trend is strong: +17.5pp vs SPY over 3 months and +16.7pp over 12 months [Certain]. A blocked UniFirst deal would cost only deal expenses and leave the organic machine and balance sheet intact [Guessing].

## Decision
```json
{
  "ticker": "CTAS",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "none",
    "decline_evidence": "ROIC, operating margin and FCF margin are all rising over 1 and 3 years [RA-T, IS-T, CF-T]; nothing is falling.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "De-rating from a 45.1x P/E and 30.0x EV/EBITDA, well above own 5y medians and peers [RA], if growth slows or the Dec 17, 2026 results disappoint; FTC action on UniFirst adds event risk.",
    "veto": null
  },
  "thesis": "A high-return, route-density compounder whose rising quality is already largely priced in at multiples above its own history and well above peers.",
  "rationale": "Quality, direction and balance sheet are top-tier and the trend earns valuation points, but the value blend sits below the price and the extended multiple carries de-rating risk, so the scorecard stops at 3. Good but not compelling: AVOID; watch for a de-rating that leaves the business intact.",
  "price_at_decision": 228.58,
  "price_date": "2026-11-27",
  "research_note": "research/CTAS/2026-11-28.md",
  "triggers": [
    {"text": "ROIC (TTM, ratios page) falls below 24%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 24}},
    {"text": "Operating margin (TTM) falls below 21.5%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 21.5}},
    {"text": "Net debt/EBITDA rises above 2.5x (e.g. after UniFirst financing)", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.5}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 255.0, "basis": "Guidance keeps rising and ROIC keeps climbing [RA-T], so the multiple holds near its 5y max P/E of 50.6x [RA] on higher earnings; above the mechanical bull because the DCF is flagged unreliable."},
    "base": {"probability": 0.45, "target_price_12m": 222.3, "basis": "Earnings compound but the EV/EBITDA multiple drifts from 30.0x towards its range, landing at the EV/EBITDA method bull value 222.30 [fact sheet fair value]; the DCF-led blend is ignored as unreliable (methods disagree 2.3x)."},
    "bear": {"probability": 0.30, "target_price_12m": 173.01, "basis": "Growth slows or the UniFirst/FTC saga distracts, and EV/EBITDA de-rates to near its 5y median 24.2x [RA], the EV/EBITDA method bear value 173.01 [fact sheet fair value]."}
  },
  "entry_price": 152.66,
  "entry_basis": "valuation file: EV/EBITDA method base 179.60 x 0.85 (the DCF-led blend base 113.04 is flagged unreliable, methods disagree 2.3x) [RA].",
  "replaces": null,
  "replacement_reason": null
}
```
