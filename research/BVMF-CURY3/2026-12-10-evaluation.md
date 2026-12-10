# Evaluation: Cury Construtora e Incorporadora (BVMF:CURY3) — 2026-12-10
## Bear case
The shares are down 31.7% over 12 months and sit 21.9% below the 200-day average while results were records, so the market is pricing a turn the statements cannot yet show [Likely]. Cury is a mass-market Brazilian developer whose margin premium rests on state-backed mortgage funding, a policy dependency rather than a structural barrier [Guessing]. The macro overlay tilts toward bear (small): BRL weaker by ~11% over ~3m, US 10y real yield 2.88% and rising, Selic 13.75% unchanged over ~1m [Certain]. Cash conversion is slipping: FCF/NI fell from 99.6% (FY2022) to 68.1% TTM and FCF margin is falling over 3 years (-2.4pp), as land and receivables absorb cash [Certain]. Management flags credit frictions and cancellations [Likely]. Shares outstanding rose 4.68% YoY [Certain]. Against peers it is expensive (P/B 4.2x vs 0.7x median) [Certain], so a de-rating to the sector has room. No mechanical fair value exists (no BRL rate) [Certain].

## Bull case
Returns are exceptional and still rising: ROIC 84.9% TTM vs 80.0% a year earlier, ROCE 36.7% at its 2-year high, operating margin 24.4% [Certain]. The balance sheet is net cash (net debt/EBITDA -0.15x), Altman Z 3.47 [Certain]. Q3 2026 set records in revenue, net income and production with a 30th consecutive quarter of positive cash flow [Likely]. P/E 6.4x and EV/EBITDA 4.6x sit below their own 5y minimums (6.8x, 5.7x) and the FCF yield is 10.63% [Certain], so much of the rate risk looks priced. If the Selic keeps easing, the multiple can return toward its 5y median P/E of 10.2x with no earnings help [Likely]. Management prioritises dividends [Likely]; insiders own 20.66% [Certain].

## Decision
```json
{
  "ticker": "BVMF:CURY3",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only the 3-year FCF margin is falling (-2.4pp, CF-T): growth is absorbing cash in land and receivables while ROIC, ROCE and operating margin rise and the last year's FCF margin is flat (+0.7pp); Q3 2026 call cites a 30th consecutive quarter of positive cash flow (https://stockanalysis.com/quote/bvmf/CURY3/transcripts/673209-q3-2026/).",
    "moat": "narrow",
    "key_risk": "high",
    "key_risk_text": "Brazilian country risk is the key risk: a weaker real, higher US real yields and a Selic pause raise the cost of equity and tighten mortgage credit for a business that is all-Brazil and mass-market (macro overlay country_risk); rising cancellations would hit earnings the 12-month price fall is already anticipating.",
    "veto": null
  },
  "thesis": "A net-cash, very high-return Brazilian mass-market developer trading below its own 5-year minimum earnings multiples while results keep setting records.",
  "rationale": "Quality and balance sheet are excellent and the stock is cheap against its own history, but there is no mechanical fair value, the price is in a downtrend, the premium to peers is large and Brazilian rate and credit risk is unresolved; the scorecard does not reach the buy bar.",
  "price_at_decision": 24.65,
  "price_date": "2026-12-09",
  "research_note": "research/BVMF-CURY3/2026-12-10.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 60%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
    {"text": "Gross margin (TTM) falls below 35%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 35}},
    {"text": "Debt / EBITDA (statistics page) rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FCF conversion (FCF/NI, TTM) falls below 50%, or a change to MCMV/FGTS funding rules is confirmed by an official or company source"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 39.0, "basis": "Selic easing continues and P/E returns to its 5y median 10.2x [RA] on TTM earnings, per the macro overlay's bull path."},
    "base": {"probability": 0.45, "target_price_12m": 26.0, "basis": "Earnings hold and P/E recovers only to its 5y minimum 6.8x [RA]; no mechanical fair value is available to anchor it (fact sheet Fair value)."},
    "bear": {"probability": 0.30, "target_price_12m": 15.5, "basis": "Macro overlay tilt toward bear (small) moves weight here: credit tightens, cancellations rise and P/E de-rates to the peer median 4.0x [RA, peers]."}
  },
  "entry_price": 20.0,
  "entry_basis": "No base fair value exists (no BRL rate), so the default anchor is unavailable; near the 6-month low of 19.50 [HI], where P/E would sit far further below its 5y minimum, the same evidence would carry a real discount.",
  "replaces": null,
  "replacement_reason": null
}
```
