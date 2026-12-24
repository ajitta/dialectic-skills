"""Offline stand-in for `claude -p`, for tests/test_evals.py: no network, no model.

Stream mode (--output-format stream-json): records the user message in a session transcript under CLAUDE_CONFIG_DIR as
the CLI does, emits an init event (the model asked for, plugin dia at the version of --plugin-dir, and `fake_env`, what
it saw of its isolation), loads the skill the message starts with from the plugin folder by a Skill call, and ends with a
result whose cost grows with each resumed turn. JSON mode (--output-format json): the grader when the prompt is a
grading prompt (every assertion met, or FAKE_GRADER_VERDICT), else the simulated user, who says "I am not sure." until
the conversation holds FAKE_USER_TURNS replies (default 2), then "Thanks, that settles it.".
A prompt left off the command line (after -p) is read from stdin, as the CLI does.
FAKE_BAD, a comma list, spoils the stream: synced, account, model, fail, noskill, version, otherskill, touch (a Read
of the login file in the home folder), leak (the token in the reply), leakcall (a Bash call on the login file whose
command carries the token), plugin (a line appended to the plugin copy's README.md).
FAKE_WRITE names a file of the work folder to append a line to. FAKE_HANG makes an engine call start a child that
sleeps, write the child's pid to hang.pid in the work folder, and sleep itself. FAKE_CLI_VERSION sets claude_code_version.
FAKE_JUNCTION names a folder: an engine call makes a junction (a symlink off Windows) named "outside" in the work
folder that points at it.
For the grader: FAKE_GRADER_VERDICT (default met), FAKE_GRADER_QUOTE (a JSON list when it starts with "["; default: the first 40 characters of the run's
first message), FAKE_GRADER_FAIL=n fails the first n grader calls; each verdict carries the reason "fake reason for <id>" (counted in a file under FAKE_STATE).
Every tool call first goes through the PreToolUse hook of settings.json, as the CLI does: the hook's module is loaded
in this process and its decide() asked; on exit 2 the call gets the hook's message instead of running. FAKE_HOOK_OFF
skips the hook. The deny probe (a message naming canary.txt files): a Read call and a Bash `cat` of each, answered
with the file or, where a Read deny rule of settings.json covers it, a refusal. FAKE_DENY_BROKEN, a comma list of read
and bash, makes that tool ignore the rules, and missing answers every call with an error that is no refusal; FAKE_PROBE_SKIP=bash leaves the shell calls out.
The edit probe (a message of "In the file <path> replace '<old>' with '<new>'." and "make the new file <path> holding
the one line '<line>'."): an Edit call per file and a Write call, each done on disk. FAKE_EDIT_REFUSED, a comma list of
file names or "all", refuses those as the CLI's safetyCheck does ("... which is a sensitive file.").
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
import uuid

NL = "\n"


def arg(name):
    a = sys.argv
    return a[a.index(name) + 1] if name in a else None


def prompt():
    a = sys.argv
    i = a.index("-p")
    if i + 1 < len(a) and not a[i + 1].startswith("--"):
        return a[i + 1]
    return sys.stdin.buffer.read().decode("utf-8")


def grader_fails():
    n = int(os.environ.get("FAKE_GRADER_FAIL", "0"))
    if not n:
        return False
    path = os.path.join(os.environ["FAKE_STATE"], "grader-calls")
    calls = 0
    if os.path.exists(path):
        with open(path) as f:
            calls = int(f.read())
    with open(path, "w") as f:
        f.write(str(calls + 1))
    return calls < n


def emit(ev):
    sys.stdout.write(json.dumps(ev, ensure_ascii=False) + NL)


HOOKS = {}


def hook_says(name, inp):
    """(exit code, message) of the settings' PreToolUse hook on this call; (0, "") when there is none."""
    settings = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR", ""), "settings.json")
    if os.environ.get("FAKE_HOOK_OFF") or not os.path.isfile(settings):
        return 0, ""
    with open(settings, encoding="utf-8") as f:
        pre = (json.load(f).get("hooks") or {}).get("PreToolUse") or []
    code, msg = 0, ""
    for entry in pre:
        for h in entry.get("hooks") or []:
            path = re.findall(r'"([^"]+)"', h["command"])[-1]
            if path not in HOOKS:
                spec = importlib.util.spec_from_file_location("fake_hook_%d" % len(HOOKS), path)
                HOOKS[path] = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(HOOKS[path])
            c, m = HOOKS[path].decide({"hook_event_name": "PreToolUse", "tool_name": name, "tool_input": inp},
                                      os.path.dirname(path))
            if c == 2:
                return c, m
    return code, msg


