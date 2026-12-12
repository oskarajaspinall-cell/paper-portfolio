# Evaluation: CF Industries Holdings (CF) — 2026-12-12
## Bear case
CF earns a commodity spread, and TTM returns sit near a cyclical high: ROIC 26.4% against 15.4% in FY2024 [Certain]. The 3-year changes in ROIC, ROCE and operating margin are all falling, so the latest-year rise (ROCE 16.6% to 20.8%) may be a peak, not a new level [Likely]. FCF margin is 4.2pp below its 2-year high and FCF conversion fell to 95.4% as Blue Point capex and the Faustina purchase absorb cash [Certain]; buybacks at high earnings risk destroying value [Likely]. The price is below its 50- and 200-day averages with 3-month momentum of -19.6% and no single company-specific cause found [Certain]; the market may be pricing a nitrogen-price downturn (reverse DCF implies -17.3% year-1 revenue) that the mechanical through-cycle DCF ignores [Likely]. The EV/EBITDA method's base of 140.42 is far below the blended 192.32 [Certain].
## Bull case
The market already discounts a sharp downturn: the reverse DCF implies -17.3% year-1 revenue growth while Q3 ran at 97% ammonia utilisation and management sees constructive nitrogen markets into 2027 [Likely]. P/E 7.5x and EV/EBITDA 4.2x sit at the 22% and 25% points of their 5y ranges and roughly 40-47% below peers; FCF yield is 13.29% [Certain]. The balance sheet is very strong (net debt/EBITDA 0.21x, Altman Z 3.15, Piotroski 7) [Certain], so a trough is survivable and buybacks (shares -7.59% YoY) compound per-share value [Likely]. Low-cost North American gas and scale are a durable cost advantage [Likely]. Even the EV/EBITDA method's base of 140.42 and the bear fair value of 114.22 are above the 107.03 close [Certain]. Faustina and projects adding mid-cycle EBITDA extend growth with cash, not debt [Likely].
## Decision
```json
{
  "ticker": "CF",
  "decision": "BUY",
  "position_type": "CORE",
  "conviction": 4,
  "thesis": "A low-cost nitrogen producer with a near net-cash balance sheet, priced for a sharp downturn its Q3 results do not yet show.",
  "rationale": "Scorecard conviction 4: cheap against its own history and peers, strong balance sheet, and cyclical declines that are temporary. Earnings near a cyclical high hold it at 4, not 5. Python sizes it; cash is at the floor, so it replaces ZTS, a conviction-3 holding below the buy bar.",
  "price_at_decision": 107.03,
  "price_date": "2026-12-11",
  "research_note": "research/CF/2026-12-12.md",
  "new_evidence": {"type": "price_move", "text": "Since the 2026-11-15 AVOID the price has fallen by more than a tenth to 107.03 (2026-12-11) with no company-specific cause found; the cash-funded Faustina acquisition (2026-11-24) is small against the market cap."},
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year falls in ROIC, ROCE and operating margin measure from the 2022 nitrogen peak (ROIC 51.0% FY2022 [RA]); the last 12 months are rising (ROIC +7.3pp, operating margin +6.6pp [RA-T, IS-T]) and the FCF margin dip reflects Blue Point capex (note section 5) with net debt/EBITDA 0.21x [RA]: a cyclical normalisation with the balance sheet intact, not lost share.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "A fall in nitrogen prices relative to North American gas compresses the spread from a cyclical high (TTM ROIC 26.4% vs 15.4% in FY2024 [RA]); plausible within 12 months but already partly priced (reverse DCF -17.3%). Macro overlay is context with no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "Gross margin TTM falls below 36%", "check": {"source": "statistics", "field": "grossMargin", "op": "<", "value": 36}},
    {"text": "ROIC TTM falls below 15%", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 15}},
    {"text": "Net debt / EBITDA rises above 1.5x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 1.5}},
    {"text": "FCF margin TTM falls below 18%", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 18}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 192.32, "basis": "Nitrogen stays constructive into 2027 (Q3 call transcript) and the price re-rates to the mechanical base fair value 192.32 [IS,BS,CF,RA]."},
    "base": {"probability": 0.5, "target_price_12m": 140.42, "basis": "EV/EBITDA returns toward its 5y median 5.7x [RA] on moderating EBITDA, the EV/EBITDA method's base of 140.42; below the blended base because TTM earnings sit above mid-cycle."},
    "bear": {"probability": 0.25, "target_price_12m": 76.39, "basis": "Nitrogen spread normalises toward FY2024 returns (ROIC 15.4% [RA]) and the EV/EBITDA method's bear of 76.39 applies."}
  },
  "replaces": "ZTS",
  "replacement_reason": "ZTS is held at conviction 3, below the buy bar, while CF scores conviction 4 with a larger value-blend upside; cash sits at the floor, so the buy needs the cash from a sale."
}
```
