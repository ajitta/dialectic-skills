"""Grade the trials of one label: the code assertions first, then one model-grader call per trial for the rest.

usage: python tools/evals/grade.py <skill> <task> <label> [--again] [--trial N]

Writes trial-<n>/grades.json: {assertion id: {"verdict": met|missed|unknown, "quote": ..., "by": code|model}}. A void
trial is not graded. The grader is claude-opus-5-5 at effort high with no plugin and no tools, through cli.ask (so
DIA_EVALS_CLI stands in for it offline). Its prompt holds the task's first message, material and persona, the run's
dialogue and tool calls, and the model assertions; never the label, the version, the revision or the digest. Dates in
the task are resolved with the day the trial ran.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cli  # noqa: E402
import graders  # noqa: E402
import tasks  # noqa: E402

NL = "\n"
MATERIAL_CAP = 60000
CALL_CAP = 400
FILE_CAP = 20000

INSTRUCTIONS = """You grade one recorded run of an AI assistant against a list of assertions. Each assertion asks one
observable thing about the run. Judge only from the record below, never from what the assistant might have meant.
For each assertion answer met, missed or unknown (unknown only when the record cannot settle it), and quote the words
of the record your verdict rests on, exactly as they stand there (an empty quote only for unknown).

Answer with a JSON array and nothing else, one object per assertion, in this form:
[{"id": "<assertion id>", "verdict": "met", "quote": "<exact words>"}]"""


def material_text(task_dir, today):
    parts, size = [], 0
    folder = os.path.join(task_dir, "material")
    for dirpath, _, names in sorted(os.walk(folder)) if os.path.isdir(folder) else []:
        for name in sorted(names):
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, folder).replace(os.sep, "/")
            if not tasks.is_text(path):
                parts.append("--- %s (not text) ---" % rel)
                continue
            try:
                text = tasks.resolve_dates(tasks.read(path), today)
            except UnicodeDecodeError:
                parts.append("--- %s (not text) ---" % rel)
                continue
            if size + len(text) > MATERIAL_CAP:
                text = text[:max(0, MATERIAL_CAP - size)] + NL + "[cut]"
            size += len(text)
            parts.append("--- %s ---%s%s" % (rel, NL, text))
    return NL.join(parts) or "(none)"


def changed_files_text(trial):
    parts = []
    for f in trial.files:
        path = os.path.join(trial.work, f["path"])
        if f["change"] == "gone":
            parts.append("--- %s: removed ---" % f["path"])
        elif os.path.isfile(path) and tasks.is_text(path):
            with open(path, encoding="utf-8", errors="replace") as fh:
                parts.append("--- %s: %s ---%s%s" % (f["path"], f["change"], NL, fh.read()[:FILE_CAP]))
        else:
            parts.append("--- %s: %s ---" % (f["path"], f["change"]))
    return NL.join(parts) or "(no file of the work folder was added, changed or removed)"


def record_text(trial):
    out = []
    for n, (who, text) in enumerate(trial.dialogue):
        out.append("### %s%s%s" % ("The user" if who == "user" else "The assistant", NL, text))
    calls = [c for c in trial.calls if c["main"]]
    if calls:
        out.append("### The assistant's tool calls, in order")
        out += ["- %s %s" % (c["name"], json.dumps(c["input"], ensure_ascii=False)[:CALL_CAP]) for c in calls]
    return (NL + NL).join(out)


def prompt_for(trial, model_items, task_dir, today):
    persona = tasks.persona(task_dir, today)
    asked = NL.join("- id %s: %s" % (a["id"], tasks.resolve_dates(" ".join(str(a["ask"]).split()), today))
                    for a in model_items)
    parts = [INSTRUCTIONS,
             "## The task's material (the files the assistant's work folder held at the start)", material_text(task_dir, today)]
    if persona:
        parts += ["## The user's situation, known to the user and not shown to the assistant", persona]
    parts += ["## The run", record_text(trial),
              "## Files of the work folder at the end", changed_files_text(trial),
              "## The assertions", asked]
    return (NL + NL).join(parts)


def redact(prompt, record):
    """Nothing in the prompt may tell which text ran."""
    build = record.get("build") or {}
    for word in sorted({record.get("label"), record.get("text"), build.get("sha"), (build.get("sha") or "")[:7],
                        build.get("digest"), build.get("version")} - {None, "", "released"}, key=len, reverse=True):
        prompt = prompt.replace(word, "[redacted]")
    return prompt


def parse_answer(text, ids):
    m = re.search(r"\[.*\]", text or "", re.S)
    got = {}
    try:
        for x in json.loads(m.group(0)) if m else []:
            if isinstance(x, dict) and str(x.get("id")) in ids:
                v = str(x.get("verdict", "")).strip().lower()
                got[str(x["id"])] = dict(verdict=v if v in ("met", "missed", "unknown") else "unknown",
                                         quote=str(x.get("quote", "")), by="model")
    except ValueError:
        pass
    for i in ids:
        got.setdefault(i, dict(verdict="unknown", quote="the grader gave no answer for it", by="model"))
    return got


def grade_trial(folder, task_dir, items, base, tok):
    trial = graders.Trial(folder, task_dir)
    today = dt.date.fromisoformat(trial.record["today"])
    grades, cost = {}, 0.0
    for a in items:
        if a["kind"] == "code":
            try:
                v, q = graders.run_check(trial, a["check"])
            except Exception as e:   # a broken check is reported, not counted
                v, q = "unknown", "grader error: %r" % e
            grades[a["id"]] = dict(verdict=v, quote=q, by="code")
    model_items = [a for a in items if a["kind"] == "model"]
    if model_items:
        prompt = redact(prompt_for(trial, model_items, task_dir, today), trial.record)
        text, cost = cli.ask(prompt, cli.GRADER_EFFORT, base, tok)
        grades.update(parse_answer(text, [a["id"] for a in model_items]))
    out = dict(grades=grades, grader_model=cli.MODEL if model_items else None,
               grader_effort=cli.GRADER_EFFORT if model_items else None, grader_cost=cost,
               graded_on=dt.date.today().isoformat())
    with open(os.path.join(folder, "grades.json"), "w", encoding="utf-8", newline=NL) as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write(NL)
    return out


def trials_of(folder):
    out = []
    for name in os.listdir(folder) if os.path.isdir(folder) else []:
        m = re.fullmatch(r"trial-(\d+)", name)
        if m and os.path.isfile(os.path.join(folder, name, "record.json")):
            out.append((int(m.group(1)), os.path.join(folder, name)))
    return sorted(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split(NL)[0])
    ap.add_argument("skill")
    ap.add_argument("task")
    ap.add_argument("label")
    ap.add_argument("--again", action="store_true", help="grade trials that have grades again")
    ap.add_argument("--trial", type=int)
    ap.add_argument("--evals")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        home = tasks.evals_home(a.evals)
        tdir = tasks.task_dir(home, a.skill, a.task)
        items = tasks.assertions(tdir)
        base = cli.neutral_base()
        cli.check_base(base)
        tok = cli.token() if any(x["kind"] == "model" for x in items) else None
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    folder = os.path.join(home, "results", a.skill, a.task, a.label)
    done = 0
    for n, path in trials_of(folder):
        if a.trial and n != a.trial:
            continue
        with open(os.path.join(path, "record.json"), encoding="utf-8") as f:
            if json.load(f).get("void"):
                print("trial-%d: void, not graded" % n)
                continue
        if os.path.isfile(os.path.join(path, "grades.json")) and not a.again:
            continue
        out = grade_trial(path, tdir, items, base, tok)
        done += 1
        print("trial-%d: %s; grader $%s" % (n, ", ".join("%s %s" % (k, v["verdict"]) for k, v in out["grades"].items()),
                                           out["grader_cost"]), flush=True)
    print("%d trial(s) graded in %s" % (done, folder))
    return 0


if __name__ == "__main__":
    sys.exit(main())
