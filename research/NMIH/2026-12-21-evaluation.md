# Evaluation: NMI Holdings, Inc. (NMIH) — 2026-12-21
## Bear case
The whole franchise rests on GSE demand for private MI. The new 10-Q adds risk language on GSE reform and an October executive order that lets the FHFA direct a pilot for earlier MI cancellation on future loans [Certain]. If that reaches existing loans, the insured book shrinks and premiums fall [Guessing]. Returns are already easing: rolling ROIC 13.7% is 2.4pp below its 2-year high of 16.1% and 0.8pp below a year ago, and the 3-year change is -2.6pp [Certain]. The 10-Q shows claims severity rising on newer, lower-equity vintages and persistency lower year on year [Certain]: credit is normalising from a benign base and could keep pushing returns down [Likely]. The price is below both its 50-day and 200-day averages and 9.6pp behind SPY over 3 months [Certain]. The mechanical fair value is flagged unreliable (methods disagree 2.0x), so the apparent discount is not proof of value [Certain].

## Bull case
This is a cheap, cash-generative compounder. P/E 7.2x sits below its 5y median of 8.1x and a peer median of 8.5x; P/B 1.0x is below its 5y minimum of 1.1x; FCF yield is 15.44% [Certain]. ROE 15.1% and ROIC 13.7% TTM are still solid and flat on five years [Certain]. FCF conversion has stayed above 100% in every fiscal year shown, net debt/EBITDA is 0.79x and falling, and shares fell 3.21% YoY on buybacks [Certain]. Primary insurance-in-force is at a record $229.7B per the Q3 call summary, with new reinsurance cover through 2030 [Likely]. The return easing looks like credit normalisation with the balance sheet intact, not lost share [Likely]. The FHFA pilot applies to future loans and details are not issued [Certain]; if it stays narrow, the policy discount can close toward the P/E-based value of 41.02 [Likely]. Beta is 0.53 [Certain].

## Decision
```json
{
  "ticker": "NMIH",
  "decision": "AVOID",
  "position_type": "CORE",
  "conviction": 3,
  "thesis": "A cheap, cash-generative US mortgage insurer whose discount reflects unresolved FHFA/GSE policy risk and easing returns as credit normalises.",
  "rationale": "Valuation is undemanding and the balance sheet strong, but returns are easing, the price is in a downtrend, and an unresolved FHFA/GSE policy change could shrink the insured book. The scorecard does not reach the buy bar; cash is acceptable.",
  "price_at_decision": 36.86,
  "price_date": "2026-12-18",
  "research_note": "research/NMIH/2026-12-21.md",
  "scorecard": {
    "decline_cause": "temporary",
    "decline_evidence": "ROIC is 2.4pp below its 2-year high [RA-T] as the 10-Q shows claims severity rising on newer vintages and lower persistency (https://www.sec.gov/Archives/edgar/data/1547903/000154790326000045/nmih-20260930.htm): credit normalising from a benign base, while insurance-in-force is at a record and net debt/EBITDA keeps falling [BS,IS], so not lost share or a broken model.",
    "moat": "narrow",
    "key_risk": "medium",
    "key_risk_text": "FHFA/GSE policy: the October executive order lets the FHFA pilot earlier MI cancellation on future loans (10-Q); an extension to existing loans or reduced GSE reliance on private MI would shrink the book and break the thesis. Details are unissued, so the probability is moderate. Macro overlay is context only, no adverse country risk.",
    "veto": null
  },
  "triggers": [
    {"text": "ROIC TTM falls below 11%, showing loss normalisation is eroding returns structurally.", "check": {"source": "statistics", "field": "roic", "op": "<", "value": 11}},
    {"text": "ROE TTM falls below 12%.", "check": {"source": "statistics", "field": "roe", "op": "<", "value": 12}},
    {"text": "Share count stops shrinking (YoY change turns positive), signalling capital returns are no longer funded.", "check": {"source": "statistics", "field": "sharesgrowthyoy", "op": ">", "value": 0}},
    {"text": "An FHFA/GSE action extends MI cancellation to existing loans or cuts GSE reliance on private MI, per the 10-Q or company releases."}
  ],
  "scenarios": {
    "bull": {"probability": 0.25, "target_price_12m": 44.23, "basis": "Policy overhang fades and P/B re-rates from 1.0x to its 5y median 1.2x [RA] on current book."},
    "base": {"probability": 0.5, "target_price_12m": 41.47, "basis": "P/E returns to its 5y median 8.1x [RA] from 7.2x on flat TTM earnings, close to the P/E method's 41.02; the P/B+ROE method is ignored as the blend is flagged unreliable."},
    "bear": {"probability": 0.25, "target_price_12m": 30.72, "basis": "FHFA cancellation risk widens and rising claims severity (10-Q) push P/E to its 5y low 6.0x [RA]."}
  },
  "entry_price": 31.5,
  "entry_basis": "Near the bear scenario: P/E toward its 5y low of 6.0x [RA] would give enough discount on the same evidence; the base fair value less 15% sits above the price because the blend is unreliable."
}
```
