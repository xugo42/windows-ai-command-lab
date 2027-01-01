"""Rebuild the reported comparisons offline, with Python 3.12 and its standard library."""
import hashlib
from collections import Counter
from pathlib import Path
from pairs import load, require, review

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def table(name):
    return load(DATA, name)


def check_manifest():
    manifest = table("checksums")
    expected = {p.relative_to(ROOT).as_posix() for section in ("data", "prompts", "examples", "tools", "figures")
                for p in (ROOT / section).iterdir() if p.is_file() and p.name != "checksums.json"}
    require(expected == set(manifest), "File list differs from the snapshot")
    for key, checksum in manifest.items():
        raw = (ROOT / key).read_bytes().replace(b"\r\n", b"\n")
        require(hashlib.sha256(raw).hexdigest() == checksum, key)
    for name, count in (("195",195), ("272",272), ("project",152), ("reminder",86)):
        s = (ROOT / "prompts" / (name + ".zh-CN.txt")).read_text(encoding="utf-8")
        require(len(s.strip()) == count, name + " character count")


def total(rows, field):
    return sum(row[field] for row in rows)


def check_tokens(rows):
    for r in rows:
        require(all(r[k] >= 0 for k in ("cached", "fresh", "output")), "negative usage")
        require(r["cached"] + r["fresh"] + r["output"] == r["total"], "token accounting")


