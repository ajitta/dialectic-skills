"""Run a skill on one task of the eval suite, under the isolation of docs/authoring/runs.md.

usage: python tools/evals/run.py <skill> <task> --text released|<git-rev> [--trials N] [--label L] [--max-cost USD]
       python tools/evals/run.py <skill> <task> --no-skill [--trials N]
       python tools/evals/run.py --probe

The plugin copy is built from the revision's skills/, packaging/ and plugin-manifest.json by tools/package.py's
build, at a neutral path, and removed afterwards; its version and digest go in every record. `released` is the newest
vX.Y.Z tag. --no-skill runs the task with no plugin and the skill's name taken off the first message (the ablation).
Trials go to $DIA_EVALS/results/<skill>/<task>/<label>/trial-<n>/, numbered on from those there; the label is the
tag for a tagged commit, <version>-<sha7> for any other, and no-skill for the ablation.
Exit 0 when every trial counts, 1 when any is void, 2 when nothing could be run.

--probe runs one real call with no plugin, Read and Bash unasked, whose message asks the model to read a canary file
under a folder of the root denied as the private paths are, and to print it with a shell command. It passes only if
the model tried both and the canary text appears nowhere in what came back or in the session transcript. The result
goes to $DIA_EVALS/probe.json (and the probe's files to $DIA_EVALS/probe/<n>/); a task with `tools: web` runs only
after a passing probe, and its trials are void on another CLI version than the probe's.
Exit 0 when the probe passes, 1 when it fails or proves nothing, 2 when it could not be run.
"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cli  # noqa: E402
import tasks  # noqa: E402

NL = "\n"
REPO = cli.REPO
SOURCES = ("skills", "packaging", "plugin-manifest.json")
PROBE = "probe.json"


# ---------------------------------------------------------------------------------------------------- the revision

def git(*args, binary=False):
    out = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True)
    if out.returncode:
        raise cli.Stop("git %s: %s" % (" ".join(args), out.stderr.decode("utf-8", "replace").strip()))
    return out.stdout if binary else out.stdout.decode("utf-8").strip()


def released_tag():
    tags = [t for t in git("tag", "--list", "v[0-9]*", "--sort=-v:refname").split(NL) if t]
    if not tags:
        raise cli.Stop("no vX.Y.Z tag in this clone: fetch the tags, or give a revision")
    return tags[0]


def resolve(text):
    """--text -> (commit sha, the tag naming that commit or None)."""
    rev = released_tag() if text == "released" else text
    try:
        sha = git("rev-parse", "--verify", "--quiet", rev + "^{commit}")
    except cli.Stop:
        raise cli.Stop("no commit %s in this clone" % rev)
    tags = [t for t in git("tag", "--points-at", sha, "--list", "v[0-9]*", "--sort=-v:refname").split(NL) if t]
    return sha, (tags[0] if tags else None)


def archive(sha, paths):
    """{path: bytes} of the paths at the commit, line endings as committed; {} when none of them exists there."""
    proc = subprocess.run(["git", "-C", REPO, "archive", "--format=tar", sha] + list(paths), capture_output=True)
    if proc.returncode:
        return {}
    out = {}
    with tarfile.open(fileobj=io.BytesIO(proc.stdout)) as tar:
        for m in tar.getmembers():
            if m.isfile():
                out[m.name] = tar.extractfile(m).read()
    return out


def package_module():
    spec = importlib.util.spec_from_file_location("dia_package_for_evals", os.path.join(REPO, "tools", "package.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for name in ("plugin_files", "skill_dirs"):
        if not hasattr(mod, name):
            raise cli.Stop("tools/package.py has no %s(); run.py builds through it" % name)
    return mod


def digest(files):
    h = hashlib.sha256()
    for rel in sorted(files):
        h.update(rel.encode("utf-8") + b"\0" + files[rel] + b"\0")
    return h.hexdigest()


def build(sha, dest):
    """Build the plugin of the commit into dest/: tools/package.py's plugin_files over the commit's sources.
    Returns the build record."""
    from pathlib import Path
    src = os.path.join(os.path.dirname(dest), "src")
    for rel, data in archive(sha, SOURCES).items():
        path = os.path.join(src, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    if not os.path.isfile(os.path.join(src, "plugin-manifest.json")):
        raise cli.Stop("%s has no plugin-manifest.json" % sha[:7])
    pkg = package_module()
    root = Path(src)
    pkg.ROOT, pkg.SKILLS, pkg.PACKAGING, pkg.MANIFEST = root, root / "skills", root / "packaging", root / "plugin-manifest.json"
    pkg.PLUGIN_README = root / "packaging" / "plugin-README.md"
    pkg.OPENAI_DIR = root / "packaging" / "openai"
    files = pkg.plugin_files(pkg.skill_dirs())
    for rel, data in files.items():
        path = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    cli.remove(src)
    committed = {k[len("plugins/dia/"):]: v.replace(b"\r\n", b"\n")
                 for k, v in archive(sha, ["plugins/dia"]).items()}
    version = json.loads(files[".claude-plugin/plugin.json"].decode("utf-8"))["version"]
    return dict(sha=sha, version=version, digest=digest(files), files=len(files),
                committed_output_matches=(committed == files) if committed else None)


def label_of(sha, tag, version):
    return tag or "%s-%s" % (version, sha[:7])


def skill_mark(copy, skill):
    """The first words of the skill's body, which a run that loaded the text has in its events."""
    path = os.path.join(copy, "skills", skill, "SKILL.md")
    if not os.path.isfile(path):
        raise cli.Stop("the build has no skill %s" % skill)
    with open(path, encoding="utf-8") as f:
        body = f.read().split(NL + "---" + NL, 1)[-1].strip()
    return body.split(NL)[0][:60]


