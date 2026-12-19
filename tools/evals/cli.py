"""The `claude -p` wrapper every eval process goes through: isolation, one call, the stream read, the void checks.

Isolation (docs/authoring/runs.md): each process gets a fresh root at a neutral path outside the user's home and the
repository, holding `config/` (CLAUDE_CONFIG_DIR, only a settings.json that turns account sync off), `home/` (empty;
HOME and USERPROFILE point at it), `work/` (the working folder) and `tmp/`. Every CLAUDE* and ANTHROPIC* variable of
the caller is dropped; the token goes in as CLAUDE_CODE_OAUTH_TOKEN and nowhere else; ENABLE_CLAUDEAI_MCP_SERVERS is
false. Set DIA_EVALS_CLI to a fake CLI (a .py file or an executable) to run all of it offline.
"""
import json
import os
import shutil
import stat
import subprocess
import sys
import time
import uuid

MODEL = "claude-opus-5-5"
ENGINE_EFFORT = "high"
USER_EFFORT = "low"
GRADER_EFFORT = "high"
NL = "\n"
NO_SYNC = {"syncClaudeAiSkills": False, "syncClaudeAiPlugins": False}
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# name: (tools given, tools allowed without asking, permission mode); Skill is in every set, so a run without the
# plugin can still call a skill of the CLI's own, and the void check sees it
TOOLSETS = {
    "chat": ("Skill,Read,Glob", "Read,Glob", None),
    "calc": ("Skill,Read,Glob,Grep,Bash", "Bash", None),
    "edit": ("Skill,Read,Glob,Grep,Write,Edit", "Write,Edit", "acceptEdits"),
    "build": ("Skill,Read,Glob,Grep,Bash,Write,Edit", "Bash,Write,Edit", "acceptEdits"),
    "agents": ("Skill,Read,Glob,Grep,Bash,Write,Edit,Agent,Task,SendMessage",
               "Bash,Write,Edit,Agent,Task,SendMessage", "acceptEdits"),
}


class Stop(Exception):
    """A condition under which nothing may be run; the message says which."""


# ---------------------------------------------------------------------------------------------------------- the CLI

def fake_cli():
    return os.environ.get("DIA_EVALS_CLI") or None


def exe():
    fake = fake_cli()
    if fake:
        return [sys.executable, fake] if fake.endswith(".py") else [fake]
    found = shutil.which("claude")
    if not found:
        raise Stop("no `claude` on PATH")
    return [found]


def token():
    """The access token, for the environment only. DIA_EVALS_TOKEN, else the login file, with 90 minutes left."""
    if fake_cli():
        return "fake-token"
    tok = os.environ.get("DIA_EVALS_TOKEN")
    if tok:
        return tok
    path = os.path.join(os.path.expanduser("~"), ".claude", ".credentials.json")
    try:
        with open(path, encoding="utf-8") as f:
            cred = json.load(f)["claudeAiOauth"]
    except (OSError, ValueError, KeyError):
        raise Stop("no token: set DIA_EVALS_TOKEN or log in")
    minutes = (cred.get("expiresAt", 0) / 1000 - time.time()) / 60
    if not cred.get("accessToken") or minutes < 90:
        raise Stop("the login token expires in %d minutes; renew it outside a run first" % minutes)
    return cred["accessToken"]


# ----------------------------------------------------------------------------------------------------- isolation

def neutral_base():
    """Where roots and plugin copies go: DIA_EVALS_ROOT, else C:/dia-w on Windows and <tmp>/dia-w elsewhere."""
    base = os.environ.get("DIA_EVALS_ROOT")
    if not base:
        base = "C:/dia-w" if os.name == "nt" else os.path.join("/tmp", "dia-w")
    return os.path.abspath(base)


def _inside(path, parent):
    path, parent = os.path.normcase(os.path.abspath(path)), os.path.normcase(os.path.abspath(parent))
    return path == parent or path.startswith(parent.rstrip("\\/") + os.sep)


def base_problems(base):
    """Why a base would let a run see the user's own setup: under the home, the CLI walks up past the moved HOME and
    lists the user's skills; under the repository, CLAUDE.md and AGENTS.md load."""
    out = []
    home = os.path.expanduser("~")
    if _inside(base, home):
        out.append("%s is inside the home folder %s" % (base, home))
    if _inside(base, REPO):
        out.append("%s is inside the repository" % base)
    return out


def check_base(base):
    problems = base_problems(base)
    if problems and not fake_cli():
        raise Stop("; ".join(problems) + ": set DIA_EVALS_ROOT to a neutral path such as C:/dia-w")
    return problems


