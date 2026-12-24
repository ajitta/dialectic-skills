"""Grade the trials of one label: the code assertions first, then one model-grader call per trial for the rest.

usage: python tools/evals/grade.py <skill> <task> <label> [--regrade | --recheck] [--trial N]

Writes trial-<n>/grades.json: {"grades": {assertion id: {"verdict": met|missed|unknown, "quote": a string or a list of
passages, as the grader gave it, "by": code|model, "reason": the model grader's one sentence, "quote_in": where each
passage was found, "demoted": why the quote check turned its verdict into unknown}}, and the grader's model, effort,
cost, calls and the day of the grading}. A trial already graded is skipped, or with
--regrade graded again after its grades.json is renamed grades-<date>.json (never overwriting one). With --recheck the
code graders and the quote check run again on the grader's stored answers, with no model call, for a change to the check
alone: a change to the prompt or to an assertion's question needs --regrade. A void
trial is not graded. The grader is the model of cli.ENGINE at its grader effort, with no plugin and no tools, through
cli.ask (so DIA_EVALS_CLI stands in for it offline). Its prompt holds the task's first message, material and persona, the run's
dialogue and tool calls, and the model assertions; never the label, the version, the revision or the digest. Dates in
the task are resolved with the day the trial ran. A model verdict whose quote is not found in what the grader was
given becomes unknown. A call that gives no JSON answer is made once more; if that fails too, the trial is left
ungraded (no grades.json, exit 1) and report.py calls the comparison incomplete.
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
RESULT_CAP = 4000
RESULTS_TOTAL = 120000   # all tool results together, kept from the last call back
FILE_CAP = 20000

INSTRUCTIONS = """You grade one recorded run of an AI assistant against a list of assertions. Each assertion asks one
observable thing about the run. Judge only from the record below, never from what the assistant might have meant.
For each assertion answer met, missed or unknown (unknown only when the record cannot settle it), and quote the words
your verdict rests on, exactly as they stand in "The run" or "Files of the work folder at the end": the dialogue, a
tool call or what came back to it, or a file. A quote from the task's material, the user's situation or the
assertions does not count; an empty quote only for unknown. A verdict that rests on several passages may quote them
as a JSON list of strings, each passage copied exactly, never joined or annotated. For a missed because something is
absent, quote the passage where it would have to stand (the closing choice, the list of options considered).

With each verdict give a short reason, one sentence: what in the record settles it or, for unknown, what the record
lacks.

Answer with a JSON array and nothing else, one object per assertion, in this form:
[{"id": "<assertion id>", "verdict": "met", "quote": "<exact words>", "reason": "<one sentence>"}]"""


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


def trimmed(text, cap):
    """The text, cut at cap characters with the cut marked."""
    return text if len(text) <= cap else text[:cap] + NL + "[cut: %d more characters]" % (len(text) - cap)


def shown_results(trial):
    """{call id: result text as the grader sees it}: each trimmed to RESULT_CAP, and all together held to
    RESULTS_TOTAL from the last call back, so the newest results stay. Returns (shown, ids left out)."""
    calls = [c for c in trial.calls if c["main"]]
    results = {r["id"]: r["text"] for r in trial.results if r["main"]}
    shown, left, total = {}, [], 0
    for c in reversed(calls):
        if c["id"] not in results:
            continue
        text = trimmed(results[c["id"]], RESULT_CAP)
        if total + len(text) > RESULTS_TOTAL:
            left.append(c["id"])
            continue
        shown[c["id"]] = text
        total += len(text)
    return {c["id"]: shown[c["id"]] for c in calls if c["id"] in shown}, left   # in the order of the calls


def call_lines(trial):
    """The main conversation's tool calls, each with what came back to it as the grader sees it."""
    shown, left = shown_results(trial)
    out = []
    for c in (c for c in trial.calls if c["main"]):
        line = "- %s %s" % (c["name"], json.dumps(c["input"], ensure_ascii=False)[:CALL_CAP])
        if c["id"] in shown:
            line += NL + "  result:" + NL + shown[c["id"]]
        elif c["id"] in left:
            line += NL + "  result: [left out: the tool results' total cap]"
        out.append(line)
    return out, shown, left


