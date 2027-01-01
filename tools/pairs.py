"""Recompute the six matched comparisons from the final-prompt study."""
from collections import Counter
import json


def require(ok, label):
    if not ok:
        raise ValueError(label)


def load(folder, name):
    return json.loads((folder / (name + ".json")).read_text(encoding="utf-8"))


def review(folder):
    runs = load(folder, "runs")
    pairs = load(folder, "pairs")
    ids = {f"{task}-{level}-{arm}" for task in "ABC"
           for level in ("low", "high") for arm in ("base", "guide")}
    by_id = {x["case"]: x for x in runs}
    require(len(runs) == 12 and set(by_id) == ids, "case set")
    totals = {False: Counter(), True: Counter()}
    fields = set(runs[0]) - {"case", "task", "effort", "guided"}
    for r in runs:
        key = r["case"]
        require(key == "-".join((r["task"], r["effort"], "guide" if r["guided"] else "base")), key)
        require(r["total"] == r["cached"] + r["fresh"] + r["output"], key + " tokens")
        require(r["requests"] == r["commands"] + 1, key + " request count")
        require(r["python"] == r["probes"] + r["exports"] + r["comparisons"], key + " launches")
        require(r["comparisons"] == int(r["task"] == "C") and r["exports"] == int(r["task"] != "A"), key + " actions")
        require(all(r[k] >= 0 for k in fields) and r["passed"] == 1, key + " outcome")
        require(not any(r[k] for k in ("errors", "retries", "rework", "silent", "repeat_result")), key + " incident")
        totals[r["guided"]].update({k: r[k] for k in fields})
    require(len(pairs) == 6 and {p[s] for p in pairs for s in ("base","guide")} == ids, "six distinct pairs")
    for p in pairs:
        a,b = by_id[p["base"]], by_id[p["guide"]]
        require(not a["guided"] and b["guided"] and a["task"] == b["task"] and a["effort"] == b["effort"], "matching")
        delta = {k: round(b[k]-a[k], 4) for k in fields}
        require(delta == p["difference"], "paired deltas")
    a, b = totals[False], totals[True]
    require([a["total"],b["total"]] == [837762,804535], "arm totals")
    require([a["probes"], b["probes"], b["partial_probe_overlap"]] == [0,5,1], "probes")
    require(sum(p["difference"]["total"] > 0 for p in pairs) == 5, "direction")
    require(sum(r["prior_hint"] for r in runs) == 2, "context flags")
    return a,b
