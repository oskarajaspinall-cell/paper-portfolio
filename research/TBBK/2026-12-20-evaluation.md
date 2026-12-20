# Evaluation: The Bancorp, Inc. (TBBK) — 2026-12-20
## Bear case
TBBK depends on a few fintech partners: Fintech Solutions supplies 96.4% of deposits [company-reported] (https://www.sec.gov/Archives/edgar/data/1295401/000162828026070894/tbbk-20260930.htm), and the Q3 call flags a Chime transition [Likely]. Losing one large program hits deposits, fees and the funding for lending together [Likely]. FCF margin fell from 49.8% to 38.5% over the last 12 months, 11.8pp below its 2-year high. That fits a business going through a partner transition and a restructuring (exiting small-business lending, staff cuts) as well as bank cash-flow timing [Likely]. Earnings quality is softer than reported: Q3 tax was cut by purchased tax credits [company-reported], the Piotroski F-score is 3, and book value per share fell despite heavy buybacks done well above today's price [Certain]. Short interest of 10.63% is rising [Certain]. The price is 19.2% below its 200-day average and down 33.1% in 12 months, so the market doubts guidance [Certain].
## Bull case
This is a very profitable bank. ROE is 33.0% TTM, up from 17.9% in FY2021, and net margin is 44.6% [Certain]. Yet P/E of 8.0x sits below its own 5y minimum of 10.8x and below the 9.2x peer median, P/FCF of 8.7x is below its 5y range, and the FCF yield is 11.46% [Certain]. The reverse DCF implies revenue shrinking 8.7% in year 1. Management guides core EPS of $5.95–$6.05 for 2026, rising to $7.00–$7.20 in 2027 and $8.00–$8.20 in 2028, after accounting for the Chime transition (https://stockanalysis.com/stocks/tbbk/transcripts/721346-q3-2026/) [Likely]. A charter plus embedded payment infrastructure is costly for partners to replace [Likely]. New wins such as Uber's driver credit line show the platform still attracts partners [Likely]. Buybacks have cut the share count 10.94% YoY [Certain]. Base fair value is 61.44 against a 45.26 close [Certain].
## Decision
```json
{
  "ticker": "TBBK",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A high-ROE fintech sponsor bank priced below its own 5y P/E floor, whose returns depend on keeping its partner base through the Chime transition.",
  "rationale": "Scorecard gives 3: high and rising ROE and a below-history P/E, but the value-blend upside sits just under the top band and partner concentration through the Chime transition is a real risk. Good but not compelling; no position.",
  "price_at_decision": 45.26,
  "price_date": "2026-12-18",
  "research_note": "research/TBBK/2026-12-20.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "Only FCF margin is falling (49.8% to 38.5% TTM) while ROE (33.0%) and net margin (44.6%) rise; the drop coincides with a guided restructuring and partner transition, and management still guides core EPS growth to 2027-2028 (https://stockanalysis.com/stocks/tbbk/transcripts/721346-q3-2026/); bank cash-flow lines are timing-sensitive.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "Partner concentration: Fintech Solutions supplies 96.4% of deposits [company-reported], and a failed Chime transition or another large partner leaving would break the 2027 guidance; the guidance already allows for Chime, so medium likelihood.",
    "veto": null
  },
  "triggers": [
    {"text": "ROE (TTM) falls below 25%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 25}},
    {"text": "Net (profit) margin falls below 38%.", "check": {"source": "statistics", "field": "profitMargin", "op": "<", "value": 38}},
    {"text": "2026 core EPS is reported below the guided $5.95-$6.05 range, or the 2027 core EPS baseline of $7.00-$7.20 is cut, per the company's earnings release."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 69.0, "basis": "The Chime transition goes as guided and P/E recovers to its 5y median 12.2x [RA] on TTM earnings, near the bull fair value 70.06 [fact sheet]."},
    "base": {"probability": 0.45, "target_price_12m": 56.0, "basis": "Guidance holds but partner doubts linger; P/E rises only partway toward its 5y minimum 10.8x [RA], below the base fair value 61.44 because the P/B+ROE method gives just 46.76 [fact sheet]."},
    "bear": {"probability": 0.3, "target_price_12m": 36.0, "basis": "A partner loss or guidance cut pushes valuation toward the P/B+ROE bear value 32.02 [fact sheet], with FCF margin staying under its 2-year high [CF-T]."}
  },
  "entry_price": 44.0,
  "entry_basis": "Price at which the value blend (base fair value 61.44 and the scenario expected value) clears the scorecard 30% upside band, lifting the same evidence to conviction 4; just above the 52-week low 43.43 [HI]. Base fair value x 0.85 sits above the current price, so it cannot be used.",
  "replaces": null,
  "replacement_reason": null
}
```