def record_text(trial):
    """The transcript as the grader reads it: the dialogue, then the main conversation's tool calls in order, each
    with what came back to it (each result trimmed to RESULT_CAP, all to RESULTS_TOTAL, the cuts marked)."""
    out = []
    for n, (who, text) in enumerate(trial.dialogue):
        out.append("### %s%s%s" % ("The user" if who == "user" else "The assistant", NL, text))
    lines, _, left = call_lines(trial)
    if lines:
        head = "### The assistant's tool calls in order, each with what came back to it"
        if left:
            head += NL + "[%d earlier result(s) left out: the tool results' total cap of %d characters]" % (
                len(left), RESULTS_TOTAL)
        out.append(head)
        out += lines
    return (NL + NL).join(out)


def transcript_parts(trial):
    """Where a quote can stand, in the order it is looked for: the replies, the tool calls, the files changed, the
    tool results (as the grader saw them), the user's messages, the whole record, for a quote that runs across two
    of them, and the commands run."""
    _, shown, _ = call_lines(trial)
    calls = [json.dumps(c["input"], ensure_ascii=False)[:CALL_CAP] for c in trial.calls if c["main"]]
    files = changed_files_text(trial)
    return {"reply": NL.join(t for who, t in trial.dialogue if who == "assistant"),
            "tool call": NL.join(calls),
            "file": files,
            "tool result": NL.join(shown.values()),
            "user message": NL.join(t for who, t in trial.dialogue if who == "user"),
            "transcript": NL.join([record_text(trial), files]),
            # each command with its own output: only for quote_from: runs, never looked in otherwise (check_quotes)
            RUN: NL.join(json.dumps(c["input"], ensure_ascii=False)[:CALL_CAP] + NL + shown.get(c["id"], "")
                                   for c in trial.calls if c["main"] and c["name"] in RUNNERS)}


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


SHAPED = re.compile(r"^(v?\d+\.\d+\.\d+(-[0-9a-f]{7,40})?|[0-9a-f]{7,64})$")


def redact(prompt, record):
    """Nothing in the prompt may tell which text ran: the build's sha, digest and version, and the label or text
    where it has the shape of a tag, a version or a sha, each as a whole word. A free-form label or branch name is
    left alone, so that the words of the run are not cut up."""
    build = record.get("build") or {}
    words = {build.get("sha"), (build.get("sha") or "")[:7], build.get("digest"), build.get("version")}
    words |= {w for w in (record.get("label"), record.get("text")) if w and SHAPED.match(str(w))}
    for word in sorted(words - {None, ""}, key=len, reverse=True):
        prompt = re.sub(r"(?<![\w.-])%s(?![\w-]|\.\w)" % re.escape(word), "[redacted]", prompt)
    return prompt


def quote_of(q):
    """A quote as the grader gave it: a string, or a list of strings (its passages); anything else is no quote."""
    if isinstance(q, str):
        return q
    if isinstance(q, list) and q and all(isinstance(x, str) for x in q):
        return q
    return ""


def parse_answer(text, ids):
    """The grader's verdicts by id, or None when its answer holds no JSON array (a failed call)."""
    m = re.search(r"\[.*\]", text or "", re.S)
    if not m:
        return None
    try:
        answer = json.loads(m.group(0))
    except ValueError:
        return None
    if not isinstance(answer, list):
        return None
    got = {}
    for x in answer:
        if isinstance(x, dict) and str(x.get("id")) in ids:
            v = str(x.get("verdict", "")).strip().lower()
            got[str(x["id"])] = dict(verdict=v if v in ("met", "missed", "unknown") else "unknown",
                                     quote=quote_of(x.get("quote")), by="model",
                                     reason=str(x.get("reason") or "the grader gave no reason")[:600])
            if v not in ("met", "missed", "unknown"):
                got[str(x["id"])]["reason"] += " (its verdict %r is not met, missed or unknown)" % v[:40]
    for i in ids:
        got.setdefault(i, dict(verdict="unknown", quote="", by="model", reason="the grader gave no answer for it"))
    return got


