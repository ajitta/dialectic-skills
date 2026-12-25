"""Compare one label's graded trials with the stored trials of the released text, per assertion, and give the gate.

usage: python tools/evals/report.py <skill> <task> <label> [--released LABEL]

The released label defaults to the newest vX.Y.Z tag. Void trials are left out and counted. The gate
(docs/authoring/judging.md) looks at assertions with role regression only:
- before the rerun (either side under 5 trials), an assertion is FLAGGED when the released text meets it in every
  stored trial and the new text misses it in at least one: the task then gets more trials of each text until each
  has five;
- once both sides have 5 trials or more, taking the last 5 of each, it FAILS when the new text misses it in at least
  4 of 5 and the released text meets it in at least 4 of 5, and passes otherwise.
An unknown verdict is read both ways (against the new text and for it); where the two readings differ the assertion
is INCOMPLETE until the trials are read. Capability assertions are reported as rates. A fault-<n> assertion, written
so that a miss is an instance of the fault, gets the count of judging.md: one-sided Fisher's exact test on the last
five of each side, an unknown counted as an instance and as none, shown only where both are under 0.05.
The gate never passes on missing evidence: a label with no trial that counts fails; an ungraded trial on either
side or an assertion without verdicts leaves it incomplete. What a trial ran on (the CLI version, the model and the
effort) is compared only within the decision: the new text's trials it uses (the last five, or all under five) must
share one, or the decision is VOID; the released trials are held against them on that one only, the others named and
left out, and where no stored released trial ran on it the gate asks for a released rerun on it.
Exit 0 when the gate passes, 1 when it fails, 3 when it is flagged or undecided.
"""
import argparse
import datetime as dt
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cli  # noqa: E402
import tasks  # noqa: E402
from grade import trials_of  # noqa: E402

NL = "\n"
FIVE = 5
MET, MISSED, UNKNOWN = "met", "missed", "unknown"


def ran_on(rec):
    """What a trial ran on, as one string: the CLI version, and the model and effort its record names."""
    return ", ".join([str(rec.get("cli_version"))] +
                     ["%s at effort %s" % (rec["model"], rec.get("effort"))] * bool(rec.get("model")))


def by_assertion(graded):
    """{assertion id: [verdicts in trial order]} of [(what it ran on, {id: verdict})]. A trial graded before an
    assertion was added is unknown on it and keeps its place: left out, it would make five trials four."""
    ids = dict.fromkeys(k for _, grades in graded for k in grades)
    return {k: [grades.get(k, UNKNOWN) for _, grades in graded] for k in ids}


def verdicts(folder, message_on=None):
    """What a label's folder holds: {assertion id: [verdicts in trial order]} of the graded trials that count,
    the number of trials, void and ungraded ones, and what each graded trial ran on (`cli`), in order. With
    `message_on` (a day -> the task's first message), a trial that was sent another one is counted under `other` and
    nowhere else."""
    out = dict(verdicts={}, trials=0, void=0, ungraded=0, other=0, cli=[], graded=[])
    for _, path in trials_of(folder):
        with open(os.path.join(path, "record.json"), encoding="utf-8") as f:
            rec = json.load(f)
        if message_on and rec.get("message") and rec["message"] != message_on(rec):
            out["other"] += 1
            continue
        out["trials"] += 1
        if rec.get("void", True):   # a record without the key was cut short
            out["void"] += 1
            continue
        gpath = os.path.join(path, "grades.json")
        if not os.path.isfile(gpath):
            out["ungraded"] += 1
            continue
        out["cli"].append(ran_on(rec))
        with open(gpath, encoding="utf-8") as f:
            grades = {k: g["verdict"] for k, g in json.load(f)["grades"].items()}
        out["graded"].append((out["cli"][-1], grades))
    out["verdicts"] = by_assertion(out["graded"])
    return out


