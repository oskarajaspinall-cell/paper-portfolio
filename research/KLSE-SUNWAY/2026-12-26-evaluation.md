# Evaluation: Sunway Berhad (KLSE:SUNWAY) — 2026-12-26
## Bear case
The quality the screen sees is not real. TTM ROIC 34.8%, operating margin 96.4% and net margin 97.6% against 13.3% in FY2025 point to a large non-operating gain, not a better business [Likely]; the note could not read the Q3 2026 filing to confirm it [Certain]. On fiscal years the business earns ROIC 3.1% and ROE 9.2%, with net debt/EBITDA 8.13x [Certain]: low returns on a heavy balance sheet. The TTM leverage of 0.81x and P/E of 2.7x are flattered by the same item [Likely]. On the Direction change lines: the operating margin dip from 101.2% is noise inside the gain, but FCF margin fell from 28.3% to 17.6% over the last year [Certain], and gross margin is down 3.5pp over five years [Certain]. Altman Z 2.21 and Piotroski 4 are mediocre [Certain]. The price sits below its 200-day average, down 25.3% over 12 months [Certain]. Malaysian policy and currency are unverified [Certain].

## Bull case
On cash flow the stock is moderately cheap: P/FCF 15.1x against a 5y median of 25.5x and peers at 24.2x, an FCF yield of 6.60% [Certain]. Leverage has fallen steadily from 15.00x in FY2021 to 8.13x in FY2025 [Certain], and a disposal or revaluation gain, if realised in cash, could cut debt further [Guessing]. Fiscal-year ROIC, ROCE and ROE have risen every year since FY2021 [Certain]. The FCF-margin fall looks like reversion from a lumpy FY2025 peak rather than lost business: FY2022-FY2024 ran 4.1%-14.7%, so 17.6% TTM is still above that run [Certain]. The price implies only 3.1% year-1 revenue growth and the mechanical DCF base is 7.38 MYR [Certain], though that DCF's bear-to-bull spread is extreme [Certain]. Beta 0.34 [Certain].

## Decision
```json
{
  "ticker": "KLSE:SUNWAY",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A low-return, highly levered Malaysian conglomerate whose screen-level quality and cheapness come from a one-off TTM gain, with only moderate value on cash flow.",
  "rationale": "Underlying fiscal-year ROIC is 3.1% with 8.13x leverage; TTM quality, leverage and P/E are distorted by an unverified non-operating gain, FCF margin fell over the last year, and the price trend is down. Not a good business that is working; price is not the main obstacle.",
  "price_at_decision": 4.25,
  "price_date": "2026-12-24",
  "research_note": "research/KLSE-SUNWAY/2026-12-26.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "FCF margin fell from 28.3% to 17.6% TTM [CF-T], but FY2022-FY2024 ran 4.1%-14.7% [CF,IS], so the fall reads as reversion from a lumpy FY2025 peak, not lost share; unverified because the Q3 2026 filing was not read.",
    "moat": "none",
    "key_risk": "high",
    "key_risk_text": "Underlying returns stay near FY2025's 3.1% ROIC once the one-off TTM gain drops out, leaving 8.13x net debt/EBITDA on a low-return asset base. Malaysian country risk is not verified as adverse (Bank Negara and MYR data unavailable in the overlay), so it is not the key risk; earnings quality and leverage are.",
    "veto": {"code": "data_conflict", "reason": "TTM ROIC 34.8%, operating margin 96.4% and net debt/EBITDA 0.81x that the score reads are inflated by an apparent non-operating gain; fiscal-year ROIC 3.1% and 8.13x leverage are the underlying figures, and the Q3 2026 filing explaining the gain was not read."}
  },
  "triggers": [
    {"text": "FCF margin (TTM) recovers above 25%, showing durable cash generation.", "check": {"source": "statistics", "field": "fcfMargin", "op": ">", "value": 25}},
    {"text": "Gross margin (TTM) rises above 26%, reversing the five-year decline.", "check": {"source": "statistics", "field": "grossMargin", "op": ">", "value": 26}},
    {"text": "FY2026 fiscal-year ROIC excluding the one-off gain rises above 5% on the ratios page while net debt/EBITDA falls below 6x."}
  ],
  "scenarios": {
    "bull": {"probability": 0.2, "target_price_12m": 7.2, "basis": "P/FCF re-rates toward its 5y median of 25.5x [RA] on TTM FCF, close to the DCF base of 7.38 [valuation file], if the gain cuts debt and underlying returns keep rising."},
    "base": {"probability": 0.5, "target_price_12m": 4.4, "basis": "P/FCF holds near the current 15.1x [RA] with FCF margin near 17.6% [CF-T]; the market prices the gain as one-off, consistent with the implied 3.1% growth in the reverse DCF."},
    "bear": {"probability": 0.3, "target_price_12m": 3.7, "basis": "P/FCF falls to its 5y low of 13.2x [RA] as FCF margin keeps sliding toward the FY2022-FY2024 range [CF,IS] and fiscal ROIC stays near 3.1% with 8.13x leverage [RA]."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the obstacle: underlying fiscal-year returns (ROIC 3.1%) and leverage (8.13x) fail the quality bar and the TTM figures are unverified; a lower price would not make this a good business that is working.",
  "replaces": null,
  "replacement_reason": null
}
```