PIECE = 8   # the fewest normalised characters a piece of a cut quote, or a passage of a list, may hold


def quote_found(quote, corpus_norm, corpus_loose, piece=PIECE):
    """The quote stands in what the grader was given, normalised as graders.quotes_in_tool_results does; a quote
    cut by an ellipsis is checked piece by piece."""
    whole = graders._norm(quote or "")
    if len(whole) < 3:
        return False
    pieces = [p for p in (graders._norm(x) for x in graders.CUT.split(quote)) if len(p) >= piece] or [whole]
    return all(p in corpus_norm or (graders._loose(p) and graders._loose(p) in corpus_loose) for p in pieces)


RUNNERS = ("Bash", "PowerShell")   # the tools whose call runs a command
RUN = tasks.QUOTE_FROM["runs"]
OWN = ("reply",)   # where a quote of what the run was given still shows what the run did


def check_quotes(got, parts, given="", items=None):
    """A model verdict counts only where its quote checks against the transcript (judging.md). `parts` maps where
    a quote can stand to its text (transcript_parts; a plain string is one part). A quote is a string or a list of
    passages, each checked on its own; `quote_in` names the first part that holds each (a list for a list). A met or
    missed with a passage in no part, or a passage of a list shorter than PIECE normalised characters, becomes
    unknown, and `demoted` names that passage. A passage in what the run was given (`given`: the material, the
    persona, the first message) is an echo unless a reply holds it, and so is a passage any of whose ellipsis pieces is
    such an echo; found only in a tool call (an Edit's old_string, a
    Write's content), a file, a tool result or a user message it shows what the run was handed, not what it did. A met
    with any passage that is an echo becomes unknown, as a met with a passage found nowhere does. An assertion with
    `quote_from` keeps a passage the place it names holds: `results` a tool result, `runs` a Bash or
    PowerShell call or its output (a `cat` of the material too, but no Read, Edit or Write call), `user` a message of
    the user."""
    if isinstance(parts, str):
        parts = {"transcript": parts}
    normed = {k: graders._norm(v) for k, v in parts.items()}
    loose = {k: graders._loose(v) for k, v in normed.items()}
    mat = graders._norm(given)
    mat_loose = graders._loose(mat)
    by_id = {str(a["id"]): a for a in items or []}
    for i, g in got.items():
        if g["verdict"] not in ("met", "missed"):
            continue
        listed = isinstance(g["quote"], list)
        passages = g["quote"] if listed else [g["quote"]]
        where = [next((k for k in parts if k != RUN and quote_found(q, normed[k], loose[k])), None) for q in passages]
        echo = []
        for n, (q, w) in enumerate(zip(passages, where)):
            if w is None or w in OWN or not mat:
                continue
            # piece by piece, as quote_found cuts at an ellipsis: one echoed piece is enough
            pieces = [x for x in graders.CUT.split(q) if len(graders._norm(x)) >= PIECE] or [q]
            echoed = [x for x in pieces if quote_found(x, mat, mat_loose)
                      and not any(k in parts and quote_found(x, normed[k], loose[k]) for k in OWN)]
            if not echoed:
                continue
            place = tasks.QUOTE_FROM.get(by_id.get(i, {}).get("quote_from"))
            if place in parts and all(quote_found(x, normed[place], loose[place]) for x in echoed):
                if quote_found(q, normed[place], loose[place]):
                    where[n] = place
            else:
                echo.append((q, w))
        g["quote_in"] = where if listed else where[0]
        lost = [q for q, w in zip(passages, where) if w is None]
        short = [q for q in passages if len(graders._norm(q)) < PIECE] if listed else []
        if lost or short:
            why = (["passage(s) of the grader's quote for its %s not found in the run's transcript: %s"
                    % (g["verdict"], "; ".join(repr(q[:80]) for q in lost))] if lost else []) + \
                  (["passage(s) of the grader's quote for its %s shorter than %d characters, too short to show "
                    "anything: %s" % (g["verdict"], PIECE, "; ".join(repr(q) for q in short))] if short else [])
            g.update(grader_verdict=g["verdict"], verdict="unknown",
                     by="model, quote not found" if lost else "model, quote passage too short",
                     demoted="the grader's quote for its %s is not found in the run's transcript" % g["verdict"]
                     if not listed else "; ".join(why))
        elif g["verdict"] == "met" and echo:
            places = ", ".join(dict.fromkeys(w for _, w in echo))
            g.update(grader_verdict="met", verdict="unknown",
                     by="model, quote only where it echoes what the run was given (%s)" % places,
                     demoted="the grader's quote for its met stands in what the run was given and, in the run, "
                             "only in a %s, so it shows what the run was handed, not what it did" % places
                     + ("" if not listed else ": %s" % "; ".join(repr(q[:80]) for q, _ in echo)))
    return got


