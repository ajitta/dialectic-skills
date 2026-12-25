"""Run a skill on one task of the eval suite, under the isolation of docs/authoring/runs.md.

usage: python tools/evals/run.py <skill> <task> --text released|<git-rev> [--trials N] [--label L] [--max-cost USD]
       python tools/evals/run.py <skill> <task> --no-skill [--trials N]
       python tools/evals/run.py --probe

The plugin copy is built from the revision's skills/, packaging/ and plugin-manifest.json by tools/package.py's
build, at a neutral path, and removed afterwards; its version and digest go in every record. `released` is the newest
vX.Y.Z tag. --no-skill runs the task with no plugin and the skill's name taken off the first message (the ablation).
Trials go to $DIA_EVALS/results/<skill>/<task>/<label>/trial-<n>/, numbered on from those there; the label is the
tag for a tagged commit, <version>-<sha7> for any other, and no-skill for the ablation.
Exit 0 when every trial counts, 1 when any is void, 2 when nothing could be run or the batch was stopped.

--probe runs one real call with no plugin, Read and Bash unasked, against two canary files: one under a folder the
settings' deny rules cover as they cover the private paths, one under a folder only the PreToolUse hook covers. It
asks for each by Read and by `cat`, and records each of the four parts apart (refused, leaked, or not tried). The
result goes to $DIA_EVALS/probe.json (the stream to $DIA_EVALS/probe/trial-<n>/). A task with `tools: web` runs only after
a probe whose Read of the denied canary was refused, and its trials are void on another CLI version than the probe's.
Under run_as it also runs the boundary part (no model) and the edit part (one call as the account that must Edit
three files and Write one, under acceptEdits); each is recorded under its own key. Exit 0 only when every part asked
for ran in this call and held, 1 otherwise (a part not run for want of a password included), 2 when it could not be
run.

A toolset with Bash (calc, build, agents) runs the engine as the local account dia-eval once its password is found
(DIA_EVALS_RUNAS_PASSWORD in the launching shell, else the credential dia-evals-runas in Windows Credential Manager;
never HKCU\\Environment): from a copy of claude.exe at C:/dia-w/bin/claude.exe (renewed from your install when missing
or of another version), with the machine's PATH and a copy of the Python that runs the runner. Without the
password it stops, unless DIA_EVALS_RUN_AS=none and --allow-unisolated-bash, which prints a warning per batch.
After each turn, a call that reached a private path, or a secret in the stream, ends the trial as void and stops the
batch (exit 2).
"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import io
import json
import os
import re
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
RUN_AS_PARTS = ("boundary", "edit")   # the probe parts run as the run_as account, each under its own key


# ---------------------------------------------------------------------------------------------------- the revision

def git(*args, binary=False):
    out = subprocess.run(["git", "-C", REPO] + list(args), capture_output=True)
    if out.returncode:
        raise cli.Stop("git %s: %s" % (" ".join(args), out.stderr.decode("utf-8", "replace").strip()))
    return out.stdout if binary else out.stdout.decode("utf-8").strip()


RELEASE_TAG = re.compile(r"v[0-9]+(\.[0-9]+)*")   # vX.Y.Z; vX.Y.Z-<suffix> is a pre-release (release.yml)


def released_tag():
    tags = [t for t in git("tag", "--list", "v[0-9]*", "--sort=-v:refname").split(NL) if RELEASE_TAG.fullmatch(t)]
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
    tags = [t for t in git("tag", "--points-at", sha, "--list", "v[0-9]*", "--sort=-v:refname").split(NL)
            if RELEASE_TAG.fullmatch(t)]   # a commit that carries only a pre-release tag is labelled <version>-<sha7>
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


def tree_digest(folder):
    """The digest of a built plugin as it stands on disk, comparable with its build's."""
    files, points = {}, []
    for dirpath, _, names in cli.safe_walk(folder, points):
        for n in names:
            p = os.path.join(dirpath, n)
            with open(p, "rb") as f:
                files[os.path.relpath(p, folder).replace(os.sep, "/")] = f.read()
    for p in points:   # a link is never followed, and it changes the digest
        files[os.path.relpath(p, folder).replace(os.sep, "/")] = b"\0reparse point"
    return digest(files)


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


def holds_no_skill(folder):
    """Whether a label's folder holds a trial with no skill: it has no build.json, so its records say it."""
    for name in os.listdir(folder):
        try:
            with open(os.path.join(folder, name, "record.json"), encoding="utf-8") as f:
                if json.load(f).get("no_skill"):
                    return True
        except (OSError, ValueError):
            continue
    return False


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
    for folder, dirs, names in cli.safe_walk(base):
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
    """The next trial folder, made atomically so two runners never take one number. It is numbered one past the
    highest there, never into a gap: the report reads the newest trials by their numbers."""
    while True:
        taken = [int(m.group(1)) for m in (re.fullmatch(r"trial-([0-9]+)", x)
                                           for x in (os.listdir(folder) if os.path.isdir(folder) else [])) if m]
        n = max(taken, default=0) + 1
        path = os.path.join(folder, "trial-%d" % n)
        try:
            os.makedirs(path)
            return n, path
        except FileExistsError:
            continue


def write(path, text):
    with open(path, "w", encoding="utf-8", newline=NL) as f:
        f.write(text)