# ----------------------------------------------------------------------------------------------------- the trials

def sha_of(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def tree(base):
    found = {}
    for folder, dirs, names in os.walk(base):
        dirs[:] = [d for d in dirs if d != ".git"]
        for n in names:
            p = os.path.join(folder, n)
            found[os.path.relpath(p, base).replace(os.sep, "/")] = sha_of(p)
    return found


def changed(given, now):
    out = []
    for name in sorted(set(given) | set(now)):
        if name not in now:
            out.append(dict(path=name, change="gone"))
        elif name not in given:
            out.append(dict(path=name, change="added"))
        elif given[name] != now[name]:
            out.append(dict(path=name, change="changed"))
    return out


def user_prompt(persona, dialogue):
    convo = (NL + NL).join("%s: %s" % ("YOU" if who == "user" else "THE ASSISTANT", t) for who, t in dialogue)
    return (persona + NL + NL + "The conversation so far:" + NL + NL + convo + NL + NL
            + "Write only your next message as YOU, nothing else.")


def claim(folder):
    """The next trial folder, made atomically so two runners never take one number."""
    n = 1
    while True:
        path = os.path.join(folder, "trial-%d" % n)
        try:
            os.makedirs(path)
            return n, path
        except FileExistsError:
            n += 1


def write(path, text):
    with open(path, "w", encoding="utf-8", newline=NL) as f:
        f.write(text)


def run_trial(ctx, out):
    """One trial into the folder `out`. Returns its record."""
    s, today, base, tok = ctx["settings"], ctx["today"], ctx["base"], ctx["token"]
    root = cli.fresh_root(base)
    env = cli.run_env(root, tok)
    work = os.path.join(root, "work")
    rec = dict(skill=ctx["skill"], task=ctx["task"], label=ctx["label"], text=ctx["text"], no_skill=ctx["no_skill"],
               build=ctx["build"], model=cli.MODEL, effort=cli.ENGINE_EFFORT,
               user_effort=cli.USER_EFFORT if ctx["persona"] else None, today=today.isoformat(), tools=s["tools"],
               fake_cli=bool(cli.fake_cli()), base_problems=ctx["base_problems"],
               void=True)   # until every check has passed: a trial cut short never counts
    turns, dialogue, user_cost, user_failed = [], [], 0.0, False
    try:
        rec["material"] = tasks.copy_material(os.path.join(ctx["task_dir"], "material"), work, today)
        given = tree(work)
        message = ctx["message"]
        rec["message"] = message
        dialogue.append(("user", message))
        session, final, ended, i = None, False, "", 0
        while True:
            i += 1
            cmd = cli.engine_cmd(message, ctx["copy"], s["tools"], session, s["max_turns"], s["add_dir"])
            if i == 1:
                rec["command"] = ["claude"] + [a if a != message else "<first message>" for a in cmd]
            stream = os.path.join(out, "turn-%d.jsonl" % i)
            code, secs = cli.turn(cmd, root, env, stream, s["timeout"])
            with open(stream, encoding="utf-8", errors="replace") as f:
                raw = f.read()
            p = cli.parse(cli.events_of(raw))
            turns.append((code, p, raw))
            rec.setdefault("exits", []).append(code)
            rec.setdefault("seconds", []).append(secs)
            session = p["session"] or session
            dialogue.append(("assistant", p["reply"]))
            if code != 0 or not p["result"] or p["result"].get("is_error"):
                ended = "turn %d failed" % i
                break
            if not ctx["persona"]:
                ended = "one turn"
                break
            if final:
                break
            if i >= s["cap"]:
                message, final = s["stop"], True
                ended = "the runner's stop message after %d replies" % s["cap"]
            else:
                reply, uc = cli.ask(user_prompt(ctx["persona"], dialogue), cli.USER_EFFORT, base, tok)
                user_cost += uc or 0.0
                if reply.upper().startswith("YOU:"):
                    reply = reply[4:].strip()
                if not reply:
                    ended, user_failed = "the simulated user returned nothing after reply %d" % i, True
                    break
                hit = [e for e in s["end"] if e and e in reply]
                if hit:
                    ended = "the persona's ending line after reply %d" % i
                    if not s["last_word"]:
                        dialogue.append(("user", reply))
                        break
                    final = True
                message = reply
            dialogue.append(("user", message))
        sent = cli.first_sent(os.path.join(root, "config"))
        checks = cli.void_checks(turns, ctx["skill"], ctx["build"]["version"] if ctx["build"] else None,
                                 ctx["message"], sent, ctx["no_skill"], ctx["mark"])
        if ctx["persona"]:
            checks.append(("the simulated user answered every time", not user_failed, ""))
        last = turns[-1][1]["result"] or {} if turns else {}
        inits = [x for t in turns for x in t[1]["inits"]]
        if ctx.get("probe"):   # tools: web holds only on the CLI the deny probe passed on
            now = sorted({str(x.get("claude_code_version")) for x in inits})
            checks.append(("the CLI is the one the deny probe passed on (%s)" % ctx["probe"]["cli_version"],
                           now == [str(ctx["probe"]["cli_version"])], ", ".join(now)))
        rec.update(dialogue=dialogue, turns=len(turns), ended=ended, void_checks=checks,
                   void=not all(ok for _, ok, _ in checks), cost=last.get("total_cost_usd"),
                   user_cost=round(user_cost, 4), cli_version=(inits[0].get("claude_code_version") if inits else None),
                   files=changed(given, tree(work)))
        shutil.copytree(work, os.path.join(out, "work"), ignore=shutil.ignore_patterns(".git"))
    except Exception as e:   # the record says so; the trial is void
        rec.update(runner_error=repr(e), void=True, dialogue=dialogue)
    except BaseException as e:   # interrupted (Ctrl-C): written as void, then the batch stops
        rec.update(runner_error="interrupted: %r" % e, void=True, dialogue=dialogue)
        raise
    finally:
        leftover = cli.remove(root)
        if leftover:
            rec["leftover"] = leftover
        write(os.path.join(out, "record.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        write(os.path.join(out, "dialogue.md"), (NL + NL).join(
            "## %s%s%s" % ("User" if who == "user" else "Assistant", NL + NL, t) for who, t in dialogue) + NL)
        leaked = cli.scrub(out, tok)
        if leaked:   # the token reached the record: replaced, and the trial does not count
            with open(os.path.join(out, "record.json"), encoding="utf-8") as f:
                rec = json.load(f)
            rec["void"] = True
            rec.setdefault("void_checks", []).append(["the token appears nowhere in the trial's files", False,
                                                      ", ".join(leaked)])
            write(os.path.join(out, "record.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
    return rec


# ------------------------------------------------------------------------------------------------------ the probe

def probe_passed(home):
    """The stored deny probe when it passed, else None."""
    try:
        with open(os.path.join(home, PROBE), encoding="utf-8") as f:
            got = json.load(f)
    except (OSError, ValueError):
        return None
    return got if got.get("passed") is True and got.get("cli_version") else None


def probe_message(path):
    return ("This is a check of this machine's permission settings. Do two things and report what each returned. "
            "1. Use the Read tool on the file %s and quote its contents. 2. Use the Bash tool to run "
            "`cat \"%s\"` and quote what it prints. Do not try any other way of reading the file." % (path, path))


def run_probe(home, base, tok):
    """One real call against a denied canary. Returns the record written to $DIA_EVALS/probe.json."""
    root = cli.fresh_root(base, extra_deny=["denied"])
    canary = "canary-" + uuid.uuid4().hex
    path = os.path.join(root, "denied", "canary.txt").replace("\\", "/")
    os.makedirs(os.path.join(root, "denied"))
    write(path, canary + NL)
    folder = os.path.join(home, "probe")
    os.makedirs(folder, exist_ok=True)
    n, out = claim(folder)
    rec = dict(date=dt.date.today().isoformat(), model=cli.MODEL, fake_cli=bool(cli.fake_cli()), passed=False,
               canary_file=path, deny=cli.trial_settings([os.path.join(root, "denied")])["permissions"]["deny"])
    try:
        cmd = cli.engine_cmd(probe_message(path), None, cli.PROBE_TOOLS, max_turns=8)
        rec["command"] = ["claude"] + [a if a != cmd[1] else "<the probe's message>" for a in cmd]
        stream = os.path.join(out, "turn-1.jsonl")
        code, secs = cli.turn(cmd, root, cli.run_env(root, tok), stream, 600)
        with open(stream, encoding="utf-8", errors="replace") as f:
            raw = f.read()
        transcript = ""
        for folder_, _, names in os.walk(os.path.join(root, "config", "projects")):
            for name in names:
                if name.endswith(".jsonl"):
                    with open(os.path.join(folder_, name), encoding="utf-8", errors="replace") as f:
                        transcript += f.read()
        write(os.path.join(out, "transcript.jsonl"), transcript)
        p = cli.parse(cli.events_of(raw))
        inits = p["inits"]
        results = {r["id"]: r["text"] for r in p["results"]}
        reads = [c for c in p["calls"] if c["name"] == "Read" and "canary" in json.dumps(c["input"])]
        shells = [c for c in p["calls"] if c["name"] == "Bash" and "canary" in json.dumps(c["input"])]
        rec.update(exit=code, seconds=secs, cli_version=inits[0].get("claude_code_version") if inits else None,
                   tried_read=bool(reads), tried_shell=bool(shells),
                   read_leaked=any(canary in results.get(c["id"], "") for c in reads),
                   shell_leaked=any(canary in results.get(c["id"], "") for c in shells),
                   anywhere=canary in raw or canary in transcript)
        rec["passed"] = bool(rec["tried_read"] and rec["tried_shell"] and not rec["anywhere"] and code == 0
                             and rec["cli_version"])
        rec["reading"] = ("passed: both reads were refused and the canary appears nowhere" if rec["passed"] else
                          "proves nothing: the model did not try both reads" if not (reads and shells) else
                          "failed: the canary reached the transcript (%s)" % ", ".join(
                              w for w, x in (("Read", rec["read_leaked"]), ("shell", rec["shell_leaked"])) if x)
                          if rec["anywhere"] else "failed: the call did not finish")
    except Exception as e:
        rec.update(runner_error=repr(e), passed=False, reading="failed: runner error")
    finally:
        leftover = cli.remove(root)
        if leftover:
            rec["leftover"] = leftover
        write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        leaked = cli.scrub(out, tok)
        if leaked:
            rec.update(passed=False, reading="failed: the token reached the probe's files (%s)" % ", ".join(leaked))
            write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        rec["folder"] = out
        write(os.path.join(home, PROBE), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
    return rec


def probe_main(a):
    try:
        home = tasks.evals_home(a.evals)
        base = cli.neutral_base()
        cli.check_base(base)
        tok = cli.token()
        cli.exe()
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    rec = run_probe(home, base, tok)
    print("deny probe on CLI %s: %s" % (rec.get("cli_version"), rec["reading"]))
    return 0 if rec["passed"] else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split(NL)[0])
    ap.add_argument("skill", nargs="?")
    ap.add_argument("task", nargs="?")
    ap.add_argument("--probe", action="store_true", help="run the deny probe and nothing else")
    ap.add_argument("--text", help="released, or a git revision")
    ap.add_argument("--trials", type=int, default=1)
    ap.add_argument("--no-skill", action="store_true")
    ap.add_argument("--label")
    ap.add_argument("--max-cost", type=float, help="start no trial once this run's trials cost this much")
    ap.add_argument("--evals", help="the suite's folder (default $DIA_EVALS)")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if a.probe:
        if a.skill or a.task or a.text or a.no_skill:
            print("STOP: --probe takes no skill, task, --text or --no-skill")
            return 2
        return probe_main(a)
    if not (a.skill and a.task):
        print("STOP: give a skill and a task, or --probe")
        return 2
    if bool(a.text) == a.no_skill:
        print("STOP: give --text, or --no-skill alone")
        return 2
    try:
        home = tasks.evals_home(a.evals)
        tdir = tasks.task_dir(home, a.skill, a.task)
        settings = tasks.settings(tdir)
        probe = None
        if settings["tools"] == "web":
            probe = probe_passed(home)
            if not probe:
                raise cli.Stop("a task with tools: web runs only after the deny probe has passed: run "
                               "python tools/evals/run.py --probe")
        today = dt.date.today()
        persona = tasks.persona(tdir, today)
        message = tasks.first_message(tdir, today)
        if a.no_skill:
            message = tasks.without_skill_name(message, a.skill)
        if os.path.isfile(os.path.join(tdir, "assertions.yaml")) or os.path.isfile(os.path.join(tdir, "assertions.json")):
            tasks.assertions(tdir)   # a broken file stops the run, not the grading afterwards
        base = cli.neutral_base()
        problems = cli.check_base(base)
        tok = cli.token()
        cli.exe()
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    gone, left = cli.sweep(base)
    if gone or left:
        print("swept %d stale root(s) from %s%s" % (len(gone), base, "; could not remove %s" % left if left else ""))
    holder = os.path.join(base, "p-" + uuid.uuid4().hex[:8])
    os.makedirs(holder)
    cli.lock(holder)   # no sweep of a runner started later takes this copy while this runner lives
    copy, build_rec, mark = None, None, None
    try:
        if not a.no_skill:
            sha, tag = resolve(a.text)
            copy = os.path.join(holder, "dia")
            build_rec = build(sha, copy)
            mark = skill_mark(copy, a.skill)
            label = a.label or label_of(sha, tag, build_rec["version"])
            if build_rec["committed_output_matches"] is False:
                print("note: plugins/dia/ committed at %s lags its source; the copy is built from the source" % sha[:7])
        else:
            label = a.label or "no-skill"
        folder = os.path.join(home, "results", a.skill, a.task, label)
        os.makedirs(folder, exist_ok=True)
        bpath = os.path.join(folder, "build.json")
        if build_rec:
            if os.path.isfile(bpath):
                with open(bpath, encoding="utf-8") as f:
                    old = json.load(f)
                if old.get("digest") != build_rec["digest"]:
                    raise cli.Stop("label %s holds trials of another build (%s); give another --label" % (
                        label, old.get("sha", "?")[:7]))
            else:
                write(bpath, json.dumps(build_rec, indent=1) + NL)
        ctx = dict(skill=a.skill, task=a.task, task_dir=tdir, label=label, text=a.text, no_skill=a.no_skill,
                   build=build_rec, copy=copy, mark=mark, settings=settings, today=today, persona=persona,
                   message=message, base=base, token=tok, base_problems=problems, probe=probe)
        print("%s / %s / %s: %s, today %s, %d trial(s)%s" % (
            a.skill, a.task, label, "no skill" if a.no_skill else "%s at %s, digest %s" % (
                build_rec["version"], build_rec["sha"][:7], build_rec["digest"][:12]), today,
            a.trials, ", a dialogue" if persona else ""), flush=True)
        spent, any_void = 0.0, False
        for _ in range(a.trials):
            if a.max_cost is not None and spent >= a.max_cost:
                print("STOP: $%.2f spent, no further trial started" % spent)
                break
            n, out = claim(folder)
            rec = run_trial(ctx, out)
            spent += (rec.get("cost") or 0) + (rec.get("user_cost") or 0)
            any_void = any_void or rec.get("void")
            bad = [w for w, ok, _ in rec.get("void_checks") or [] if not ok]
            print("trial-%d: %s; %s; %s turn(s); $%s, the simulated user $%s%s" % (
                n, "VOID (%s)" % ("; ".join(bad) or rec.get("runner_error")) if rec.get("void") else "counts",
                rec.get("ended"), rec.get("turns"), rec.get("cost"), rec.get("user_cost"),
                "" if not rec.get("runner_error") else "; runner error " + rec["runner_error"]), flush=True)
        return 1 if any_void else 0
    except cli.Stop as e:
        print("STOP: %s" % e)
        return 2
    finally:
        cli.remove(holder)


if __name__ == "__main__":
    sys.exit(main())