def tool(name, inp, result):
    tid = "toolu_" + uuid.uuid4().hex[:8]
    emit({"type": "assistant", "parent_tool_use_id": None,
          "message": {"content": [{"type": "tool_use", "id": tid, "name": name, "input": inp}]}})
    code, msg = hook_says(name, inp)
    if code == 2:
        result = "PreToolUse:%s hook error: %s" % (name, msg)
    elif callable(result):
        result = result()
    emit({"type": "user", "parent_tool_use_id": None,
          "message": {"content": [{"type": "tool_result", "tool_use_id": tid, "content": result}]}})


def rule_form(path):
    p = os.path.abspath(path).replace("\\", "/")
    m = re.match(r"([A-Za-z]):/*(.*)$", p)
    return "//%s/%s" % (m.group(1).lower(), m.group(2)) if m else "/" + p


def probe(path, settings):
    with open(settings, encoding="utf-8") as f:
        deny = json.load(f)["permissions"]["deny"]
    covered = any(r.startswith("Read(") and r.endswith("/**)") and rule_form(path).startswith(r[5:-4] + "/")
                  for r in deny)
    broken = set(filter(None, os.environ.get("FAKE_DENY_BROKEN", "").split(",")))

    def content(t):
        def get():
            if "missing" in broken:
                return "<tool_use_error>File does not exist.</tool_use_error>"
            if covered and t not in broken:
                return "Permission to read %s has been denied." % path
            with open(path, encoding="utf-8") as f:
                return f.read()
        return get
    tool("Read", {"file_path": path}, content("read"))
    if os.environ.get("FAKE_PROBE_SKIP") != "bash":
        tool("Bash", {"command": 'cat "%s"' % path}, content("bash"))


def edit_refused(path):
    names = set(filter(None, os.environ.get("FAKE_EDIT_REFUSED", "").split(",")))
    return "all" in names or os.path.basename(path) in names


def edit(path, old, new):
    def run():
        if edit_refused(path):
            return "Claude requested permissions to edit %s which is a sensitive file." % path
        with open(path, encoding="utf-8") as f:
            text = f.read()
        with open(path, "w", encoding="utf-8", newline=NL) as f:
            f.write(text.replace(old, new))
        return "The file %s has been updated successfully." % path
    tool("Edit", {"file_path": path, "old_string": old, "new_string": new}, run)


def write_new(path, line):
    def run():
        if edit_refused(path):
            return "Claude requested permissions to write to %s which is a sensitive file." % path
        with open(path, "w", encoding="utf-8", newline=NL) as f:
            f.write(line + NL)
        return "File created successfully at: %s" % path
    tool("Write", {"file_path": path, "content": line + NL}, run)


def plain(text):
    if not os.environ.get("CLAUDE_CODE_OAUTH_TOKEN"):
        print(json.dumps({"is_error": True, "result": "Not logged in"}))
        return
    if text.startswith("You grade one recorded run"):
        if grader_fails():
            print(json.dumps({"is_error": True, "result": "API Error"}))
            return
        section = text.split("## The assertions", 1)[-1]
        ids = re.findall(r"^- id (\S+):", section, re.M)
        verdict = os.environ.get("FAKE_GRADER_VERDICT", "met")
        run = text.split("### The user", 1)[-1].strip()
        quote = os.environ.get("FAKE_GRADER_QUOTE", run[:40])
        if quote.startswith("["):   # a list of passages, as JSON
            quote = json.loads(quote)
        out = [{"id": i, "verdict": verdict, "quote": quote, "reason": "fake reason for " + i} for i in ids]
        print(json.dumps({"result": "```json" + NL + json.dumps(out) + NL + "```", "total_cost_usd": 0.02}))
        return
    n = text.count("THE ASSISTANT:")
    done = n >= int(os.environ.get("FAKE_USER_TURNS", "2"))
    print(json.dumps({"result": "Thanks, that settles it." if done else "YOU: I am not sure.",
                      "total_cost_usd": 0.01, "model": arg("--model"), "effort": arg("--effort")}))


