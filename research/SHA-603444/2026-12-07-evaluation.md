# Evaluation: G-bits Network Technology (SHA:603444) — 2026-12-07
## Bear case
G-bits is a hit-driven developer: fiscal ROIC swung from 145.3% in FY2022 to 63.8% in FY2024 and back to 153.1% in FY2025, so today's peak-like returns may not last [Certain]. The rolling data already show slippage: ROIC is 36.4pp below its 2-year high of 203.2% and FCF margin is down 2.9pp in the last 12 months, 6.1pp below its 2-year high [Certain]. If the current titles decay without a replacement, earnings fall and the low P/E is a value trap [Likely]. The price is 13.7% below its 200-day average with 3-month momentum of -21.5%, so the market is selling ahead of something we cannot see; no news is listed [Certain]. Chinese game licensing and minors' playtime rules remain an unquantified regulatory overhang [Guessing]. No segment or title split is published, so concentration cannot be measured [Certain].
## Bull case
This is an exceptional, net-cash business: TTM ROIC 166.8%, gross margin 94.2%, operating margin 40.5%, FCF/NI 131.8%, net debt/EBITDA -1.88x, Altman Z 11.70 [Certain]. Operating margin rose 1.6pp in the last year and FCF margin is 13.0pp higher over three years, so the recent FCF dip looks like timing, not erosion [Likely]. The price is extreme: P/E 10.7x, EV/EBITDA 6.3x and P/FCF 8.1x all sit below their 5-year minimums and below the peer median, with a 12.37% FCF yield [Certain]. The reverse DCF implies revenue falling 8.2% in year 1, while the mechanical base fair value is 461.14 CNY against a 314.00 close [Certain]. Insiders own 44.13%, aligning management with shareholders [Certain]. Even a fading hit cycle leaves a large cash cushion [Likely].
## Decision
```json
{
  "ticker": "SHA:603444",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "FCF margin fell 2.9pp in the last 12 months (42.4% -> 39.5%) and operating margin is -1.1pp over 3 years, but operating margin rose 1.6pp in the last year and FCF margin is +13.0pp over 3 years with FCF/NI 131.8% [RA-T, IS-T, CF-T]: cash-timing and hit-cycle noise with a net-cash balance sheet, not lost economics.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Hit decay: the current titles fade without a successful new release, pulling earnings back toward FY2024 returns (ROIC 63.8%). Chinese games regulation (licensing, minors' playtime) is the second risk; the macro overlay finds no verified adverse country event and the 3.5% CNY premium is already in fair value, so country risk is not the key risk.",
    "veto": null
  },
  "thesis": "A net-cash Chinese game developer with exceptional returns and cash conversion trades below its own 5-year minimum P/E, EV/EBITDA and P/FCF at a 12.37% FCF yield, pricing a revenue decline its rising operating margin does not show.",
  "rationale": "Quality, balance sheet and valuation are all strong; the risk is hit concentration, reflected in a base target below the mechanical fair value.",
  "price_at_decision": 314.00,
  "price_date": "2026-12-04",
  "research_note": "research/SHA-603444/2026-12-07.md",
  "triggers": [
    {"text": "TTM gross margin falls below 88%, near the FY2024 level of 87.9%, signalling a weaker title mix or higher channel costs.", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 88}},
    {"text": "TTM operating margin falls below 30%, under the FY2024 trough of 31.9%, showing the hit cycle is fading.", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 30}},
    {"text": "TTM ROIC falls below 60%, under the FY2024 trough of 63.8%, showing returns are breaking down.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 60}},
    {"text": "TTM FCF margin falls below 25%, under the FY2023 low of 27.0%, showing cash generation is breaking down.", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 25}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 560.44, "basis": "Current titles hold and a new release lands, so the price reaches the mechanical bull fair value of 560.44 [IS,BS,CF,RA,ST,HI]."},
    "base": {"probability": 0.5, "target_price_12m": 420, "basis": "Flat earnings and a partial re-rating toward the 5-year minimum P/E of 15.4x [RA], set below the mechanical base of 461.14 because hit-driven earnings deserve a discount to own history (bear case)."},
    "bear": {"probability": 0.25, "target_price_12m": 260, "basis": "Hit decay pulls returns back toward FY2024 levels (ROIC 63.8%, operating margin 31.9%) [RA,IS] while the P/E stays near today's 10.7x, below the mechanical bear of 343.02 which assumes no earnings reset."}
  },
  "replaces": "HKG:9999",
  "replacement_reason": "Cash sits near the 1.5% floor and China/HK exposure is near its 25% cap (owner rule: the caps), so the buy must free China room. HKG:9999 is the same Chinese games exposure and regulatory risk; G-bits is net cash with higher returns, trades below its own 5-year minimum on P/E, EV/EBITDA and P/FCF, and offers +46.9% to base fair value."
}
```