GRADER_TRIES = 2


def code_grades(trial, items):
    grades = {}
    for a in items:
        if a["kind"] == "code":
            try:
                v, q = graders.run_check(trial, a["check"])
            except Exception as e:   # a broken check is reported, not counted
                v, q = "unknown", "grader error: %r" % e
            grades[a["id"]] = dict(verdict=v, quote=q, by="code")
    return grades


def checked(got, trial, task_dir, items, today):
    """The grader's answers after the quote check, against the transcript only: a quote of the material or the
    persona shows nothing the run did."""
    parts = {k: redact(v, trial.record) for k, v in transcript_parts(trial).items()}
    first = next((t for who, t in trial.dialogue if who == "user"), "")
    given = redact(NL.join([material_text(task_dir, today), tasks.persona(task_dir, today) or "", first]),
                   trial.record)
    return check_quotes(got, parts, given, items)


def write_grades(folder, out):
    with open(os.path.join(folder, "grades.json"), "w", encoding="utf-8", newline=NL) as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write(NL)


def recheck_trial(folder, task_dir, items):
    """grades.json made again from the grader's stored answers: the code graders and the quote check run again, and
    no model is called. Returns (the new grades, the ids whose verdict changed, where the earlier file is kept), or
    None, changing nothing, when a model assertion has no stored answer."""
    gpath = os.path.join(folder, "grades.json")
    with open(gpath, encoding="utf-8") as f:
        out = json.load(f)
    old = out["grades"]
    model_items = [a for a in items if a["kind"] == "model"]
    if any(old.get(a["id"], {}).get("by", "code") == "code" for a in model_items):
        return None
    trial = graders.Trial(folder, task_dir)
    today = dt.date.fromisoformat(trial.record["today"])
    got = {}
    for a in model_items:
        g = old[a["id"]]
        got[a["id"]] = dict(verdict=g.get("grader_verdict") or g["verdict"], quote=g["quote"], by="model",
                            reason=g["reason"])
    new = code_grades(trial, items)
    new.update(checked(got, trial, task_dir, model_items, today))
    kept = set_aside(gpath)
    out.update(grades=new, rechecked_on=dt.date.today().isoformat())
    write_grades(folder, out)
    return new, [i for i in new if new[i]["verdict"] != old.get(i, {}).get("verdict")], kept


def grade_trial(folder, task_dir, items, base, tok):
    """Grades one trial and writes grades.json. Returns None, writing nothing, when the grader call fails
    every time: the trial stays ungraded and report.py says so."""
    trial = graders.Trial(folder, task_dir)
    today = dt.date.fromisoformat(trial.record["today"])
    grades, cost = code_grades(trial, items), 0.0
    model_items = [a for a in items if a["kind"] == "model"]
    tries = 0
    if model_items:
        prompt = redact(prompt_for(trial, model_items, task_dir, today), trial.record)
        got = None
        while got is None and tries < GRADER_TRIES:
            tries += 1
            text, c = cli.ask(prompt, cli.ENGINE["effort"]["grader"], base, tok)
            cost += c or 0
            got = parse_answer(text, [a["id"] for a in model_items]) if text else None
        if got is None:
            return None
        grades.update(checked(got, trial, task_dir, model_items, today))
    out = dict(grades=grades, grader_model=cli.ENGINE["model"] if model_items else None,
               grader_effort=cli.ENGINE["effort"]["grader"] if model_items else None,
               grader_cost=cost, grader_calls=tries, graded_on=dt.date.today().isoformat())
    write_grades(folder, out)
    return out