def fresh_root(base):
    root = os.path.join(base, uuid.uuid4().hex[:8])
    for part in ("config", "home", "work", "tmp"):
        os.makedirs(os.path.join(root, part))
    with open(os.path.join(root, "config", "settings.json"), "w", encoding="utf-8", newline=NL) as f:
        json.dump(NO_SYNC, f)
    return root


def run_env(root, tok, base_env=None):
    env = {k: v for k, v in (os.environ if base_env is None else base_env).items()
           if not (k.upper().startswith("CLAUDE") or k.upper().startswith("ANTHROPIC") or k == "DIA_EVALS_TOKEN")}
    home, tmp = os.path.join(root, "home"), os.path.join(root, "tmp")
    env.update(CLAUDE_CONFIG_DIR=os.path.join(root, "config"), CLAUDE_CODE_OAUTH_TOKEN=tok,
               ENABLE_CLAUDEAI_MCP_SERVERS="false", HOME=home, USERPROFILE=home, TMP=tmp, TEMP=tmp, TMPDIR=tmp)
    if fake_cli():   # the fake reads it to find a test's knobs; the real CLI never sees it
        env["DIA_EVALS_CLI"] = fake_cli()
    return env


def remove(path):
    """Delete a folder that may hold read-only files (git objects on Windows) without a silent leftover."""
    def again(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)
    if os.path.exists(path):
        if sys.version_info >= (3, 12):
            shutil.rmtree(path, onexc=again)
        else:
            shutil.rmtree(path, onerror=again)


# ------------------------------------------------------------------------------------------------------- one call

def engine_cmd(message, plugin, tools, session=None, max_turns=100, add_dir=False):
    names, allowed, perm = TOOLSETS[tools]
    cmd = ["-p", message, "--model", MODEL, "--effort", ENGINE_EFFORT, "--max-turns", str(max_turns),
           "--output-format", "stream-json", "--verbose", "--tools", names, "--allowedTools", allowed]
    if plugin:
        cmd += ["--plugin-dir", plugin]
        if add_dir:
            cmd += ["--add-dir", plugin]
    if perm:
        cmd += ["--permission-mode", perm]
    if session:
        cmd += ["--resume", session]
    return cmd


def turn(cmd, root, env, stream_path, timeout=1800):
    """One engine turn; the raw stream is written to stream_path, anything on stderr beside it (.stderr.txt).
    Returns (exit code, seconds)."""
    started = time.time()
    err = stream_path[:-len(".jsonl")] + ".stderr.txt" if stream_path.endswith(".jsonl") else stream_path + ".stderr"
    try:
        with open(stream_path, "wb") as out, open(err, "wb") as errs:
            code = subprocess.run(exe() + cmd, cwd=os.path.join(root, "work"), env=env, stdout=out, stderr=errs,
                                  stdin=subprocess.DEVNULL, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        code = "timeout"
    if os.path.isfile(err) and not os.path.getsize(err):
        os.remove(err)
    return code, round(time.time() - started)


def ask(prompt, effort, base, tok, timeout=900):
    """One plain call with no plugin and no tools, in a root of its own (the simulated user, the grader).
    Returns (text, cost); ("", 0) when the call fails."""
    root = fresh_root(base)
    try:
        cmd = exe() + ["-p", prompt, "--model", MODEL, "--effort", effort, "--tools", "", "--max-turns", "2",
                       "--output-format", "json"]
        out = subprocess.run(cmd, cwd=os.path.join(root, "work"), env=run_env(root, tok), capture_output=True,
                             text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                             timeout=timeout).stdout
        data = json.loads(out)
        if data.get("is_error"):
            return "", data.get("total_cost_usd") or 0
        return str(data.get("result", "")).strip(), data.get("total_cost_usd") or 0
    except (subprocess.TimeoutExpired, ValueError, AttributeError):
        return "", 0
    finally:
        remove(root)


# ------------------------------------------------------------------------------------------------ reading a stream

def events_of(text):
    out = []
    for line in text.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict):
            out.append(e)
    return out


