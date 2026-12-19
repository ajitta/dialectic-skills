"""Compare one label's graded trials with the stored trials of the released text, per assertion, and give the gate.

usage: python tools/evals/report.py <skill> <task> <label> [--released LABEL]

The released label defaults to the newest vX.Y.Z tag. Void and ungraded trials are left out and counted.
The gate (docs/authoring/judging.md) looks at assertions with role regression only:
- before the rerun (either side under 5 trials), an assertion is FLAGGED when the released text meets it in every
  stored trial and the new text misses it in at least one: run the task three more times with both texts;
- once both sides have 5 trials or more, taking the last 5 of each, it FAILS when the new text misses it in at least
  4 of 5 and the released text meets it in at least 4 of 5, and passes otherwise.
Capability and fault-<n> assertions are reported as rates and do not gate.
Exit 0 when the gate passes, 1 when it fails, 3 when an assertion is flagged or the released side has no graded
trials.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cli  # noqa: E402
import tasks  # noqa: E402
from grade import trials_of  # noqa: E402

NL = "\n"
FIVE = 5


def verdicts(folder):
    """{assertion id: [verdicts in trial order]} of the graded trials that count, and the numbers left out."""
    out, void, ungraded = {}, 0, 0
    for _, path in trials_of(folder):
        with open(os.path.join(path, "record.json"), encoding="utf-8") as f:
            if json.load(f).get("void"):
                void += 1
                continue
        gpath = os.path.join(path, "grades.json")
        if not os.path.isfile(gpath):
            ungraded += 1
            continue
        with open(gpath, encoding="utf-8") as f:
            for k, g in json.load(f)["grades"].items():
                out.setdefault(k, []).append(g["verdict"])
    return out, void, ungraded


def gate(released, new):
    """The verdict on one regression assertion: pass, flag, fail or no baseline."""
    if not released:
        return "no baseline"
    if len(released) >= FIVE and len(new) >= FIVE:
        r, n = released[-FIVE:], new[-FIVE:]
        return "fail" if n.count("missed") >= 4 and r.count("met") >= 4 else "pass"
    if all(v == "met" for v in released) and "missed" in new:
        return "flag"
    return "pass"


def rate(vs):
    if not vs:
        return "-"
    extra = [("%d missed" % vs.count("missed")) if vs.count("missed") else "",
             ("%d unknown" % vs.count("unknown")) if vs.count("unknown") else ""]
    extra = [x for x in extra if x]
    return "%d/%d met%s" % (vs.count("met"), len(vs), (" (" + ", ".join(extra) + ")") if extra else "")


def report(items, released, new):
    """The table and the overall verdict."""
    rows = ["| assertion | role | kind | released | new | gate |", "|---|---|---|---|---|---|"]
    gates = []
    for a in items:
        r, n = released.get(a["id"], []), new.get(a["id"], [])
        g = gate(r, n) if a["role"] == "regression" else "reported"
        if a["role"] == "regression":
            gates.append(g)
        rows.append("| %s | %s | %s | %s | %s | %s |" % (a["id"], a["role"], a["kind"], rate(r), rate(n),
                                                       g.upper() if g in ("fail", "flag") else g))
    if "fail" in gates:
        overall = "fail"
    elif "flag" in gates:
        overall = "flag"
    elif "no baseline" in gates:
        overall = "none"
    else:
        overall = "pass"
    return NL.join(rows), overall


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split(NL)[0])
    ap.add_argument("skill")
    ap.add_argument("task")
    ap.add_argument("label")
    ap.add_argument("--released", help="the label of the released text's stored trials")
    ap.add_argument("--evals")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        home = tasks.evals_home(a.evals)
        items = tasks.assertions(tasks.task_dir(home, a.skill, a.task))
        if not a.released:
            import run
            a.released = run.released_tag()
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    base = os.path.join(home, "results", a.skill, a.task)
    r, rv, ru = verdicts(os.path.join(base, a.released))
    n, nv, nu = verdicts(os.path.join(base, a.label))
    table, overall = report(items, r, n)
    print("%s / %s: %s against %s" % (a.skill, a.task, a.label, a.released))
    print("left out: released %d void, %d ungraded; new %d void, %d ungraded" % (rv, ru, nv, nu))
    print(table)
    print({"pass": "gate: pass",
           "fail": "gate: FAIL (the new text misses in at least 4 of 5 where the released meets in at least 4 of 5)",
           "flag": "gate: FLAGGED (run this task three more times with both texts, grade, and report again)",
           "none": "gate: NO BASELINE (run and grade the released text on this task first)"}[overall])
    return {"pass": 0, "fail": 1, "flag": 3, "none": 3}[overall]


if __name__ == "__main__":
    sys.exit(main())
