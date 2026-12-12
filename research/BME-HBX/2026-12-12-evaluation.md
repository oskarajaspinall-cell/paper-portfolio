# Evaluation: HBX Group International (BME:HBX) — 2026-12-12
## Bear case
The multiples are low because the revenue engine is slipping: FY2026 TTV rose 14% yet revenue fell 2% as mix and pricing diluted the take rate, and management expects revenue down again in Q1 FY2027 (Q4 call, https://stockanalysis.com/quote/bme/HBX/transcripts/682644-q4-2026/) [Likely]. That reads like a bedbank conceding price to keep volume, and it shows in the last 12 months: operating margin 46.0% to 42.8%, ROCE 16.1% to 13.4%, ROIC 4.9pp below its 2-year high [Certain]. The 23.96% FCF yield may be flattered by working-capital timing; FCF margin was 25.4% a year earlier [Guessing]. Net income only turned positive this year, Altman Z is 0.47, shares rose 10.36% YoY and a new CEO started 1 December [Certain]. The mechanical fair value is flagged unreliable (methods disagree 4.1x), and the EV/EBITDA method alone gives only 9.12 [Certain]. The price sits below its 200-day average, so there is no trend support [Certain].

## Bull case
This is a high-return, deleveraged intermediary priced as if in decline: gross margin 87.2%, operating margin 42.8%, ROIC 21.5% TTM, net debt/EBITDA down from 7.70x to 0.53x [Certain]. At P/E 12.0x, EV/EBITDA 5.1x and P/FCF 4.2x it trades well below peers (16.9x, 10.8x, 12.1x) and below its own short year-end ranges [Certain]. TTV still grows double digits, so demand and the network are intact; the take-rate dilution is a guided, management-chosen pricing reset rather than lost share [Likely]. Even if half the FCF is timing, the residual yield is high and capital returns continue (Q3 call) [Likely]. A new CEO focused on revenue conversion could re-rate the shares toward peers [Guessing].

## Decision
```json
{
  "ticker": "BME:HBX",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap, deleveraged, high-margin bedbank, but take-rate dilution, short public history and uncertain cash quality leave the cheapness unproven as an opportunity rather than a trap.",
  "rationale": "Quality and balance sheet are strong and the multiples are low, but revenue is falling against rising volume, margins and ROCE are down over 12 months, the fair value is unreliable and the stock is below its 200-day average. Good but not compelling: AVOID until take rate stabilises or the price offers a deeper discount.",
  "price_at_decision": 6.76,
  "price_date": "2026-12-11",
  "research_note": "research/BME-HBX/2026-12-12.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Operating margin and ROCE fell over 12 months because mix and pricing actions diluted the take rate while TTV rose 14% (Q4 call, https://stockanalysis.com/quote/bme/HBX/transcripts/682644-q4-2026/); a guided reset with net debt/EBITDA at 0.53x [BS,IS] and margins still high. The 3-year FCF margin fall reverses over the last 12 months (25.4% to 56.0%) [CF-T].",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Take-rate erosion proves structural (competitive pricing to hold volume), so revenue keeps falling while TTV grows and margins compress further; the FCF yield may also partly be working-capital timing. Macro overlay is context only and shows no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 35%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 35}},
    {"text": "FCF margin (TTM) falls below 25% while revenue is not growing", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Net debt / EBITDA (debt less cash, fact sheet definition) rises above 2.0x"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 11.4, "basis": "Take rate stabilises under the new CEO and P/FCF recovers toward its 5y median 7.1x from 4.2x [RA], still below the 12.1x peer median."},
    "base": {"probability": 0.45, "target_price_12m": 8.5, "basis": "Revenue flat to down with TTV growth (Q4 call guidance); EV/EBITDA moves partway toward the EV/EBITDA fair-value method's 9.12 [fact sheet], well below the unreliable 28.10 blend."},
    "bear": {"probability": 0.3, "target_price_12m": 5.88, "basis": "Take-rate erosion proves structural and FCF reverts toward the 25.4% margin of a year earlier [CF-T], sending the price back to its 52-week low of 5.88 [HI]."}
  },
  "entry_price": 6.45,
  "entry_basis": "Valuation file: base fair value flagged unreliable (base x 0.85 sits far above the price), so the anchor is the scorecard: at 6.45 the value blend (expected 12-month value) reaches the top 30% upside band, which on this same evidence gives conviction 4; P/FCF there would be further below its 5y low of 4.6x [RA]."
}
```