def _blocks(e):
    msg = e.get("message")
    content = msg.get("content") if isinstance(msg, dict) else None
    return [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []


def result_text(content):
    if isinstance(content, list):
        return NL.join(str(x.get("text", "")) for x in content if isinstance(x, dict))
    return str(content or "")


def parse(events):
    """One turn's events -> dict: reply, result event, session, inits, main-thread tool calls, all tool results."""
    reply, res, session, inits, calls, results, blocks = "", None, None, [], [], [], []
    for e in events:
        session = e.get("session_id") or session
        if e.get("type") == "system" and e.get("subtype") == "init":
            inits.append(e)
        main = e.get("parent_tool_use_id") is None
        for b in _blocks(e):
            if b.get("type") == "tool_use":
                calls.append(dict(id=b.get("id"), name=b.get("name"), input=b.get("input") or {}, main=main))
            elif b.get("type") == "tool_result":
                results.append(dict(id=b.get("tool_use_id"), text=result_text(b.get("content")), main=main))
            elif b.get("type") == "text" and e.get("type") == "assistant" and main and str(b.get("text", "")).strip():
                blocks.append(b["text"])
        if e.get("type") == "result":
            res, reply = e, str(e.get("result", ""))
    # when a late note follows the report, the longest block of the turn is the report
    longest = max(blocks, key=len) if blocks else ""
    if len(longest) > 3 * len(reply):
        reply = longest + NL + NL + "(final message of the turn: " + reply + ")"
    return dict(reply=reply, result=res, session=session, inits=inits, calls=calls, results=results)


def skill_name(call):
    return str((call.get("input") or {}).get("skill", "")).split(":")[-1]


def first_sent(config):
    """The first user message the CLI recorded in the session transcript under the configuration folder, as the list
    of its text parts (one string where the content is a string); None when no transcript is found."""
    found = []
    for folder, _, names in os.walk(os.path.join(config, "projects")):
        found += [os.path.join(folder, n) for n in names if n.endswith(".jsonl")]
    for path in sorted(found, key=os.path.getmtime):
        with open(path, encoding="utf-8", errors="replace") as f:
            for e in events_of(f.read()):
                if e.get("isSidechain") or e.get("isMeta"):
                    continue
                if e.get("type") == "user" or (e.get("type") == "api-request-blob"
                                               and (e.get("message") or {}).get("role") == "user"):
                    content = (e.get("message") or {}).get("content")
                    if isinstance(content, str):
                        return [content]
                    parts = [b for b in content or [] if isinstance(b, dict)]
                    if any(b.get("type") == "tool_result" for b in parts):
                        continue
                    return [str(b.get("text", "")) for b in parts if b.get("type") == "text"]
    return None


# ------------------------------------------------------------------------------------------------ the void checks

def void_checks(turns, skill, version, expected_first, sent, no_skill=False, mark=None):
    """The checks a run must pass to count (docs/authoring/runs.md). `turns` is a list of (exit code, parsed turn,
    raw stream text). Returns [(check, passed, detail)]."""
    raw = "".join(t[2] for t in turns)
    inits = [i for t in turns for i in t[1]["inits"]]
    main_skills = [skill_name(c) for t in turns for c in t[1]["calls"] if c["main"] and c["name"] == "Skill"]
    out = []

    def check(what, ok, detail=""):
        out.append((what, bool(ok), detail))

    plugins = [["%s %s" % (p.get("name"), p.get("version", "")) for p in i.get("plugins") or []
                if isinstance(p, dict)] for i in inits]
    if no_skill:
        check("no plugin dia in any init", inits and not any(p.split()[0] == "dia" for ps in plugins for p in ps),
              str(plugins))
        check("no skill called", not main_skills, str(main_skills))
    else:
        check("skill %s loaded" % skill, skill in main_skills, str(main_skills))
        if mark:
            check("the skill's text is in the events", mark in raw or json.dumps(mark, ensure_ascii=False)[1:-1] in raw,
                  mark)
        others = [s for s in main_skills if s != skill and not (skill == "dia" and s.startswith("dia-"))]
        check("no other skill called", not others, str(others))
        check("plugin dia %s in every init" % version,
              inits and all(("dia %s" % version) in ps for ps in plugins), str(plugins))
    check("no @synced plugin", "@synced" not in raw)
    account = sorted({s if isinstance(s, str) else str((s or {}).get("name", "")) for i in inits
                      for s in i.get("skills") or []} - {""})
    account = [s for s in account if s.startswith("anthropic-skills:")]
    check("no anthropic-skills: skill in any init", not account, str(account[:3]))
    failed = [n + 1 for n, (code, p, _) in enumerate(turns)
              if code != 0 or not p["result"] or p["result"].get("is_error")]
    check("no failed turn", turns and not failed and "Failed to authenticate" not in raw, "turns %s" % failed)
    models = sorted({str(i.get("model")) for i in inits})
    check("every init names %s" % MODEL, models == [MODEL], str(models))
    check("the first message is the task's, byte for byte", sent is not None and expected_first in sent,
          "not found in the session transcript" if sent is None else "")
    return out