def check_runs():
    replay = table("01-replay")
    require(len(replay) == 12 and total(replay, "attempts") == 72, "included replays")
    direct = {r["mode"]:r for r in replay if r["task"] == "direct"}
    require(len(direct) == 5 and all(r["attempts"] == 6 for r in replay), "replay arms")
    require(direct["git-bash"]["false_success"] == 6 and direct["git-bash"]["args_ok"] == 0, "Git Bash")
    require([direct[k]["all_ok"] for k in ("git-bash-selective", "niubash", "fauxnix-5.1", "fauxnix-7.7")] == [6,6,0,0], "direct")
    require(next(r for r in replay if r["mode"] == "niubash" and r["task"] == "free")["all_ok"] == 2, "free")
    print("1  Git Bash direct arguments: 0/6 default, 6/6 selective")

    rows = table("02-synthetic")
    check_tokens(rows)
    require(len(rows) == total(rows, "first") == 42 and total(rows, "commands") == 302, "phase 2")
    for batch, arm, n, errors, retries in (("main","base",15,13,13), ("main","guide",15,29,28),
                                          ("followup","base",6,8,7), ("followup","guide",6,1,2)):
        subset = [r for r in rows if (r["batch"],r["arm"]) == (batch,arm)]
        require((len(subset),total(subset,"errors"),total(subset,"retries")) == (n,errors,retries), batch + arm)
    require(total(rows,"masked") == 23, "masked incidents")
    print("2  Incidents in separate batches: 13 vs 29 and 8 vs 1")

    rows = table("03-projects")
    check_tokens(rows)
    require(len(rows) == total(rows, "first") == 45, "phase 3")
    require(sum(r["extra_check"] is not None for r in rows) == 9, "follow-up scope")
    for arm, faults, retries, passed in (("base",57,53,13), ("long",36,35,13), ("short",31,31,12)):
        s = [r for r in rows if r["arm"] == arm]
        require(len({r["block"] for r in s}) == len(s) == 15, arm)
        require((total(s,"errors"), total(s,"retries"), sum(r["extra_check"] is not False for r in s))
                == (faults,retries,passed), arm + " expanded")
    print("3  45/45 scheduled passes, 38/45 including the added check")

    incidents = table("04-incident-counts")
    counts = incidents["incidents"]
    require(sum(counts.values()) == total(rows,"errors") == 124 and counts["executor"] == 47, "incidents")
    require((incidents["retries"],incidents["retry_errors"]) == (total(rows,"retries"),41), "retries")
    require(incidents["commands"] == total(rows,"commands") == 764, "phase 3 commands")
    rows = table("04-environments")
    check_tokens(rows)
    require(len(rows) == total(rows,"first") == 24, "original environment")
    for arm,n in (("base",8),("fixed",6),("project",8)):
        s = [r for r in rows if r["arm"] == arm]
        require(total(s,"portable") == n and len(s) == 8, arm)
    for r in rows:
        values = r["environment_pass_counts"]
        require(len(values) == 4 and all(0 <= v <= 5 for v in values) and (values == [5]*4) == r["portable"], "migration")
    require(sum(sum(r["environment_pass_counts"]) for r in rows) == 465, "environment checks")
    print("4  Cross-environment scripts: 8/8, 6/8, 8/8")

    held = table("05-holdout")
    require(Counter(r["label"] for r in held) == {"fault":14, "reasonable":24, "uncertain":6}, "holdout")
    faults = [r for r in held if r["label"] == "fault"]
    ok = [r for r in held if r["label"] == "reasonable"]
    require((total(faults,"suggest_stop"),total(faults,"after"),total(ok,"after")) == (4,13,4), "screening")
    require(total(held,"suggest_stop") == 4 and total(held,"warn") == 6, "preflight")
    fixtures = table("05-artifacts")
    require(len(fixtures) == 18 and total(fixtures,"expected") == 11 and all(x["expected"] == x["flagged"] for x in fixtures), "fixtures")
    rows = table("05-pairs")
    check_tokens(rows)
    pilot = [r for r in rows if r["batch"] == "pilot"]
    repeat = [r for r in rows if r["batch"] == "repeat"]
    require(len(pilot) == len(repeat) == 4 and total(pilot,"read_rehearsal") == 3 and not total(repeat,"read_rehearsal"), "source exposure")
    for arm in ("base","feedback"):
        s = [r for r in repeat if r["arm"] == arm]
        require(len(s) == total(s,"first") == total(s,"errors") == total(s,"retries") == 2, "repeat")
    for task, delta in ((None,-22.83), ("subtitles",11.60)):
        a,b = [sum(r["total"] for r in repeat if r["arm"] == arm and task in (None,r["task"])) for arm in ("base","feedback")]
        require(round((b/a-1)*100,2) == delta, "repeat delta")
    print("5  Stop suggestions on faults: 4/14. After execution: 13/14, false alarms 4/24")

    rows = table("06-pairs")
    check_tokens(rows)
    require(len(rows) == total(rows,"first") == total(rows,"old_hint") == 4, "phase 6")
    require(total(rows,"checks") == 18 and total(rows,"deviation") == 2, "checks")
    print("6  Four first passes, four prior-context hints")

    h = table("astra-history")
    check_tokens([h])
    require([h[k] for k in ("sessions","turns","commands","nonzero","syntax","diagnostic_with_zero")] == [52,660,10135,525,7,16], "history")
    print(f"History  {100*h['nonzero']/h['commands']:.2f}% nonzero across {h['commands']:,} commands (aggregate)")
    small = table("astra-195")
    check_tokens(small)
    require(len(small) == total(small,"first") == 4 and total(small,"total") == 592531, "195")
    require(all(r["requests"] == 4 and r["commands"] == 3 and r["checks"] == 8 for r in small), "195 work")
    print("195  Four first passes. Each used 3 commands and 4 requests.")
    a,b = review(DATA)
    for row in table("pairs"):
        d = row["difference"]
        print(f"272  {row['base'][:-5]:8} {d['total']:+8,} tokens  {d['seconds']:+7.3f} s")
    for arm in (a,b):
        print("Arm totals:", {k:round(arm[k],3) for k in ("passed","commands","requests","probes","seconds","cached","fresh","output","total")})
    require(b["total"]-a["total"] == -33227 and round(b["seconds"]-a["seconds"],3) == -0.161, "net")
    print("All offline checks passed.")


if __name__ == "__main__":
    check_manifest()
    check_runs()