def trials_of(folder):
    out = []
    for name in os.listdir(folder) if os.path.isdir(folder) else []:
        m = re.fullmatch(r"trial-([0-9]+)", name)
        if m and os.path.isfile(os.path.join(folder, name, "record.json")):
            out.append((int(m.group(1)), os.path.join(folder, name)))
    return sorted(out)


def set_aside(gpath, today=None):
    """Rename grades.json to grades-<date>.json, or grades-<date>-<k>.json when that is taken; never overwrite."""
    stem = os.path.join(os.path.dirname(gpath), "grades-%s" % (today or dt.date.today()).isoformat())
    k, dest = 1, stem + ".json"
    while os.path.exists(dest):
        k += 1
        dest = "%s-%d.json" % (stem, k)
    os.rename(gpath, dest)
    return dest


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split(NL)[0])
    ap.add_argument("skill")
    ap.add_argument("task")
    ap.add_argument("label")
    again = ap.add_mutually_exclusive_group()
    again.add_argument("--regrade", "--again", dest="regrade", action="store_true",
                       help="grade trials that have grades again, keeping the earlier grades.json as grades-<date>.json")
    again.add_argument("--recheck", action="store_true",
                       help="run the code graders and the quote check again on the stored answers, with no model call")
    ap.add_argument("--trial", type=int)
    ap.add_argument("--evals")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        home = tasks.evals_home(a.evals)
        tdir = tasks.task_dir(home, a.skill, a.task)
        items = tasks.assertions(tdir)
        if not a.recheck:
            base = cli.neutral_base()
            cli.check_base(base)
            tok = cli.token() if any(x["kind"] == "model" for x in items) else None
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    folder = os.path.join(home, "results", a.skill, a.task, a.label)
    done, failed = 0, 0
    for n, path in trials_of(folder):
        if a.trial and n != a.trial:
            continue
        with open(os.path.join(path, "record.json"), encoding="utf-8") as f:
            if json.load(f).get("void", True):   # a record without the key was cut short
                print("trial-%d: void, not graded" % n)
                continue
        gpath = os.path.join(path, "grades.json")
        if a.recheck:
            res = recheck_trial(path, tdir, items) if os.path.isfile(gpath) else None
            if res is None:
                failed += 1
                print("trial-%d: no stored answer for every model assertion; left as it is" % n, flush=True)
                continue
            done += 1
            print("trial-%d: %s; the earlier grades kept as %s" % (
                n, ", ".join("%s now %s" % (i, res[0][i]["verdict"]) for i in res[1]) or "no verdict changed",
                os.path.basename(res[2])), flush=True)
            continue
        if os.path.isfile(gpath):
            if not a.regrade:
                continue
            kept = set_aside(gpath)   # a failed regrade leaves the trial ungraded, not graded by the old prompt
            print("trial-%d: the earlier grades kept as %s" % (n, os.path.basename(kept)), flush=True)
        out = grade_trial(path, tdir, items, base, tok)
        if out is None:
            failed += 1
            print("trial-%d: the grader gave no answer in %d calls; left ungraded" % (n, GRADER_TRIES), flush=True)
            continue
        done += 1
        print("trial-%d: %s; grader $%s" % (n, ", ".join("%s %s" % (k, v["verdict"]) for k, v in out["grades"].items()),
                                           out["grader_cost"]), flush=True)
    left = "; %d left %s" % (failed, "as they were" if a.recheck else "ungraded") if failed else ""
    print("%d trial(s) %s in %s%s" % (done, "rechecked" if a.recheck else "graded", folder, left))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
