# Evaluation: GoDaddy Inc. (GDDY) — 2026-12-21
## Bear case
The market prices AI disruption: the 10-Q's new risk factors say AI site builders and closed AI platforms could cut demand for website tools or push pricing down [Certain]. The reverse DCF implies -9.6% year-1 revenue growth, so the price already discounts this, but Applications & Commerce is the growth leg most exposed [Likely]. The balance sheet is weaker than 1.88x net debt/EBITDA shows: total debt was $3,810.7M at 30 September [company-reported], the upsized convertible priced on 2026-12-08 adds leverage and dilution the ratios don't yet include, and the use of proceeds is undisclosed [Likely]. Altman Z is 1.44 [Certain]. The Direction change is real: TTM ROIC fell from 29.5% to 27.4%, 7.5pp under its 35.0% high, though ROCE, operating and FCF margins are at 2-year highs, which points to capital-base changes rather than weaker operations [Likely]. Debt-funded buybacks would add balance-sheet risk [Guessing].

## Bull case
A habitual-renewal domain and SMB-software franchise has compounded quality: ROIC from 12.5% (FY2021) to 27.4%, operating margin 12.1% to 26.1%, FCF margin 20.4% to 33.7%, all three margins at 2-year highs [Certain]. Yet EV/EBITDA 10.0x, EV/Sales 2.8x and P/FCF 6.7x sit below their 5-year minimums, with a 15.03% FCF yield [Certain]. The price implies shrinking revenue while margins and cash generation rise [Likely]. Shares are down 7.62% year on year from buybacks, and $854.2M of authorisation remains [company-reported]. The Gemini connected-app and ChatGPT plugin launches put GoDaddy inside the AI channels feared as substitutes [Likely]. The mechanical base fair value is 186.33 against a 101.95 close, and the price is above its 200-day average (93.72) with 6-month momentum of +32.3% [Certain]. Macro is context only [Likely].

## Decision
```json
{
  "ticker": "GDDY",
  "decision": "HOLD",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only ROIC is falling over the last year (29.5% to 27.4%, RA-T) while ROCE (28.4%), operating margin (26.1%) and FCF margin (33.7%) are at 2-year highs (RA-T, IS-T, CF-T); shares fell 7.62% YoY on buybacks (ST), consistent with capital-base changes, not lost share or pricing.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "AI site builders and closed AI platforms eroding demand or pricing for SMB web tools (10-Q risk factors), compounded by convertible-funded leverage and dilution of undisclosed use; the price already implies -9.6% year-1 revenue growth, so the risk breaks the thesis only if margins or bookings actually turn down. Macro overlay: no adverse country risk.",
    "veto": null
  },
  "thesis": "A deleveraging, high-return domain and SMB-software franchise with a 33.7% FCF margin trades below its own 5-year minimum EV/EBITDA and P/FCF, where the price implies a revenue decline its rising margins do not show.",
  "rationale": "Quality and cash generation keep improving and every cash multiple sits below its 5-year floor; the ROIC dip is a capital-base effect. The convertible adds unquantified leverage, so no reason to add beyond the scorecard; Python sizes.",
  "price_at_decision": 101.95,
  "price_date": "2026-12-18",
  "research_note": "research/GDDY/2026-12-21.md",
  "triggers": [
    {"text": "TTM ROIC falls below 20%, reversing most of the five-year improvement from 12.5% (FY2021) to 27.4%.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 20}},
    {"text": "TTM operating margin falls below 20%, erasing the post-2023 step-up (FY2024 20.4%).", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 20}},
    {"text": "TTM FCF margin falls below 25%, under the FY2024 level of 27.6%, showing the cash gains were transitory.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}},
    {"text": "Net debt/EBITDA rises above 3.0x once the convertible is drawn into the balance sheet, or Applications & Commerce revenue growth (10-Q segment note) falls below 5% year on year for two quarters.", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 3.0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 186.0, "basis": "Price converges on the mechanical base fair value 186.33 (DCF 67% / EV-Revenue 33%) as margins hold at 2-year highs and AI channel partnerships (Gemini, ChatGPT) blunt the disruption fear [IS-T, CF-T, OV news]."},
    "base": {"probability": 0.5, "target_price_12m": 135.0, "basis": "P/FCF re-rates part of the way toward its 5y minimum 10.6x [RA] on a 33.7% FCF margin [CF-T], held below the mechanical base because the convertible adds debt and dilution the ratios don't yet show [note section 5]."},
    "bear": {"probability": 0.25, "target_price_12m": 80.0, "basis": "AI substitution shows in Applications & Commerce and FCF margin slips while the multiple stays at 6.7x P/FCF [RA]; price returns toward the 6-month low of 73.10 [HI], below the mechanical bear 102.39."}
  },
  "entry_price": null,
  "entry_basis": "Held at conviction 4; no entry price applies to a holding at the buy bar."
}
```
