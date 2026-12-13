# Evaluation: Magyar Telekom (BUD:MTELEKOM) — 2026-12-13
## Bear case
The re-rating is done. Every multiple sits above its own 5y maximum: P/E 11.6x vs a 5.2x-8.0x range, P/FCF 11.4x vs 4.4x-6.5x [RA] [Certain]. The price is up 62.9% in 12 months [ST] [Certain], so an extended price risks a sharp de-rating if earnings growth stalls; returning only to the 5y max P/E would cut the price by roughly a third [Likely]. Operating margin at 28.1% may be near peak [Guessing], and FCF margin fell from 26.6% to 21.8% over the last year [CF-T] [Certain] (the Direction change line), with FCF conversion down to 100.2% [Certain]; management's FCF target excludes spectrum, so the cause is plausibly spectrum outlays but is not verified in a filing [Likely]. Pricing power rests on fee adjustments in a regulated, politically exposed Hungarian market [Likely], and the forint weakened ~3.8% over ~3 months (macro overlay) [Certain]. The fair value is flagged unreliable (methods 3.4x apart) [Certain].
## Bull case
This is a business that has genuinely improved: ROIC rose from 6.4% to 19.8% TTM, operating margin from 13.3% to 28.1%, and both still rose over the last 12 months [RA, IS-T] [Certain]. Net debt/EBITDA fell from 2.44x to 0.83x, Altman Z 3.90 [Certain]. Shares outstanding fell 2.30% YoY, so cash is being returned [ST] [Certain]. The FCF yield is still 8.73% and P/E 11.6x is below the peer median of 13.2x [Certain], so on peers the stock is not expensive; the own-history range is from a lower-return era. The reverse DCF implies -1.0% revenue growth, a low bar for an operator reporting ARPU gains and intact FY26 guidance (Q3 2026 transcript) [Likely]. Beta 0.45 and a concentrated domestic market support durable returns [Likely]. The DCF base of 3,943.48 shows upside if margins hold [Guessing].
## Decision
```json
{
  "ticker": "BUD:MTELEKOM",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (26.6% to 21.8% TTM [CF-T]) while ROIC and operating margin still rose over the year [RA-T, IS-T]; management targets FCF excluding spectrum and kept FY26 guidance (https://stockanalysis.com/quote/bud/MTELEKOM/transcripts/664377-q3-2026/), pointing to spectrum/investment outlays rather than lost share, though unverified in a filing.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A de-rating from multiples above their 5y maximum if growth slows or margins peak, made worse by any Hungarian telecom tax or fee cap. Country risk (forint weakening per the macro overlay) is part of this but not the key risk on its own: revenue and costs are in HUF, so the currency hits the USD translation, not earnings; a regulatory/tax intervention is unverified.",
    "veto": null
  },
  "thesis": "A domestic telecom whose returns have structurally improved, but the market has already re-rated it well above its own history, leaving little margin of safety.",
  "rationale": "Quality and balance sheet are strong and improving, but every multiple is above its 5y maximum after a 62.9% rise, the fair value is unreliable and the expected value sits below the price. Good but not compelling: AVOID, watch for a lower entry.",
  "price_at_decision": 2874.00,
  "price_date": "2026-12-11",
  "research_note": "research/BUD-MTELEKOM/2026-12-13.md",
  "triggers": [
    {"text": "ROIC (TTM) falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Operating margin (TTM) falls below 24%", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 24}},
    {"text": "FCF margin (TTM) falls below 15% without a disclosed one-off spectrum payment", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 15}},
    {"text": "A new Hungarian sector tax, price cap or regulator action on telecom fees is announced in a company release"}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 3270, "basis": "P/E moves up to the peer median of 13.2x [RA, P:ETR:DTE] on TTM earnings as ROIC and margins keep rising [RA-T]; below the unreliable DCF base because the method spread is 3.4x."},
    "base": {"probability": 0.5, "target_price_12m": 2900, "basis": "P/E holds near the current 11.6x [RA] on roughly flat-to-slightly-higher TTM earnings with FY26 guidance intact (Q3 2026 transcript, https://stockanalysis.com/quote/bud/MTELEKOM/transcripts/664377-q3-2026/)."},
    "bear": {"probability": 0.25, "target_price_12m": 1980, "basis": "P/E de-rates to its 5y maximum of 8.0x [RA] on TTM earnings as margins peak and FCF margin keeps falling [CF-T]; above the EV/EBITDA method's base, which uses the lower-return era multiples."}
  },
  "entry_price": 2560,
  "entry_basis": "valuation file: base 3011.96 x 0.85; weighed lightly because the fair value is flagged unreliable.",
  "replaces": null,
  "replacement_reason": null
}
```
