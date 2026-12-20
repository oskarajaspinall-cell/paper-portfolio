# Evaluation: Vista Energy (BMV:VISTA.A) — 2026-12-20
## Bear case
Vista is a price-taking oil producer with essentially all operations in Argentina [Likely]; its returns follow Brent and Argentine policy, not a durable edge. ROIC is 11.4pp below its 2-year high of 28.6% and operating margin 9.4pp below 46.9% [Certain]: the three-year decline is the oil cycle passing through, and 2027 guidance assumes $80 Brent [Certain]. FCF only turned positive in the last 12 months (16.4% TTM after -26.6% in FY2025), so one quarter of capex or a weaker crude price can reverse it [Likely]. Shares rose 4.98% YoY (dilution) and net debt / EBITDA went from 0.45x to 1.16x [Certain]. At P/E 7.9x, near peers and its own median, the price builds in no discount for Argentine export, FX-control or RIGI risk [Likely]. No mechanical fair value exists, and the price is 13.7% below its 200-day average, so neither a discount nor trend strength supports it [Certain].
## Bull case
Tier-one Vaca Muerta acreage gives an 82.5% gross margin and 37.6% operating margin TTM [Certain]. Rolling-12-month figures all improved: ROIC +2.5pp, operating margin +4.3pp, FCF margin from -31.1% to 16.4% [Certain]. The Q3 call reported record production and leverage falling to 1.12x, with buybacks planned [Likely]. The stock trades at EV/EBITDA 3.7x and an FCF yield of 10.86% [Certain], so if growth continues and Brent holds, rising earnings can carry the price even without a re-rating [Likely]. Piotroski F 7 [Certain].
## Decision
```json
{
  "ticker": "BMV:VISTA.A",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 2,
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "The 3-year falls in ROIC and operating margin come from the oil-price cycle and the FY2025 growth-capex/acquisition phase; the last 12 months reversed them (ROIC 14.8% -> 17.3%, operating margin 33.3% -> 37.6%, FCF margin -31.1% -> 16.4% [RA-T, IS-T, CF-T]) with leverage at 1.16x [BS,IS].",
    "moat": "none",
    "key_risk": "medium",
    "key_risk_text": "A fall in Brent below the $80 guidance assumption compressing margins and FCF while capex stays high. Argentine country risk (export rules, FX controls, RIGI) is the second risk, not the key one: the macro overlay finds nothing verified changed, revenue is USD export-parity, and the price shows no visible Argentina discount to price in.",
    "veto": null
  },
  "thesis": "A low-cost Vaca Muerta producer whose FCF has just recovered, priced at peer multiples with no discount for its single-country, oil-price exposure.",
  "rationale": "Quality is real but cyclical and Argentina-concentrated, with no moat beyond acreage cost. With no computable fair value and the price below its 200-day average, neither a discount nor trend strength supports a buy; scenario expected value is close to the price. The scorecard lands below the buy bar.",
  "price_at_decision": 1016.00,
  "price_date": "2026-12-18",
  "research_note": "research/BMV-VISTA.A/2026-12-20.md",
  "triggers": [
    {"text": "ROIC falls below 10% TTM", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 10}},
    {"text": "Operating margin falls below 25% TTM", "check": {"source": "statistics", "field": "operatingMargin", "op": "<", "value": 25}},
    {"text": "Net debt / EBITDA rises above 2.0x", "check": {"source": "statistics", "field": "debtEbitda", "op": ">", "value": 2.0}},
    {"text": "FCF margin turns negative again outside a stated growth-capex phase", "check": {"source": "statistics", "field": "fcfMargin", "op": "<", "value": 0}}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 1400, "basis": "Brent holds near the $80 guidance and the P/E re-rates toward its 5y max 10.9x [RA] on TTM earnings, near the 52-week high 1,425.00 [HI] (macro overlay macro_bull)."},
    "base": {"probability": 0.45, "target_price_12m": 1050, "basis": "P/E stays near 7.9x [RA] as guided 2027 production growth (Q3 call, https://stockanalysis.com/quote/bmv/VISTA.A/transcripts/710072-q3-2026/) offsets dilution of 4.98% YoY [ST]; no mechanical fair value exists [data unavailable], so this is set from the own-history multiple."},
    "bear": {"probability": 0.30, "target_price_12m": 670, "basis": "Brent falls below $80 and Argentine risk widens, de-rating P/E toward its 5y low 5.2x [RA]; bear weight raised slightly for the macro overlay's small tilt toward bear (research/BMV-VISTA.A/2026-12-20-macro.md)."}
  },
  "entry_price": null,
  "entry_basis": "Price is not the main obstacle: the score is held down by no moat and single-country commodity exposure, and the fact sheet has no computable fair value to anchor a margin of safety; a lower price alone would not make this conviction 4.",
  "replaces": null,
  "replacement_reason": null
}
```