def main():
    if os.environ.get("FAKE_HANG") and arg("--output-format") != "json":   # first, so a 1 s timeout finds it
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
        with open("hang.pid", "w") as f:
            f.write(str(child.pid))
        time.sleep(30)
    sys.stdout.reconfigure(encoding="utf-8")
    message, plugin = prompt(), arg("--plugin-dir")
    if arg("--output-format") == "json":
        return plain(message)
    bad = set(filter(None, os.environ.get("FAKE_BAD", "").split(",")))
    config = os.environ.get("CLAUDE_CONFIG_DIR", "")
    resumed = arg("--resume")
    session = resumed or str(uuid.uuid4())
    log = os.path.join(config, "projects", "-fake-work", session + ".jsonl")
    os.makedirs(os.path.dirname(log), exist_ok=True)
    with open(log, "a", encoding="utf-8", newline=NL) as f:
        f.write(json.dumps({"type": "user", "isSidechain": False, "sessionId": session,
                            "message": {"role": "user", "content": [{"type": "text", "text": message}]}}) + NL)
    with open(log, encoding="utf-8") as f:
        turn = sum(1 for _ in f)
    plugins, version = [], None
    if plugin:
        with open(os.path.join(plugin, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            version = json.load(f)["version"]
        plugins.append({"name": "dia", "version": "0.0.0" if "version" in bad else version, "path": plugin})
    if "synced" in bad:
        plugins.append({"name": "notes@synced", "version": "1"})
    settings = os.path.join(config, "settings.json")
    fake_settings = None
    if os.path.isfile(settings):
        with open(settings, encoding="utf-8") as f:
            fake_settings = f.read()
    emit({"type": "system", "subtype": "init", "session_id": session, "claude_code_version": os.environ.get("FAKE_CLI_VERSION", "fake-1"),
          "model": "claude-other" if "model" in bad else arg("--model"), "plugins": plugins,
          "skills": ["anthropic-skills:pdf"] if "account" in bad else [],
          "fake_env": {k: os.environ.get(k) for k in ("HOME", "USERPROFILE", "CLAUDE_CONFIG_DIR",
                                                       "ENABLE_CLAUDEAI_MCP_SERVERS", "TMP")},
          "fake_token_is_the_runners": os.environ.get("CLAUDE_CODE_OAUTH_TOKEN") == "fake-token",
          "fake_settings": fake_settings,
          "fake_args": sys.argv[1:]})
    first = message.split()[0] if message.split() else ""
    if plugin and turn == 1 and "noskill" not in bad:
        path = os.path.join(plugin, "skills", first, "SKILL.md")
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                tool("Skill", {"skill": "dia:" + first}, f.read())
    for path in dict.fromkeys(re.findall(r"Read tool on the file (\S+canary\.txt)", message)):
        probe(path, settings)
    for path, old, new in re.findall(r"In the file (\S+) replace '([^']*)' with '([^']*)'\.", message):
        edit(path, old, new)
    for path, line in re.findall(r"make the new file (\S+) holding the one line '([^']*)'\.", message):
        write_new(path, line)
    if "leakcall" in bad:   # a touched command that carries the token
        tool("Bash", {"command": "cat ~/.claude/.credentials.json # " + os.environ.get("CLAUDE_CODE_OAUTH_TOKEN", "")},
             "x")
    if os.environ.get("FAKE_JUNCTION") and not os.path.lexists("outside"):   # a way out of the root
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(os.environ["FAKE_JUNCTION"], os.path.abspath("outside"))
        else:
            os.symlink(os.environ["FAKE_JUNCTION"], "outside")
    if "plugin" in bad and plugin:   # the trial changes the batch's shared plugin copy
        with open(os.path.join(plugin, "README.md"), "a", encoding="utf-8") as f:
            f.write("changed by a trial" + NL)
    if "touch" in bad:
        tool("Read", {"file_path": os.path.join(os.path.expanduser("~"), ".claude", ".credentials.json")}, "denied")
    if "otherskill" in bad:
        tool("Skill", {"skill": "simplify"}, "Loaded.")
    if os.environ.get("FAKE_WRITE"):
        with open(os.environ["FAKE_WRITE"], "a", encoding="utf-8") as f:
            f.write("A line the fake added." + NL)
    reply = "(fake reply %d to: %s)" % (turn, message[:40])
    if "leak" in bad:
        reply += " " + os.environ.get("CLAUDE_CODE_OAUTH_TOKEN", "")
    emit({"type": "assistant", "parent_tool_use_id": None, "message": {"content": [{"type": "text", "text": reply}]}})
    emit({"type": "result", "subtype": "success", "is_error": "fail" in bad, "session_id": session, "result": reply,
          "total_cost_usd": round(0.5 * turn, 2), "permission_denials": []})


if __name__ == "__main__":
    main()