def on_cli(side, version):
    """A side cut down to the graded trials that ran on `version` (as ran_on gives it), in order."""
    graded = [x for x in side["graded"] if x[0] == version]
    return dict(verdicts=by_assertion(graded), trials=len(graded), void=0, ungraded=0, cli=[v for v, _ in graded],
                graded=graded)


def _decide(released, new):
    if not released:
        return "no baseline"
    if not new:
        return "no trials"
    if len(released) >= FIVE and len(new) >= FIVE:
        r, n = released[-FIVE:], new[-FIVE:]
        return "fail" if n.count(MISSED) >= 4 and r.count(MET) >= 4 else "pass"
    if all(v == MET for v in released) and MISSED in new:
        return "flag"
    return "pass"


def gate(released, new):
    """The verdict on one regression assertion: pass, flag, fail, incomplete, no baseline or no trials.
    The rule is monotone, so the two extreme readings of the unknowns bound every other reading."""
    against = _decide([MET if v == UNKNOWN else v for v in released], [MISSED if v == UNKNOWN else v for v in new])
    for_new = _decide([MISSED if v == UNKNOWN else v for v in released], [MET if v == UNKNOWN else v for v in new])
    return against if against == for_new else "incomplete"


def fisher(a, n1, b, n2):
    """One-sided Fisher's exact test: the chance of b or fewer instances among the new text's n2 trials when the
    a + b instances fall at random over all n1 + n2."""
    k, n = a + b, n1 + n2
    return sum(math.comb(k, i) * math.comb(n - k, n2 - i) for i in range(0, b + 1)
               if n2 - i <= n - k) / math.comb(n, n2)


def fault_count(released, new):
    """The count for a fault removal on one fault-<n> assertion: (verdict, detail). A miss is an instance."""
    if len(released) < FIVE:
        return "needs trials", "the released text has %d of five" % len(released)
    r = released[-FIVE:]
    ways = {"unknown as an instance": (MISSED, UNKNOWN), "unknown as none": (MISSED,)}
    a = {w: sum(v in inst for v in r) for w, inst in ways.items()}
    if min(a.values()) < 4:
        return "stops", "the released text has %s instance(s) in five; five a side can show nothing" % (
            "/".join(str(x) for x in sorted(set(a.values()))))
    n = new[-FIVE:]
    if len(n) < FIVE:
        rest = FIVE - len(n)   # the best the new text can still do: no instance in its remaining trials
        worst = max(fisher(a[w], FIVE, sum(v in inst for v in n), FIVE) for w, inst in ways.items())
        if worst >= 0.05:
            return "not shown", "cannot be shown whatever the %d remaining trial(s) give: stop" % rest
        return "needs trials", "the new text has %d of five" % len(n)
    p = {w: fisher(a[w], FIVE, sum(v in inst for v in n), FIVE) for w, inst in ways.items()}
    detail = "p %s" % ", ".join("%.3f (%s)" % (p[w], w) for w in ways)
    return ("shown" if max(p.values()) < 0.05 else "not shown"), detail


def rate(vs):
    if not vs:
        return "-"
    extra = [("%d missed" % vs.count(MISSED)) if vs.count(MISSED) else "",
             ("%d unknown" % vs.count(UNKNOWN)) if vs.count(UNKNOWN) else ""]
    extra = [x for x in extra if x]
    return "%d/%d met%s" % (vs.count(MET), len(vs), (" (" + ", ".join(extra) + ")") if extra else "")


def report(items, released, new):
    """The table and the overall verdict over the regression assertions: fail, flag, incomplete, none or pass."""
    rows = ["| assertion | role | kind | released | new | gate or count |", "|---|---|---|---|---|---|"]
    gates = []
    for a in items:
        r, n = released.get(a["id"], []), new.get(a["id"], [])
        if a["role"] == "regression":
            g = gate(r, n)
            gates.append(g)
            shown = g.upper() if g in ("fail", "flag", "incomplete") else ("NO VERDICTS" if g == "no trials" else g)
        elif str(a["role"]).startswith("fault-"):
            verdict, detail = fault_count(r, n)
            shown = "count: %s (%s)" % (verdict, detail)
        else:
            shown = "reported"
        rows.append("| %s | %s | %s | %s | %s | %s |" % (a["id"], a["role"], a["kind"], rate(r), rate(n), shown))
    if "fail" in gates:
        overall = "fail"
    elif "flag" in gates:
        overall = "flag"
    elif "incomplete" in gates or "no trials" in gates:
        overall = "incomplete"
    elif "no baseline" in gates:
        overall = "none"
    else:
        overall = "pass"
    return NL.join(rows), overall