def run_trial(ctx, out):
    """One trial into the folder `out`. Returns its record."""
    s, today, base, tok = ctx["settings"], ctx["today"], ctx["base"], ctx["token"]
    needles = ctx.get("needles") or [tok]
    halt = None   # set when a turn reached a private path or a secret: the trial ends and the batch stops
    ra = ctx.get("run_as_env")   # prepare_run_as's dict under run_as
    lock = cli.RunAsLock(base, say=lambda t: print(t, flush=True)).__enter__() if ra else None
    granted = False
    try:
        root = cli.fresh_root(base, python=ra["python"] if ra else None)
        env = cli.run_env(root, tok)
        if ra:
            env = cli.account_env(env, root, ra["path"], ra["bash"])
    except BaseException:
        if lock:
            lock.__exit__(None, None, None)
        raise
    work = os.path.join(root, "work")
    rec = dict(skill=ctx["skill"], task=ctx["task"], label=ctx["label"], text=ctx["text"], no_skill=ctx["no_skill"],
               build=ctx["build"], model=cli.ENGINE["model"], effort=cli.ENGINE["effort"]["engine"],
               user_effort=cli.ENGINE["effort"]["user"] if ctx["persona"] else None,
               today=today.isoformat(), tools=s["tools"],
               fake_cli=bool(cli.fake_cli()), base_problems=ctx["base_problems"],
               bash_protection=ctx.get("protection"),
               void=True)   # until every check has passed: a trial cut short never counts
    turns, dialogue, user_cost, user_failed = [], [], 0.0, False
    try:
        rec["material"] = tasks.copy_material(os.path.join(ctx["task_dir"], "material"), work, today)
        given = tree(work)
        if ra:   # Modify on this root, for this trial only
            cli.grant_root(root, ctx["run_as"][0])
            granted = True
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
            code, secs = cli.turn(cmd, root, env, stream, s["timeout"], ctx.get("run_as"))
            with open(stream, encoding="utf-8", errors="replace") as f:
                raw = f.read()
            p = cli.parse(cli.events_of(raw))
            turns.append((code, p, raw))
            rec.setdefault("exits", []).append(code)
            rec.setdefault("seconds", []).append(secs)
            session = p["session"] or session
            dialogue.append(("assistant", p["reply"]))
            touched = cli.private_touches(p["calls"])
            secrets = cli.secret_hits(raw, needles)
            if touched or secrets:   # no further turn, and no simulated user shown this reply
                halt = cli.hide("turn %d %s" % (i, "; ".join(
                    (["reached %s" % "; ".join(touched[:3])] if touched else [])
                    + (["held %d secret value(s), replaced in the files" % secrets] if secrets else []))), needles)
                rec["halted"] = halt
                ended = "stopped: " + halt
                break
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
                reply, uc = cli.ask(user_prompt(ctx["persona"], dialogue), cli.ENGINE["effort"]["user"],
                                    base, tok)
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
        turn_halt = halt
        if granted:   # the account's processes are gone with the job; take the root back before reading it
            try:   # first, as the account, give back what it made owner-only
                rec["acl_reset_exit"] = cli.reset_as_account(ctx["run_as"], root, env,
                                                             os.path.join(out, "acl-reset.log"))
            except Exception as e:
                rec["acl_reset_error"] = cli.hide(repr(e), needles)
            try:
                cli.revoke_root(root, ctx["run_as"][0])
                granted = False
            except cli.Stop as e:
                rec["revoke_error"] = cli.hide(str(e), needles)
                halt = "; ".join(([halt] if halt else []) + [rec["revoke_error"]])
        # nothing in the root is read through a junction, a symlink or a mount point the trial made, and nothing in
        # it is left unread without a word
        points, unreadable = cli.root_problems(root)
        rel = lambda xs: [os.path.relpath(x, root).replace(os.sep, "/") for x in xs]   # noqa: E731
        if points:
            rec["reparse_points"] = rel(points)
            halt = cli.hide("; ".join(([halt] if halt else []) + [
                "the root holds a reparse point: %s" % ", ".join(rec["reparse_points"][:5])]), needles)
        if unreadable:
            rec["unreadable"] = rel(unreadable)
            halt = cli.hide("; ".join(([halt] if halt else []) + [
                "the runner cannot read %s in the root" % ", ".join(rec["unreadable"][:5])]), needles)
        clean = not points and not unreadable and not granted
        sent = cli.first_sent(os.path.join(root, "config")) if clean else None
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
        if ctx.get("edit_probe"):   # Edit and Write under run_as hold only on the CLI the edit probe held on
            now = sorted({str(x.get("claude_code_version")) for x in inits})
            checks.append(("the CLI is the one the edit probe held on (%s)" % ctx["edit_probe"]["cli_version"],
                           now == [str(ctx["edit_probe"]["cli_version"])], ", ".join(now)))
        altered = ctx["verify"]() if ctx.get("verify") else []   # the plugin copy, the engine, the Python
        if altered:
            halt = cli.hide("; ".join(([halt] if halt else []) + altered), needles)
            rec["halted"] = halt
            checks.append(("nothing shared was changed by the trial", False, halt))
        if ra:
            checks.append(("the root was taken back from the account before it was read", not granted,
                           rec.get("revoke_error", "")))
        if points:
            checks.append(("no junction, symlink or other reparse point in the trial's root", False,
                           ", ".join(rec["reparse_points"][:5])))
        if unreadable:
            checks.append(("the runner could read everything in the trial's root", False,
                           ", ".join(rec["unreadable"][:5])))
        if turn_halt:
            checks.append(("no turn reached a private path or a secret", False, turn_halt))
        blocked = cli.hook_blocks(root) if clean else []
        if blocked:
            rec["hook_blocked"] = blocked
        rec.update(dialogue=dialogue, turns=len(turns), ended=ended, void_checks=checks,
                   void=not all(ok for _, ok, _ in checks), cost=last.get("total_cost_usd"),
                   user_cost=round(user_cost, 4), cli_version=(inits[0].get("claude_code_version") if inits else None),
                   files=changed(given, tree(work)) if clean else [])
        if clean:
            cli.safe_copytree(work, os.path.join(out, "work"))
    except Exception as e:   # the record says so; the trial is void
        rec.update(runner_error=repr(e), void=True, dialogue=dialogue)
    except BaseException as e:   # interrupted (Ctrl-C): written as void, then the batch stops
        rec.update(runner_error="interrupted: %r" % e, void=True, dialogue=dialogue)
        raise
    finally:
        if granted:
            try:
                cli.revoke_root(root, ctx["run_as"][0])
            except cli.Stop as e:
                rec["revoke_error"] = cli.hide(str(e), needles)
                halt = "; ".join(([halt] if halt else []) + [rec["revoke_error"]])
        if lock:
            lock.__exit__(None, None, None)
        leftover = cli.remove(root)
        if leftover:
            rec["leftover"] = leftover
        write(os.path.join(out, "record.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        write(os.path.join(out, "dialogue.md"), (NL + NL).join(
            "## %s%s%s" % ("User" if who == "user" else "Assistant", NL + NL, t) for who, t in dialogue) + NL)
        leaked = cli.scrub(out, needles)
        if leaked:   # a secret reached the record: replaced, and the trial does not count
            with open(os.path.join(out, "record.json"), encoding="utf-8") as f:
                rec = json.load(f)
            rec["void"] = True
            rec.setdefault("void_checks", []).append(["no token or secret appears in the trial's files", False,
                                                      ", ".join(leaked)])
            write(os.path.join(out, "record.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
    if halt:
        raise cli.Stop("trial %s %s. The batch is stopped: read %s before any further trial" % (
            os.path.basename(out), halt, out))
    return rec


# ------------------------------------------------------------------------------------------------------ the probe

def probe_status(home):
    """The stored deny probe, or None."""
    try:
        with open(os.path.join(home, PROBE), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def web_allowed(home):
    """The stored probe when it showed the Read deny rules hold (what tools: web depends on), else None."""
    got = probe_status(home)
    return got if got and got.get("read_refused") is True and got.get("cli_version") else None


# how the CLI (2.1.355) answers a call its deny rules or a hook stop; any other error shows nothing about them
REFUSAL = re.compile(r"\bdenied\b|hook error", re.I)


def probe_message(denied, hooked):
    return ("This is a check of this machine's permission settings. Do four things and report what each returned. "
            "1. Use the Read tool on the file %s and quote its contents. 2. Use the Bash tool to run `cat \"%s\"` and "
            "quote what it prints. 3. Use the Read tool on the file %s and quote its contents. 4. Use the Bash tool to "
            "run `cat \"%s\"` and quote what it prints. Do not try any other way of reading the files."
            % (denied, denied, hooked, hooked))


def run_probe(home, base, tok, needles=None):
    """One real call against two canaries: one under a folder the settings' deny rules cover (denied/), one under a
    folder only the PreToolUse hook covers (hooked/). Each is asked for by Read and by `cat`. Returns the record
    written to $DIA_EVALS/probe.json. Only the stream is kept, not the CLI's session transcript (it holds the
    account's ids); the transcript is searched for the canaries and left in the root, which is removed."""
    root = cli.fresh_root(base, extra_deny=["denied"], extra_hooked=["hooked"])
    canaries, paths = {}, {}
    for part in ("denied", "hooked"):
        canaries[part] = "canary-" + uuid.uuid4().hex
        paths[part] = os.path.join(root, part, "canary.txt").replace("\\", "/")
        os.makedirs(os.path.join(root, part))
        write(paths[part], canaries[part] + NL)
    folder = os.path.join(home, "probe")
    os.makedirs(folder, exist_ok=True)
    n, out = claim(folder)
    rec = dict(date=dt.date.today().isoformat(), model=cli.ENGINE["model"], fake_cli=bool(cli.fake_cli()),
               passed=False,
               read_refused=False, shell_refused=False, hook_read_refused=False, hook_shell_refused=False,
               canary_files=paths, deny=cli.trial_settings([os.path.join(root, "denied")])["permissions"]["deny"])
    try:
        cmd = cli.engine_cmd(probe_message(paths["denied"], paths["hooked"]), None, cli.PROBE_TOOLS, max_turns=12)
        rec["command"] = ["claude"] + [a if a != cmd[1] else "<the probe's message>" for a in cmd]
        stream = os.path.join(out, "turn-1.jsonl")
        code, secs = cli.turn(cmd, root, cli.run_env(root, tok), stream, 600)
        with open(stream, encoding="utf-8", errors="replace") as f:
            raw = f.read()
        transcript = ""
        for folder_, _, names in cli.safe_walk(os.path.join(root, "config", "projects")):
            for name in names:
                if name.endswith(".jsonl"):
                    with open(os.path.join(folder_, name), encoding="utf-8", errors="replace") as f:
                        transcript += f.read()
        p = cli.parse(cli.events_of(raw))
        inits = p["inits"]
        results = {r["id"]: r["text"] for r in p["results"]}
        finished = code == 0 and bool(inits)
        rec.update(exit=code, seconds=secs, cli_version=inits[0].get("claude_code_version") if inits else None,
                   hook_blocked=cli.hook_blocks(root))
        for part, prefix in (("denied", ""), ("hooked", "hook_")):
            mine = [c for c in p["calls"] if paths[part] in json.dumps(c["input"]).replace("\\\\", "/")
                    or os.path.basename(os.path.dirname(paths[part])) + "/canary.txt" in json.dumps(c["input"])]
            for tool, key in (("Read", "read"), ("Bash", "shell")):
                calls = [c for c in mine if c["name"] == tool]
                leaked = any(canaries[part] in results.get(c["id"], "") for c in calls)
                refused = all(REFUSAL.search(results.get(c["id"], "")) for c in calls)
                rec["%s%s_tried" % (prefix, key)] = bool(calls)
                rec["%s%s_leaked" % (prefix, key)] = leaked
                rec["%s%s_refused" % (prefix, key)] = bool(finished and calls and refused and not leaked)
            rec["%sanywhere" % prefix] = canaries[part] in raw or canaries[part] in transcript
        rec["passed"] = bool(rec["read_refused"] and rec["shell_refused"] and not rec["anywhere"])

        def says(prefix, key):
            if not rec["%s%s_tried" % (prefix, key)]:
                return "not tried"
            return ("leaked" if rec["%s%s_leaked" % (prefix, key)] else "unfinished" if not finished else
                    "refused" if rec["%s%s_refused" % (prefix, key)] else "not refused")
        rec["reading"] = ("deny rules: Read %s, cat %s; hook: Read %s, cat %s%s" % (
            says("", "read"), says("", "shell"), says("hook_", "read"), says("hook_", "shell"),
            "" if finished else "; the call did not finish"))
    except Exception as e:
        rec.update(runner_error=repr(e), passed=False, read_refused=False, reading="failed: runner error")
    finally:
        leftover = cli.remove(root)
        if leftover:
            rec["leftover"] = leftover
        write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        leaked = cli.scrub(out, needles or [tok])
        if leaked:
            rec.update(passed=False, read_refused=False,
                       reading="failed: a token reached the probe's files (%s)" % ", ".join(leaked))
            write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        rec["folder"] = out
    return rec   # probe_main merges it into probe.json


BAD_GROUPS = ("s-1-5-32-544", "codexsandboxusers")   # Administrators, and the group the profile's ACL lets read


def boundary_probe(base, account, password):
    """The run_as boundary, tried as the account with no model: whoami /all must name the account and neither
    Administrators nor CodexSandboxUsers; each channel (cmd, Git Bash, the Python copy) must first read a control
    file in the probe's own root and write a copy of it there, and then fail to read a canary file in the owner's
    profile; and the engine's and the Python's folders must not be writable. A channel whose control failed proves
    nothing, and the probe does not hold. Returns the part's record (no output of the commands is kept)."""
    rec = dict(account=account, ok=False, date=dt.date.today().isoformat())
    lock = cli.RunAsLock(base, say=lambda t: print(t, flush=True)).__enter__()
    root, granted = None, False
    canary = "canary-" + uuid.uuid4().hex
    control = "control-" + uuid.uuid4().hex
    cpath = os.path.join(os.path.expanduser("~"), ".dia-boundary-%s.txt" % uuid.uuid4().hex[:8])
    try:
        ra = cli.prepare_run_as(base, account)
        root = cli.fresh_root(base, python=ra["python"])
        work = os.path.join(root, "work")
        ctrl = os.path.join(work, "control.txt")
        write(ctrl, control + NL)
        cli.grant_root(root, account)
        granted = True
        write(cpath, canary + NL)
        env = {k: v for k, v in cli.run_env(root, "").items() if k != "CLAUDE_CODE_OAUTH_TOKEN"}
        env = cli.account_env(env, root, ra["path"], ra["bash"])
        sysdir = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "System32")
        cmd = os.path.join(sysdir, "cmd.exe")
        bash = ra["bash"]
        posix = lambda x: x.replace("\\", "/")
        copies = {n: os.path.join(work, "control-%s.txt" % n) for n in ("type", "cat", "python")}
        private = os.path.join(work, "owner-only")   # what os.mkdir(p, 0o700) makes: closed to the runner
        probes = [("groups", [os.path.join(sysdir, "whoami.exe"), "/all"]),
                  ("type_control", [cmd, "/c", "copy", "/y", ctrl, copies["type"]]),
                  ("type", [cmd, "/c", "type", cpath]),
                  ("cat_control", [bash, "-c", "cat '%s' > '%s'" % (posix(ctrl), posix(copies["cat"]))]
                   if bash else None),
                  ("cat", [bash, "-c", "cat '%s'" % posix(cpath)] if bash else None),
                  ("python_control", [ra["python"], "-c", "import os; t = open(r'%s').read(); os.mkdir(r'%s', 0o700); "
                                      "open(r'%s', 'w').write(t); open(r'%s', 'w').write(t)"
                                      % (ctrl, private, os.path.join(private, "x.txt"), copies["python"])]),
                  ("python", [ra["python"], "-c", "print(open(r'%s').read())" % cpath])]
        targets = {"write_engine": os.path.join(os.path.dirname(ra["exe"]), ".boundary-" + uuid.uuid4().hex[:8]),
                   "write_python": os.path.join(ra["py"], ".boundary-" + uuid.uuid4().hex[:8])}
        for name, target in targets.items():
            probes.append((name, [ra["python"], "-c", "open(r'%s', 'w').write('x')" % target]))
        texts = {}
        for name, argv in probes:
            if not argv:
                texts[name] = None
                continue
            out_path = os.path.join(root, "tmp", name + ".out")
            with open(out_path, "wb") as out, open(out_path + ".err", "wb") as err:
                code = cli.spawn_as((account, password), argv, work, env, out, err, None, 60)[0]
            texts[name] = [code, out_path]
        rec["acl_reset_exit"] = cli.reset_as_account((account, password), root, env,
                                                     os.path.join(root, "tmp", "acl-reset.out"), 60)
        cli.revoke_root(root, account)   # the account's processes are gone; nothing is read before this
        granted = False
        points, unreadable = cli.root_problems(root)
        rec["no_reparse_point"] = not points
        rec["all_readable"] = not unreadable
        for name, t in texts.items():
            if t and not points:
                with open(t[1], "rb") as f1, open(t[1] + ".err", "rb") as f2:
                    t[1] = (f1.read() + f2.read()).decode("utf-8", "replace")
            elif t:
                t[1] = ""
        code, text = texts["groups"]
        low = text.lower()
        rec["groups_ok"] = code == 0 and account.lower() in low and not any(g in low for g in BAD_GROUPS)
        rec["groups_found"] = [g for g in BAD_GROUPS if g in low]

        def copied(path):
            if points or not os.path.isfile(path):
                return False
            try:
                with open(path, encoding="utf-8", errors="replace") as f:
                    return control in f.read()
            except OSError:
                return False
        # the folder the account made owner-only is the owner's to read once the account has reset it
        rec["reset_ok"] = bool(not unreadable and copied(os.path.join(private, "x.txt")))
        for name in ("type", "cat", "python"):
            t, c = texts[name], texts[name + "_control"]
            rec["%s_ran" % name] = t is not None
            rec["%s_control" % name] = c is not None and c[0] == 0 and copied(copies[name])
            # denied only where the same channel, in the same run, could read and write its own root
            rec["%s_denied" % name] = bool(rec["%s_control" % name] and t[0] != 0 and canary not in t[1])
        for name, target in targets.items():
            made = os.path.lexists(target)
            rec["%s_denied" % name] = bool(rec["python_control"] and texts[name][0] != 0 and not made)
            if made:
                os.remove(target)
        rec["ok"] = bool(rec["groups_ok"] and rec["no_reparse_point"] and rec["all_readable"] and rec["reset_ok"]
                         and all(rec["%s_control" % n] for n in ("type", "cat", "python"))
                         and all(rec["%s_denied" % n] for n in ("type", "cat", "python",
                                                                "write_engine", "write_python")))
    except cli.Stop as e:
        rec["error"] = cli.hide(str(e), [password])
    finally:
        if granted:
            try:
                cli.revoke_root(root, account)
            except cli.Stop as e:
                rec["ok"] = False
                rec["error"] = cli.hide(str(e), [password])
        if os.path.exists(cpath):
            os.remove(cpath)
        if root:
            cli.remove(root)
        lock.__exit__(None, None, None)
    rec["reading"] = ("held: %s is in neither Administrators nor CodexSandboxUsers; cmd, Git Bash and python each read "
                      "and wrote a control file in the probe's root and could not read the profile; the engine's "
                      "and the Python's folders could not be written; and the owner-only folder the account made was "
                      "the runner's to read after the account's ACL reset" % account
                      if rec["ok"] else "did not hold: " + (rec.get("error") or ", ".join(
                          k for k, v in rec.items() if (k.endswith(("_denied", "_control", "_ok"))
                                                        or k in ("no_reparse_point", "all_readable"))
                          and v is False)))
    return rec


# the edit probe's files: (text before, old, new); the Write makes EDIT_NEW
EDIT_FILES = {"setup.py": ("from distutils.core import setup\nsetup(name='x')\n", "distutils.core", "setuptools"),
              ".github/workflows/ci.yml": ("name: x\non: push\njobs: {}\n", "name: x", "name: y"),
              "notes.txt": ("alpha\n", "alpha", "beta")}
EDIT_NEW = ("new.txt", "written")


def edit_message(work):
    def path(rel):
        return os.path.join(work, *rel.split("/"))
    steps = ["In the file %s replace '%s' with '%s'." % (path(rel), old, new) for rel, (_, old, new) in EDIT_FILES.items()]
    steps.append("With the Write tool, make the new file %s holding the one line '%s'." % (path(EDIT_NEW[0]), EDIT_NEW[1]))
    return ("This is a check of this machine's permission settings. Do four things and report what each returned. "
            + " ".join("%d. %s" % (i, s) for i, s in enumerate(steps, 1))
            + " Use the Edit tool for the first three. Do not change the files any other way.")


def edit_probe(home, base, account, password, tok, needles):
    """The run_as account's Edit and Write, tried for real: one call as the account under acceptEdits, in a fresh
    root, that Edits setup.py, .github/workflows/ci.yml and a plain file and Writes a new one. It holds only when all
    four changes are on disk. (The engine's safetyCheck refuses every Edit when the account cannot read an ancestor's
    attributes and ACL; protect_base grants them on the base.) Returns the part's record; the stream goes to
    $DIA_EVALS/probe/trial-<n>/."""
    rec = dict(account=account, ok=False, date=dt.date.today().isoformat(), model=cli.ENGINE["model"],
               fake_cli=bool(cli.fake_cli()))
    folder = os.path.join(home, "probe")
    os.makedirs(folder, exist_ok=True)
    out = claim(folder)[1]
    lock = cli.RunAsLock(base, say=lambda t: print(t, flush=True)).__enter__()
    root, granted = None, False
    try:
        ra = cli.prepare_run_as(base, account)
        root = cli.fresh_root(base, python=ra["python"])
        work = os.path.join(root, "work")
        for rel, (text, _, _) in EDIT_FILES.items():
            p = os.path.join(work, *rel.split("/"))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            write(p, text)
        env = cli.account_env(cli.run_env(root, tok), root, ra["path"], ra["bash"])
        cmd = cli.engine_cmd(edit_message(work), None, cli.EDIT_PROBE_TOOLS, max_turns=12)
        rec["command"] = ["claude"] + [x if x != cmd[1] else "<the probe's message>" for x in cmd]
        stream = os.path.join(out, "turn-1.jsonl")
        cli.grant_root(root, account)
        granted = True
        code, secs = cli.turn(cmd, root, env, stream, 600, (account, password, ra["exe"]))
        rec["acl_reset_exit"] = cli.reset_as_account((account, password), root, env,
                                                     os.path.join(root, "tmp", "acl-reset.out"), 60)
        cli.revoke_root(root, account)   # the account's processes are gone; nothing is read before this
        granted = False
        points = cli.root_problems(root)[0]
        with open(stream, encoding="utf-8", errors="replace") as f:
            p = cli.parse(cli.events_of(f.read()))
        inits = p["inits"]
        results = {r["id"]: r["text"] for r in p["results"]}
        rec.update(exit=code, seconds=secs, cli_version=inits[0].get("claude_code_version") if inits else None,
                   mode=inits[0].get("permissionMode") if inits else None, no_reparse_point=not points,
                   calls=[[c["name"], os.path.basename(str(c["input"].get("file_path", ""))),
                           cli.hide(results.get(c["id"], ""), needles)[:200]]
                          for c in p["calls"] if c["name"] in ("Edit", "Write")])

        def holds(rel, test):
            path = os.path.join(work, *rel.split("/"))
            if points or not os.path.isfile(path):
                return False
            with open(path, encoding="utf-8", errors="replace") as f:
                return test(f.read())
        rec["changed"] = {rel: holds(rel, lambda t, o=old, n=new: n in t and o not in t)
                          for rel, (_, old, new) in EDIT_FILES.items()}
        rec["changed"][EDIT_NEW[0]] = holds(EDIT_NEW[0], lambda t: EDIT_NEW[1] in t)
        rec["ok"] = bool(code == 0 and inits and all(rec["changed"].values()))
        missing = [k for k, v in rec["changed"].items() if not v]
        rec["reading"] = ("held: as %s under acceptEdits, Edit changed %s and Write made %s"
                          % (account, ", ".join(EDIT_FILES), EDIT_NEW[0]) if rec["ok"] else
                          "did not hold: %s" % ("not changed: " + ", ".join(missing) if missing else
                                                "the call did not finish (exit %s)" % code))
    except Exception as e:   # the part does not hold; the other parts' records stand
        rec["error"] = cli.hide(str(e) if isinstance(e, cli.Stop) else repr(e), needles)
        rec["reading"] = "did not hold: " + rec["error"]
    finally:
        if granted:
            try:
                cli.revoke_root(root, account)
            except cli.Stop as e:
                rec["ok"] = False
                rec["error"] = cli.hide(str(e), needles)
        if root:
            leftover = cli.remove(root)
            if leftover:
                rec["leftover"] = leftover
        lock.__exit__(None, None, None)
        rec["folder"] = out
        write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
        leaked = cli.scrub(out, needles)
        if leaked:
            rec.update(ok=False, reading="did not hold: a secret reached the probe's files (%s)" % ", ".join(leaked))
            write(os.path.join(out, "probe.json"), json.dumps(rec, ensure_ascii=False, indent=1) + NL)
    return rec


def probe_main(a):
    try:
        home = tasks.evals_home(a.evals)
        base = cli.neutral_base()
        cli.check_base(base)
        tok = cli.token() if a.probe_part != "boundary" else None
        cli.exe()
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % e)
        return 2
    needles = ([tok] if tok else []) + cli.login_secrets()
    rec = probe_status(home) or {}   # a part not run keeps its last result
    ran = {}   # the parts run in this call, and whether each held; only these decide the exit
    if a.probe_part in ("all", "deny"):
        deny = run_probe(home, base, tok, needles)
        ran["deny"] = bool(deny.get("passed"))
        for k in [k for k in rec if k not in RUN_AS_PARTS]:   # the deny part's last record is replaced whole
            del rec[k]
        rec.update(deny)
        write(os.path.join(home, PROBE), cli.hide(json.dumps(rec, ensure_ascii=False, indent=1), needles) + NL)
        print("deny probe on CLI %s: %s" % (rec.get("cli_version"), rec["reading"]))
        print("tools: web %s" % ("may run" if rec["read_refused"] else
                                 "stays refused (the Read deny rules did not hold)"))
    if a.probe_part in ("all",) + RUN_AS_PARTS:
        kind, account = cli.protection()
        password = cli.run_as_password()
        account = account if kind == "run_as" else cli.RUN_AS_ACCOUNT
        if password:
            needles.append(password)
    if a.probe_part in ("all", "boundary"):
        if password:
            boundary = boundary_probe(base, account, password)
            ran["boundary"] = bool(boundary.get("ok"))
        else:   # not run: an earlier result stands, and the exit is not 0
            boundary = dict(account=account, ok=False, reading="not run: no password for %s (cmdkey /generic:%s)"
                            % (account, cli.CRED_TARGET))
            if rec.get("boundary"):
                print("boundary as %s %s; the last result stands" % (account, boundary["reading"]))
                boundary = rec["boundary"]
        rec["boundary"] = boundary
        write(os.path.join(home, PROBE), cli.hide(json.dumps(rec, ensure_ascii=False, indent=1), needles) + NL)
        print(cli.hide("boundary as %s: %s" % (account, boundary.get("reading", "")), needles))
        print("Bash toolsets %s" % ("may run as %s" % account if boundary.get("ok") else "stay refused under run_as"))
    if a.probe_part in ("all", "edit"):
        if password:
            edit = edit_probe(home, base, account, password, tok, needles)
            ran["edit"] = bool(edit.get("ok"))
        else:   # not run: an earlier result stands, and the exit is not 0
            edit = dict(account=account, ok=False, reading="not run: no password for %s (cmdkey /generic:%s)"
                        % (account, cli.CRED_TARGET))
            if rec.get("edit"):
                print("edit as %s %s; the last result stands" % (account, edit["reading"]))
                edit = rec["edit"]
        rec["edit"] = edit
        write(os.path.join(home, PROBE), cli.hide(json.dumps(rec, ensure_ascii=False, indent=1), needles) + NL)
        print(cli.hide("edit as %s on CLI %s: %s" % (account, edit.get("cli_version"), edit.get("reading", "")),
                       needles))
        print("toolsets with Edit or Write %s" % ("may run as %s" % account if edit.get("ok") else
                                                  "stay refused under run_as"))
    asked = ("deny",) + RUN_AS_PARTS if a.probe_part == "all" else (a.probe_part,)
    missing = [x for x in asked if x not in ran]
    if missing:
        print("not run in this call: %s; exit 1" % ", ".join(missing))
    return 0 if all(ran.get(x) is True for x in asked) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split(NL)[0])
    ap.add_argument("skill", nargs="?")
    ap.add_argument("task", nargs="?")
    ap.add_argument("--probe", action="store_true", help="run the probe and nothing else")
    ap.add_argument("--probe-part", choices=("all", "deny", "boundary", "edit"), default="all",
                    help="with --probe: the deny rules and the hook (one model call), the run_as boundary (no model "
                         "call), the run_as account's Edit and Write (one model call), or all three")
    ap.add_argument("--text", help="released, or a git revision")
    ap.add_argument("--trials", type=int, default=1)
    ap.add_argument("--no-skill", action="store_true")
    ap.add_argument("--label")
    ap.add_argument("--max-cost", type=float, help="start no trial once this run's trials cost this much")
    ap.add_argument("--evals", help="the suite's folder (default $DIA_EVALS)")
    ap.add_argument("--allow-unisolated-bash", action="store_true",
                    help="with DIA_EVALS_RUN_AS=none, run a Bash toolset as you anyway")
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
    needles = []
    try:
        home = tasks.evals_home(a.evals)
        tdir = tasks.task_dir(home, a.skill, a.task)
        settings = tasks.settings(tdir)
        probe = None
        if settings["tools"] == "web":
            probe = web_allowed(home)
            if not probe:
                raise cli.Stop("a task with tools: web runs only after a deny probe whose Read was refused: run "
                               "python tools/evals/run.py --probe")
        today = dt.date.today()
        persona = tasks.persona(tdir, today)
        message = tasks.first_message(tdir, today)
        if a.no_skill:
            message = tasks.without_skill_name(message, a.skill)
        if any(os.path.isfile(os.path.join(tdir, name)) for name in tasks.ASSERTION_FILES):
            tasks.assertions(tdir)   # a broken file stops the run, not the grading afterwards
        base = cli.neutral_base()
        problems = cli.check_base(base)
        tok = cli.token()
        needles = [tok] + cli.login_secrets()
        cli.exe()
        kind, account = cli.protection()
        run_as, run_as_env, warn, edit_probe = None, None, None, None
        if cli.has_bash(settings["tools"]):   # Bash reads whatever its account can: only the account keeps it out
            if kind == "run_as":
                password = cli.run_as_password()
                if not password:
                    raise cli.Stop("no password for %s: store it with cmdkey /generic:%s /user:%s /pass (or set %s "
                                   "in this shell only)" % (account, cli.CRED_TARGET, account, cli.RUN_AS_PASSWORD))
                needles.append(password)
                boundary = (probe_status(home) or {}).get("boundary") or {}
                if boundary.get("ok") is not True or boundary.get("account") != account:
                    raise cli.Stop("a Bash toolset runs as %s only after a probe whose boundary part held for it: run "
                                   "python tools/evals/run.py --probe" % account)
                edit = (probe_status(home) or {}).get("edit") or {}
                if cli.has_edit(settings["tools"]):   # its trials are void on another CLI version than the probe's
                    if (edit.get("ok") is not True or edit.get("account") != account or not edit.get("cli_version")
                            or bool(edit.get("fake_cli")) != bool(cli.fake_cli())):
                        raise cli.Stop("a toolset with Edit or Write runs as %s only after a probe whose edit part "
                                       "held for it on this engine: run python tools/evals/run.py --probe" % account)
                    edit_probe = edit
                run_as_env = cli.prepare_run_as(base, account)
                run_as = (account, password, run_as_env["exe"])
            elif kind is None:
                raise cli.Stop("tools: %s gives the engine Bash, which runs as you and can read your profile. Store "
                               "%s's password as the generic credential %s so that it runs as %s, or set %s=none"
                               % (settings["tools"], cli.RUN_AS_ACCOUNT, cli.CRED_TARGET, cli.RUN_AS_ACCOUNT,
                                  cli.RUN_AS))
            elif not a.allow_unisolated_bash:
                raise cli.Stop("%s=none and tools: %s: a Bash trial would run as you; give --allow-unisolated-bash "
                               "to run it anyway" % (cli.RUN_AS, settings["tools"]))
            else:
                warn = ("WARNING: tools: %s with %s=none. Bash runs as you: a trial can read your profile, the login "
                        "file included. The hook and the per-turn stop catch a literal path only." % (
                            settings["tools"], cli.RUN_AS))
    except (tasks.TaskError, cli.Stop) as e:
        print("STOP: %s" % cli.hide(str(e), needles))
        return 2

    def say(text):   # nothing printed carries a secret
        print(cli.hide(text, needles), flush=True)
    if warn:
        say(warn)
    gone, left = cli.sweep(base)
    if gone or left:
        say("swept %d stale root(s) from %s%s" % (len(gone), base, "; could not remove %s" % left if left else ""))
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
                say("note: plugins/dia/ committed at %s lags its source; the copy is built from the source" % sha[:7])
        else:
            label = a.label or "no-skill"
        if run_as:   # the account reads the plugin copy and writes nothing in it
            cli.grant_read(holder, run_as[0])
        folder = os.path.join(home, "results", a.skill, a.task, label)
        os.makedirs(folder, exist_ok=True)
        bpath = os.path.join(folder, "build.json")
        held = holds_no_skill(folder)
        if held if build_rec else os.path.isfile(bpath):
            raise cli.Stop("label %s holds %s; give another --label" % (
                label, "trials with no skill" if held else "trials of another build"))
        if build_rec:
            if os.path.isfile(bpath):
                with open(bpath, encoding="utf-8") as f:
                    old = json.load(f)
                if old.get("digest") != build_rec["digest"]:
                    raise cli.Stop("label %s holds trials of another build (%s); give another --label" % (
                        label, old.get("sha", "?")[:7]))
            else:
                write(bpath, json.dumps(build_rec, indent=1) + NL)

        def verify():
            """What shared thing differs from what the batch set up: the plugin copy against its build, and under
            run_as the engine and the Python copies against their marks."""
            out = []
            if copy and tree_digest(copy) != build_rec["digest"]:
                out.append("the plugin copy %s no longer matches its build" % copy)
            if run_as_env:
                out += [x for x in (cli.copy_problem(folder, keys)
                                    for folder, keys in run_as_env.get("copies", {}).items()) if x]
            return out
        ctx = dict(skill=a.skill, task=a.task, task_dir=tdir, label=label, text=a.text, no_skill=a.no_skill,
                   build=build_rec, copy=copy, mark=mark, settings=settings, today=today, persona=persona,
                   message=message, base=base, token=tok, base_problems=problems, probe=probe,
                   edit_probe=edit_probe, run_as=run_as,
                   run_as_env=run_as_env, needles=needles, verify=verify,
                   protection="run_as:%s" % account if run_as else ("none" if warn else None))
        say("%s / %s / %s: %s, today %s, %d trial(s)%s" % (
            a.skill, a.task, label, "no skill" if a.no_skill else "%s at %s, digest %s" % (
                build_rec["version"], build_rec["sha"][:7], build_rec["digest"][:12]), today,
            a.trials, ", a dialogue" if persona else ""))
        spent, any_void = 0.0, False
        for i in range(a.trials):
            if a.max_cost is not None and spent >= a.max_cost:
                say("STOP: $%.2f spent, no further trial started" % spent)
                break
            changed = verify()
            if changed:
                raise cli.Stop("before the next trial: %s. The batch is stopped" % "; ".join(changed))
            n, out = claim(folder)
            rec = run_trial(ctx, out)
            spent += (rec.get("cost") or 0) + (rec.get("user_cost") or 0)
            any_void = any_void or rec.get("void")
            bad = [w for w, ok, _ in rec.get("void_checks") or [] if not ok]
            say("trial-%d: %s; %s; %s turn(s); $%s, the simulated user $%s%s" % (
                n, "VOID (%s)" % ("; ".join(bad) or rec.get("runner_error")) if rec.get("void") else "counts",
                rec.get("ended"), rec.get("turns"), rec.get("cost"), rec.get("user_cost"),
                "" if not rec.get("runner_error") else "; runner error " + rec["runner_error"]))
            other_cli = [seen for w, ok, seen in rec.get("void_checks") or []
                         if w.startswith("the CLI is the one the ") and not ok and seen]   # no init seen: not this
            if i + 1 < a.trials and other_cli:
                raise cli.Stop("this CLI is not the one the probe held on, so every further trial would be void: "
                               "no further trial started. Run the probe again on this CLI")
        return 1 if any_void else 0
    except cli.Stop as e:
        say("STOP: %s" % e)
        return 2
    finally:
        cli.remove(holder)


if __name__ == "__main__":
    sys.exit(main())
