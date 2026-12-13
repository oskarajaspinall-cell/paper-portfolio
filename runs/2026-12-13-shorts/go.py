"""Owner 2026-12-13: short evaluations for the 10 best short-screen candidates (SHADOW ONLY)."""
import sys, json, datetime as dt
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "scripts")
from common import Ticker
import shadow_shorts as S
ROOT = Path("."); run = ROOT / "runs/2026-12-13-shorts"
logf = open(run / "run.log", "a")
def log(m): logf.write(f"[{dt.datetime.now():%H:%M:%S}] {m}\n"); logf.flush()
cands = json.load(open("reports/short-screen/2026-12-12.json"))["candidates"]
def fresh(t):
    d = sorted((ROOT / "research" / Ticker(t).slug).glob("*-short-evaluation.md"))
    return d and d[-1].name[:10] >= "2026-11-13"
pick = [c for c in sorted(cands, key=lambda c: -c["confidence"])
        if not any("restricted" in g for g in c.get("guards") or []) and not fresh(c["ticker"])][:10]
log("picked " + ", ".join(f"{c['ticker']}({c['confidence']})" for c in pick))
def one(c):
    try:
        d, p = S.evaluate(c, "2026-12-13", log)
        log(f"== {c['ticker']}: {d and d.get('decision')} {d and d.get('conviction')} -> {p}")
        return c["ticker"], d and d.get("decision"), d and d.get("conviction"), p
    except Exception as e:
        log(f"!! {c['ticker']} failed: {str(e)[-200:]}"); return c["ticker"], None, None, None
with ThreadPoolExecutor(3) as ex:
    res = list(ex.map(one, pick))
json.dump(res, open(run / "results.json", "w"), indent=1)
log("done")