def new_window(n):
    """What the new text's trials a decision uses ran on: the last five once it has five, else all."""
    return sorted(set(n["cli"][-FIVE:] if len(n["cli"]) >= FIVE else n["cli"]))


def to_five(side):
    return max(0, FIVE - (side["trials"] - side["void"]))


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
        tdir = tasks.task_dir(home, a.skill, a.task)
        items = tasks.assertions(tdir)
        if not a.released:
            import run
            a.released = run.released_tag()
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    base = os.path.join(home, "results", a.skill, a.task)

    def message_on(rec):   # task.md as it stands now, its dates resolved on the trial's day
        message = tasks.first_message(tdir, dt.date.fromisoformat(rec["today"]))
        return tasks.without_skill_name(message, a.skill) if rec.get("no_skill") else message
    r = verdicts(os.path.join(base, a.released), message_on)
    n = verdicts(os.path.join(base, a.label), message_on) if a.label.strip() else dict(trials=0)
    print("%s / %s: %s against %s" % (a.skill, a.task, a.label, a.released))
    if r["other"] or n.get("other"):
        print("left out of the decision: %d released and %d new trial(s) whose first message is not task.md's now"
              % (r["other"], n.get("other", 0)))
    if not n["trials"] - n.get("void", 0):
        print("gate: FAIL (no trial that counts under the label %r)" % a.label)
        return 1
    print("trials: released %d (%d void, %d ungraded); new %d (%d void, %d ungraded)" % (
        r["trials"], r["void"], r["ungraded"], n["trials"], n["void"], n["ungraded"]))
    if r["ungraded"] or n["ungraded"]:
        print("gate: INCOMPLETE (grade the ungraded trials first; the gate does not pass on missing evidence)")
        return 3
    window = new_window(n)
    if len(window) > 1:
        print("gate: VOID (the new text's trials the decision uses ran on CLI versions %s: run more trials of the new "
              "text on one until its last five, or all of them, are on it)" % ", ".join(window))
        return 3
    version = window[0]
    left = sorted(set(r["cli"] + n["cli"]) - {version})
    if left:
        print("left out of the decision: trials on CLI %s (the decision is on CLI %s)" % (", ".join(left), version))
    if r["graded"] and version not in r["cli"]:
        print("gate: RERUN THE RELEASED TEXT (the stored released trials ran on CLI %s and the new text's on CLI %s: "
              "run the released text on CLI %s, as many trials as the new text has, then grade and report again)"
              % (", ".join(sorted(set(r["cli"]))), version, version))
        return 3
    r, n = on_cli(r, version), on_cli(n, version)
    table, overall = report(items, r["verdicts"], n["verdicts"])
    print(table)
    print({"pass": "gate: pass",
           "fail": "gate: FAIL (the new text misses in at least 4 of 5 where the released meets in at least 4 of 5, "
                   "or the new text has no counted trial)",
           "flag": "gate: FLAGGED (more trials of each text until each has five: %d more of the new, %d more of the "
                   "released; then grade and report again)" % (to_five(n), to_five(r)),
           "incomplete": "gate: INCOMPLETE (an unknown verdict decides an assertion: read those trials; or an "
                         "assertion has no verdicts: grade with --again)",
           "none": "gate: NO BASELINE (run and grade the released text on this task first)"}[overall])
    return {"pass": 0, "fail": 1, "flag": 3, "incomplete": 3, "none": 3}[overall]


if __name__ == "__main__":
    sys.exit(main())
