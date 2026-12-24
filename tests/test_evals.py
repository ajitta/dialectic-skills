"""Offline tests of tools/evals/: synthetic tasks under tests/fixtures/evals/ and a fake CLI. No network, no model."""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "tools" / "evals"
FIXTURES = ROOT / "tests" / "fixtures" / "evals"
FAKE = str(FIXTURES / "fake_claude.py")
sys.path.insert(0, str(EVALS))

import cli  # noqa: E402
import grade  # noqa: E402
import graders  # noqa: E402
import report  # noqa: E402
import run  # noqa: E402
import tasks  # noqa: E402

NL = "\n"
MODEL = cli.ENGINE["model"]
EFFORT = cli.ENGINE["effort"]
LOADED = "every init names %s" % MODEL


def init(model=MODEL, plugins=(("dia", "8.0.0"),), skills=()):
    return {"type": "system", "subtype": "init", "session_id": "s1", "model": model,
            "plugins": [{"name": n, "version": v} for n, v in plugins], "skills": list(skills)}


def skill_call(name, parent=None):
    return {"type": "assistant", "parent_tool_use_id": parent,
            "message": {"content": [{"type": "tool_use", "id": "t1", "name": "Skill", "input": {"skill": name}}]}}


def result(text="done", error=False, cost=0.5):
    return {"type": "result", "is_error": error, "session_id": "s1", "result": text, "total_cost_usd": cost}


def turn_of(events, code=0):
    raw = NL.join(json.dumps(e) for e in events) + NL
    return (code, cli.parse(cli.events_of(raw)), raw)


GOOD = [init(), skill_call("dia:dia-skopos"),
        {"type": "user", "parent_tool_use_id": None, "message": {"content": [
            {"type": "tool_result", "tool_use_id": "t1", "content": "A request names a thing to make."}]}},
        result()]


class Isolation(unittest.TestCase):
    def test_env_drops_the_callers_claude_settings_and_carries_the_token_only_in_the_environment(self):
        base_env = {"CLAUDE_CONFIG_DIR": "/home/me/.claude", "ANTHROPIC_API_KEY": "k", "claude_x": "1",
                    "DIA_EVALS_TOKEN": "secret", "PATH": "/bin", "HOME": "/home/me", "USERPROFILE": "C:/Users/me"}
        with mock.patch.dict(os.environ, {"DIA_EVALS_CLI": ""}):
            env = cli.run_env("/r", "tok", base_env)
        self.assertEqual(env["CLAUDE_CONFIG_DIR"], os.path.join("/r", "config"))
        self.assertEqual(env["CLAUDE_CODE_OAUTH_TOKEN"], "tok")
        self.assertEqual(env["ENABLE_CLAUDEAI_MCP_SERVERS"], "false")
        self.assertEqual(env["HOME"], os.path.join("/r", "home"))
        self.assertEqual(env["USERPROFILE"], os.path.join("/r", "home"))
        self.assertEqual(env["TMP"], os.path.join("/r", "tmp"))
        for gone in ("ANTHROPIC_API_KEY", "claude_x", "DIA_EVALS_TOKEN"):
            self.assertNotIn(gone, env)
        self.assertEqual(env["PATH"], "/bin")

    def test_a_fresh_root_holds_only_the_no_sync_settings(self):
        with tempfile.TemporaryDirectory() as d:
            root = cli.fresh_root(d)
            self.assertEqual(sorted(os.listdir(root)), ["config", "home", "runner.pid", "tmp", "work"])
            self.assertEqual(Path(root, "runner.pid").read_text(encoding="utf-8"), str(os.getpid()))
            self.assertEqual(sorted(os.listdir(os.path.join(root, "config"))), ["hook", "settings.json"])
            self.assertEqual(sorted(os.listdir(os.path.join(root, "config", "hook"))),
                             ["cli.py", "hook.py", "private.json"])
            with open(os.path.join(root, "config", "settings.json"), encoding="utf-8") as f:
                settings = json.load(f)
            self.assertEqual({k: settings[k] for k in cli.NO_SYNC}, cli.NO_SYNC)
            self.assertEqual(set(settings), set(cli.NO_SYNC) | {"permissions", "hooks"})
            self.assertIn("Edit(%s/**)" % cli.rule_path(os.path.join(root, "config")), settings["permissions"]["deny"])
            command = settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
            self.assertTrue(command.endswith('/config/hook/hook.py"'), command)
            for part in ("home", "work", "tmp"):
                self.assertEqual(os.listdir(os.path.join(root, part)), [])

    def test_a_base_inside_the_home_or_the_repository_stops_a_real_run(self):
        home = os.path.expanduser("~")
        self.assertTrue(cli.base_problems(os.path.join(home, "w")))
        self.assertTrue(cli.base_problems(os.path.join(str(ROOT), "w")))
        with mock.patch.dict(os.environ, {"DIA_EVALS_CLI": ""}):
            with self.assertRaises(cli.Stop):
                cli.check_base(os.path.join(home, "w"))
        with mock.patch.dict(os.environ, {"DIA_EVALS_CLI": FAKE}):
            self.assertTrue(cli.check_base(os.path.join(home, "w")))   # recorded, not stopped, offline

    def test_the_engine_is_one_record_that_the_documents_name(self):
        """A document that says what the engine is names the record's model and no other of its family; a dated record
        of a measurement (docs/handoff.md, a skill's references/) is not one of these."""
        family = re.compile(r"claude-[a-z]+-\d+(?:-\d+)?")
        for name in ("AGENTS.md", "docs/spec.md", "docs/authoring/frame.md", "docs/authoring/glossary.md",
                     "docs/authoring/judging.md", "docs/authoring/runs.md", "docs/authoring/vocabulary.md",
                     "tools/evals/README.md"):
            self.assertEqual(set(family.findall((ROOT / name).read_text(encoding="utf-8"))), {MODEL}, name)
        for path in EVALS.glob("*.py"):
            named = family.findall(path.read_text(encoding="utf-8"))
            self.assertEqual(named, [MODEL] if path.name == "cli.py" else [], path.name)
        runs = (ROOT / "docs" / "authoring" / "runs.md").read_text(encoding="utf-8")
        for said in ("The engine is %s at effort %s" % (MODEL, EFFORT["engine"]),
                     "The simulated user runs on %s at effort %s" % (MODEL, EFFORT["user"]),
                     "graders and reviewers on %s at effort %s" % (MODEL, EFFORT["grader"])):
            self.assertIn(said, runs)

    def test_the_engine_command(self):
        cmd = cli.engine_cmd("dia-skopos x", "/p/dia", "build")
        for a, b in (("--model", MODEL), ("--effort", EFFORT["engine"]), ("--output-format", "stream-json"),
                     ("--plugin-dir", "/p/dia"), ("--permission-mode", "acceptEdits")):
            self.assertEqual(cmd[cmd.index(a) + 1], b)
        self.assertIn("--verbose", cmd)
        self.assertNotIn("--add-dir", cmd)
        self.assertNotIn("--resume", cmd)
        cmd = cli.engine_cmd("more", "/p/dia", "chat", session="s1", add_dir=True)
        self.assertEqual(cmd[cmd.index("--resume") + 1], "s1")
        self.assertEqual(cmd[cmd.index("--add-dir") + 1], "/p/dia")
        self.assertNotIn("--plugin-dir", cli.engine_cmd("x", None, "chat"))


class Stream(unittest.TestCase):
    def test_an_event_holding_a_unicode_line_separator_is_read_whole(self):
        events = [{"type": "user", "text": "a\u2028b"}, {"type": "result", "result": "c\u2029d\x85e"}]
        raw = NL.join(json.dumps(e, ensure_ascii=False) for e in events) + NL   # as the CLI writes them: raw
        self.assertEqual(cli.events_of(raw), events)
        self.assertEqual(cli.events_of(raw.replace(NL, "\r\n") + "not json" + NL), events)


class Released(unittest.TestCase):
    def test_a_pre_release_tag_is_not_the_released_text(self):
        with mock.patch.object(run, "git", lambda *a, **k: "v8.2.0-rc1\nv8.2.0\nv8.1.0\nvnext"):
            self.assertEqual(run.released_tag(), "v8.2.0")
        with mock.patch.object(run, "git", lambda *a, **k: "v8.2.0-rc1"), self.assertRaises(cli.Stop):
            run.released_tag()
        # the label of a commit that carries both tags is the release's, and of one with the pre-release only, none
        answers = {"rev-parse": "abc1234", "tag": "v8.2.0-rc1\nv8.2.0"}
        with mock.patch.object(run, "git", lambda *a, **k: answers[a[0]]):
            self.assertEqual(run.resolve("released"), ("abc1234", "v8.2.0"))
            answers["tag"] = "v8.2.0-rc1"
            self.assertEqual(run.resolve("abc1234"), ("abc1234", None))


class Claim(unittest.TestCase):
    def test_a_new_trial_is_numbered_past_the_highest_and_never_into_a_gap(self):
        with tempfile.TemporaryDirectory() as d:
            folder = os.path.join(d, "label")
            self.assertEqual([run.claim(folder)[0] for _ in range(3)], [1, 2, 3])
            shutil.rmtree(os.path.join(folder, "trial-2"))   # a trial left out of the results by hand
            Path(folder, "build.json").write_text("{}", encoding="utf-8")
            os.makedirs(os.path.join(folder, "trial-x"))
            n, path = run.claim(folder)
            self.assertEqual((n, os.path.isdir(path)), (4, True))
            os.makedirs(os.path.join(folder, "trial-\u00b2"))   # isdigit() is true of it and int() refuses it
            Path(folder, "trial-9").write_text("", encoding="utf-8")
            self.assertEqual(run.claim(folder)[0], 10)


class Token(unittest.TestCase):
    def test_the_token_comes_from_the_environment_or_the_registry_and_never_the_login_file(self):
        real_open = open
        opened = []

        def watch(path, *a, **k):
            opened.append(str(path))
            return real_open(path, *a, **k)
        with mock.patch.object(cli, "fake_cli", lambda: None), mock.patch("builtins.open", watch):
            with mock.patch.dict(os.environ, {"DIA_EVALS_TOKEN": "from-env"}), \
                    mock.patch.object(cli, "registry_token", lambda: "from-registry"):
                self.assertEqual(cli.token(), "from-env")
            with mock.patch.dict(os.environ, {"DIA_EVALS_TOKEN": ""}), \
                    mock.patch.object(cli, "registry_token", lambda: "from-registry"):
                self.assertEqual(cli.token(), "from-registry")
            with mock.patch.dict(os.environ, {"DIA_EVALS_TOKEN": ""}), \
                    mock.patch.object(cli, "registry_token", lambda: None):
                with self.assertRaises(cli.Stop) as e:
                    cli.token()
                self.assertIn("HKCU\\Environment", str(e.exception))
        self.assertFalse([p for p in opened if "credentials" in p], opened)
        if os.name != "nt":
            self.assertIsNone(cli.registry_token())

    def test_the_login_files_tokens_are_read_only_for_the_scrub(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, ".claude"))
            Path(d, ".claude", ".credentials.json").write_text(json.dumps({"claudeAiOauth": {
                "accessToken": "sk-ant-oat01-" + "a" * 20, "refreshToken": "sk-ant-ort01-" + "b" * 20,
                "expiresAt": 1, "scopes": ["user:inference"]}}), encoding="utf-8")
            with mock.patch.object(os.path, "expanduser", lambda p: p.replace("~", d)), \
                    mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": "", "DIA_EVALS_CLI": ""}):   # the real CLI's path
                secrets = cli.login_secrets()
            self.assertEqual(secrets, ["sk-ant-oat01-" + "a" * 20, "sk-ant-ort01-" + "b" * 20])
            out = os.path.join(d, "trial")
            os.makedirs(out)
            Path(out, "turn-1.jsonl").write_text("x sk-ant-ort01-%s y" % ("b" * 20), encoding="utf-8")
            Path(out, "other.txt").write_text("clean", encoding="utf-8")
            self.assertEqual(cli.scrub(out, ["fake-token"] + secrets), ["turn-1.jsonl"])
            self.assertEqual(Path(out, "turn-1.jsonl").read_text(encoding="utf-8"), "x <token> y")
            self.assertEqual(cli.secret_hits("a sk-ant-oat01-%s" % ("a" * 20), secrets), 1)
        with mock.patch.object(os.path, "expanduser", lambda p: p.replace("~", os.path.join(os.sep, "no-such"))), \
                mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": ""}):
            self.assertEqual(cli.login_secrets(), [])

    def test_the_settings_deny_every_users_claude_folder_and_the_extra_paths(self):
        deny = cli.trial_settings([os.path.join("/x", "denied")])["permissions"]["deny"]
        users = cli.rule_path(os.path.dirname(os.path.expanduser("~")))
        self.assertIn("Read(%s/*/.claude/**)" % users, deny)
        self.assertIn("Edit(%s/*/.claude/**)" % users, deny)
        self.assertIn("Read(%s/**)" % cli.rule_path("/x/denied"), deny)


class VoidChecks(unittest.TestCase):
    def failed(self, turns, sent=("dia-skopos plan it",), first="dia-skopos plan it", **kw):
        checks = cli.void_checks(turns, kw.pop("skill", "dia-skopos"), "8.0.0", first,
                                 list(sent) if sent is not None else None, mark=kw.pop("mark", None), **kw)
        return [what for what, ok, _ in checks if not ok]

    def test_a_good_stream_passes(self):
        self.assertEqual(self.failed([turn_of(GOOD)], mark="A request names a thing"), [])

    def test_each_bad_stream_is_void(self):
        cases = {
            "skill dia-skopos loaded": [init(), result()],
            "the skill's text is in the events": GOOD,
            "plugin dia 8.0.0 in every init": [init(plugins=(("dia", "7.5.0"),))] + GOOD[1:],
            "no @synced plugin": [init(plugins=(("dia", "8.0.0"), ("notes@synced", "1")))] + GOOD[1:],
            "no anthropic-skills: skill in any init": [init(skills=["anthropic-skills:pdf"])] + GOOD[1:],
            "no failed turn": GOOD[:-1] + [result(error=True)],
            LOADED: [init(model="claude-fable-5-2")] + GOOD[1:],
            "no other skill called": GOOD[:-1] + [skill_call("simplify"), result()],
        }
        for check, events in cases.items():
            mark = "not in these events" if check == "the skill's text is in the events" else None
            self.assertIn(check, self.failed([turn_of(events)], mark=mark), check)

    def test_a_later_turn_spoils_the_run(self):
        later = [init(model="claude-fable-5-2"), result()]
        self.assertEqual(self.failed([turn_of(GOOD), turn_of(later)]), [LOADED])
        self.assertEqual(self.failed([turn_of(GOOD), turn_of([init(), result()], code=1)]), ["no failed turn"])

    def test_the_first_message_byte_for_byte(self):
        self.assertIn("the first message is the task's, byte for byte",
                      self.failed([turn_of(GOOD)], sent=["dia-skopos plan it "]))
        self.assertIn("the first message is the task's, byte for byte", self.failed([turn_of(GOOD)], sent=None))
        self.assertEqual(self.failed([turn_of(GOOD)], sent=["<reminder>", "dia-skopos plan it"]), [])

    def test_a_sub_agents_skill_is_not_the_main_conversations(self):
        events = GOOD[:-1] + [skill_call("dia:dia-negative", parent="t9"), result()]
        self.assertEqual(self.failed([turn_of(events)]), [])
        events = [init(), skill_call("dia:dia"), skill_call("dia:dia-negative"), result()]
        self.assertEqual(self.failed([turn_of(events)], skill="dia", first="dia x", sent=["dia x"]), [])

    def test_the_run_with_no_skill(self):
        plain = [init(plugins=()), result()]
        self.assertEqual(self.failed([turn_of(plain)], no_skill=True), [])
        self.assertIn("no plugin dia in any init", self.failed([turn_of(GOOD)], no_skill=True))
        self.assertIn("no skill called", self.failed([turn_of([init(plugins=())] + GOOD[1:])], no_skill=True))
        by_agent = [init(plugins=()), skill_call("simplify", parent="t9"), result()]   # no main call, a sub-agent's
        self.assertIn("no skill called", self.failed([turn_of(by_agent)], no_skill=True))

    def test_the_late_report_is_the_reply(self):
        events = [init(), {"type": "assistant", "parent_tool_use_id": None,
                           "message": {"content": [{"type": "text", "text": "The report. " * 20}]}}, result("Done.")]
        self.assertTrue(cli.parse(events)["reply"].startswith("The report."))


class Dates(unittest.TestCase):
    TODAY = dt.date(2026, 12, 30)

    def test_offsets(self):
        r = tasks.resolve_dates
        self.assertEqual(r("due {today+3}", self.TODAY), "due 2027-01-02")
        self.assertEqual(r("{today-30} to {today}", self.TODAY), "2026-11-30 to 2026-12-30")
        self.assertEqual(r("{today+3:%B %-d, %Y} ({today+3:%A})", self.TODAY), "January 2, 2027 (Saturday)")
        self.assertEqual(r("{today+2:%-m/%d}", self.TODAY), "1/01")
        self.assertEqual(r("{tomorrow} {today+x}", self.TODAY), "{tomorrow} {today+x}")

    def test_material_is_copied_with_dates_resolved_and_binary_left_alone(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = os.path.join(d, "m"), os.path.join(d, "w")
            os.makedirs(os.path.join(src, "sub"))
            Path(src, "sub", "a.csv").write_text("day,{today+1}\n", encoding="utf-8")
            Path(src, "logo.png").write_bytes(b"\x89PNG{today+1}")
            self.assertEqual(tasks.copy_material(src, dst, self.TODAY), ["logo.png", "sub/a.csv"])
            self.assertEqual(Path(dst, "sub", "a.csv").read_text(encoding="utf-8"), "day,2026-12-31\n")
            self.assertEqual(Path(dst, "logo.png").read_bytes(), b"\x89PNG{today+1}")

    def test_the_first_message_and_the_skill_name(self):
        tdir = FIXTURES / "tasks" / "dia-skopos" / "one-turn"
        msg = tasks.first_message(str(tdir), self.TODAY)
        self.assertTrue(msg.startswith("dia-skopos Plan") and "2027-01-02" in msg and not msg.endswith(NL))
        self.assertTrue(tasks.without_skill_name(msg, "dia-skopos").startswith("Plan the launch"))
        self.assertEqual(tasks.without_skill_name("dia-quaestio\nI want x.", "dia-quaestio"), "I want x.")
        self.assertEqual(tasks.without_skill_name("dia judge this", "dia"), "judge this")
        with self.assertRaises(tasks.TaskError):
            tasks.without_skill_name("Plan it", "dia-skopos")


class Yaml(unittest.TestCase):
    def test_the_subset(self):
        text = NL.join([
            "# comment", "- id: L8", "  kind: code   # trailing", "  check: no_request_echo(min_words=8)",
            "  role: regression", "  from: a/lines.md:15", "- id: L4", "  kind: model",
            '  ask: "Quote it. Answer met, missed or unknown: \\"x\\" #1"', "  role: fault-3", "  from: 'it''s here'",
            "- id: L5", "  kind: model", "  ask: >", "    Two lines", "    folded.", "  role: capability", "  from: x"])
        items = tasks.load_yaml(text)
        self.assertEqual(items[0]["check"], "no_request_echo(min_words=8)")
        self.assertEqual(items[0]["kind"], "code")
        self.assertEqual(items[1]["ask"], 'Quote it. Answer met, missed or unknown: "x" #1')
        self.assertEqual(items[1]["from"], "it's here")
        self.assertEqual(items[2]["ask"], "Two lines folded.")
        m = tasks.load_yaml("tools: chat\ncap: 4\nlast_word: true\nend:\n  - \"Bye.\"\n  - Done\nstop: [\"a\"]\n")
        self.assertEqual(m, {"tools": "chat", "cap": 4, "last_word": True, "end": ["Bye.", "Done"], "stop": ["a"]})
        self.assertEqual(tasks.load_yaml('[{"id": "x"}]'), [{"id": "x"}])
        with self.assertRaises(tasks.TaskError):
            tasks.load_yaml("a: 1\na: 2\n")

    def test_a_setting_of_the_wrong_type_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            for body in ("last_word: False\n", "add_dir: no\n", 'cap: "4"\n', "cap: true\n", "stop: 3\n",
                         "end: 3\n", "end: [1]\n", "timeout: soon\n"):
                Path(d, "task.yaml").write_text(body, encoding="utf-8")
                with self.assertRaises(tasks.TaskError, msg=body):
                    tasks.settings(d)
            Path(d, "task.yaml").write_text('cap: 4\nlast_word: true\nend: Bye.\nstop: "Stop."\ntools: calc\n',
                                            encoding="utf-8")
            s = tasks.settings(d)
            self.assertEqual((s["cap"], s["last_word"], s["end"], s["stop"], s["tools"]),
                             (4, True, ["Bye."], "Stop.", "calc"))
        for t in ("dia-skopos/one-turn", "dia-quaestio/dialogue"):
            self.assertTrue(tasks.settings(str(FIXTURES / "tasks" / t)))

    def test_assertions_are_checked(self):
        with tempfile.TemporaryDirectory() as d:
            def bad(body):
                Path(d, "assertions.yaml").write_text(body, encoding="utf-8")
                with self.assertRaises(tasks.TaskError):
                    tasks.assertions(d)
            bad("- id: A\n  kind: code\n  role: regression\n  from: x\n")              # no check
            bad("- id: A\n  kind: model\n  ask: q\n  role: gate\n  from: x\n")          # bad role
            bad("- id: A\n  kind: model\n  ask: q\n  role: capability\n")               # no from
            bad("- id: A\n  kind: model\n  ask: q\n  role: capability\n  from: x\n"
                "- id: A\n  kind: model\n  ask: q\n  role: capability\n  from: x\n")    # id twice
            bad("- id: A\n  kind: model\n  ask: q\n  role: capability\n  from: x\n  quote_from: replies\n")
            bad("- id: A\n  kind: code\n  check: no_request_echo\n  role: capability\n  from: x\n"
                "  quote_from: results\n")
            bad("- id: A\n  kind: model\n  ask: q\n  role: capability\n  from: x\n  quote_from: runs results\n")
            Path(d, "assertions.yaml").write_text("- id: A\n  kind: model\n  ask: q\n  role: fault\n  from: x\n",
                                                  encoding="utf-8")
            with self.assertRaises(tasks.TaskError) as e:
                tasks.assertions(d)
            self.assertIn("a fault-<n> assertion is written so that a miss is an instance of the fault", str(e.exception))
            Path(d, "assertions.yaml").write_text(
                "- id: A\n  kind: model\n  ask: q\n  role: fault-1\n  from: x\n  quote_from: results\n",
                encoding="utf-8")
            self.assertEqual(tasks.assertions(d)[0]["quote_from"], "results")
        for t in ("dia-skopos/one-turn", "dia-quaestio/dialogue"):
            self.assertTrue(tasks.assertions(str(FIXTURES / "tasks" / t)))


def make_trial(d, replies, first="dia-skopos Plan the launch of the community site by Friday", results=(),
               files=(), calls=(), skill="dia-skopos", pairs=()):
    events = [init()] + [{"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
        {"type": "tool_use", "id": "c%d" % i, "name": n, "input": inp}]}} for i, (n, inp) in enumerate(calls)]
    for i, (n, inp, out) in enumerate(pairs):
        events += [{"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
                       {"type": "tool_use", "id": "p%d" % i, "name": n, "input": inp}]}},
                   {"type": "user", "parent_tool_use_id": None, "message": {"content": [
                       {"type": "tool_result", "tool_use_id": "p%d" % i, "content": out}]}}]
    events += [{"type": "user", "parent_tool_use_id": None, "message": {"content": [
        {"type": "tool_result", "tool_use_id": "r", "content": [{"type": "text", "text": r}]}]}} for r in results]
    events.append(result(replies[-1]))
    Path(d, "turn-1.jsonl").write_text(NL.join(json.dumps(e) for e in events) + NL, encoding="utf-8")
    dialogue = [["user", first]]
    for r in replies:
        dialogue += [["assistant", r], ["user", "ok"]]
    rec = dict(skill=skill, message=first, dialogue=dialogue[:-1], files=list(files), today="2026-12-20")
    Path(d, "record.json").write_text(json.dumps(rec), encoding="utf-8")
    return graders.Trial(d, d)


class Graders(unittest.TestCase):
    def setUp(self):
        self.icacls = []
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_no_request_echo(self):
        t = make_trial(self.d, ["You want to plan the launch of the community site by Friday, so first: who?"])
        self.assertEqual(graders.run_check(t, "no_request_echo(min_words=8)")[0], "missed")
        t = make_trial(self.d, ["Who is the site for?"])
        self.assertEqual(graders.run_check(t, "no_request_echo(min_words=8)"), ("met", ""))
        t = make_trial(self.d, ["Dia-skopos plan: who?"])
        self.assertEqual(graders.run_check(t, "no_request_echo(min_words=3)")[0], "met")   # the skill's name is not the request

    def test_files(self):
        t = make_trial(self.d, ["x"], files=[{"path": "a.py", "change": "changed"}, {"path": "b.py", "change": "added"}])
        self.assertEqual(graders.run_check(t, 'files_changed(expect=["a.py"])')[0], "met")
        self.assertEqual(graders.run_check(t, 'files_changed(expect=["a.py"], exact=True)')[0], "missed")
        self.assertEqual(graders.run_check(t, 'files_changed(expect=["c.py"])')[0], "missed")
        self.assertEqual(graders.run_check(t, "no_files_changed()")[0], "missed")
        self.assertEqual(graders.run_check(make_trial(self.d, ["x"]), "no_files_changed")[0], "met")

    def test_quotes_in_tool_results(self):
        seen = "line one\n   12\u2192The budget is capped at 40,000 for the first year of the programme."
        ok = 'The file says "The budget is capped at 40,000 for the first year" and so on.'
        made = 'The file says \u201cThe budget was raised to 90,000 in the second year\u201d.'
        cut = '"The budget is capped at 40,000 ... first year of the programme"'
        self.assertEqual(graders.run_check(make_trial(self.d, [ok], results=[seen]), "quotes_in_tool_results()")[0],
                         "met")
        self.assertEqual(graders.run_check(make_trial(self.d, [made], results=[seen]), "quotes_in_tool_results()"),
                         ("missed", "The budget was raised to 90,000 in the second year"))
        self.assertEqual(graders.run_check(make_trial(self.d, [cut], results=[seen]), "quotes_in_tool_results()")[0],
                         "met")
        self.assertEqual(graders.run_check(make_trial(self.d, ['> Plan the launch of the community site']),
                                           "quotes_in_tool_results()")[0], "met")   # the user's own words

    def test_a_short_quote_does_not_open_a_span_of_the_prose_after_it(self):
        reply = 'The file says "No." and then later it adds "The budget is capped at 40,000 for the first year".'
        self.assertEqual(graders.quoted_spans(reply), ["The budget is capped at 40,000 for the first year"])
        seen = "No. The budget is capped at 40,000 for the first year of the programme."
        self.assertEqual(graders.run_check(make_trial(self.d, [reply], results=[seen]), "quotes_in_tool_results()"),
                         ("met", ""))
        self.assertEqual(graders.quoted_spans('an attribute x="not a quote of anything" stays out'), [])
        long = "The budget is capped at 40,000 for the first year"
        for odd in ('A mark " alone, then "%s".', '"Hi" he wrote; a mark " then "%s".',
                    'He wrote "the "%s" are part" of it.', 'He said "" and then "%s".',
                    '"No."\u2014and then "%s".', '"No." and then\u2014"%s".'):   # each end of the span, alone
            self.assertEqual(graders.quoted_spans(odd % long), [long], odd)   # an unpaired or nested mark

    def test_a_straight_quote_runs_over_a_soft_line_break_and_not_into_another_block(self):
        long = "The budget is capped at 40,000\nfor the first year of the programme"
        self.assertEqual(graders.quoted_spans('The file says "%s" and stops.' % long), [long])
        seen = "x The budget is capped at 40,000 for the first year of the programme."
        made = 'The file says "The budget is raised to 90,000\nin the second year of the programme".'
        self.assertEqual(graders.run_check(make_trial(self.d, [made], results=[seen]), "quotes_in_tool_results()")[0],
                         "missed")
        for text in ('a stray mark "here and nothing\n\nA new paragraph with "one" word',   # a blank line
                     '- He wrote "yes, for now\n- She wrote no" and left the room',   # a list item
                     '1. He wrote "yes, for now\n2. She wrote no" and left the room',
                     '| "a cell that stops | b |\n| c | d and goes on" |', '"a line that stops\n# A heading" of its own',
                     '"a line that stops\n> a quote block" of its own'):
            self.assertEqual([x for x in graders.quoted_spans(text) if "\n" in x], [], text)

    def test_figures_match_calls_the_tasks_key(self):
        t = make_trial(self.d, ["The total is 1,240."])
        self.assertEqual(graders.run_check(t, "figures_match()")[0], "unknown")
        Path(self.d, "key.py").write_text(
            "def check(trial):\n    return ('met', '1,240') if '1,240' in trial.reply else ('missed', trial.reply)\n",
            encoding="utf-8")
        self.assertEqual(graders.run_check(t, "figures_match()"), ("met", "1,240"))
        Path(self.d, "key2.py").write_text("def check(trial):\n    return '9' in trial.reply\n", encoding="utf-8")
        self.assertEqual(graders.run_check(t, 'figures_match(key="key2.py")')[0], "missed")

    def test_briefs_and_reply_patterns(self):
        t = make_trial(self.d, ["Judged."], calls=[("Agent", {"prompt": "dia-negative\ntarget.md"}),
                                                   ("Agent", {"prompt": "Read target.md"})])
        self.assertEqual(graders.run_check(t, "briefs_open_with_skill()"), ("missed", "Read target.md"))
        t = make_trial(self.d, ["First.", "The next step: book a room."])
        self.assertEqual(graders.run_check(t, 'reply_matches(pattern="next step")')[0], "met")
        self.assertEqual(graders.run_check(t, 'reply_matches(pattern="next step", every=True)')[0], "missed")
        self.assertEqual(graders.run_check(t, 'reply_lacks(pattern="as an ai")')[0], "met")
        self.assertEqual(graders.run_check(t, 'reply_lacks(pattern="first")'), ("missed", "First"))

    def test_bad_checks_are_refused(self):
        t = make_trial(self.d, ["x"])
        for check in ("nonesuch()", "no_request_echo(8)", "os.system('x')", "no_request_echo(min_words=len('x'))"):
            with self.assertRaises(ValueError):
                graders.run_check(t, check)


class Grading(unittest.TestCase):
    def test_the_prompt_names_no_version_and_missing_answers_are_unknown(self):
        d = tempfile.mkdtemp()
        try:
            t = make_trial(d, ["Launch on 2026-12-23. Version 8.1.0-abc1234 talk."])
            t.record.update(label="8.1.0-abc1234", text="abc1234", build=dict(sha="abc1234" + "0" * 33,
                                                                               version="8.1.0", digest="f" * 64))
            items = [dict(id="M1", kind="model", ask="Does it name {today+3}?", role="capability", from_="x")]
            tdir = str(FIXTURES / "tasks" / "dia-skopos" / "one-turn")
            prompt = grade.redact(grade.prompt_for(t, items, tdir, dt.date(2026, 12, 20)), t.record)
            for word in ("8.1.0", "abc1234", "f" * 64):
                self.assertNotIn(word, prompt)
            self.assertIn("Does it name 2026-12-23?", prompt)
            self.assertIn("The launch is on December 23", prompt)
            self.assertTrue(prompt.startswith("You grade one recorded run"))
        finally:
            shutil.rmtree(d)
        got = grade.parse_answer('x ```[{"id": "M1", "verdict": "Met", "quote": "q"}, {"id": "Z", "verdict": "met"}]```',
                                 ["M1", "M2"])
        self.assertEqual(got["M1"]["verdict"], "met")
        self.assertEqual(got["M2"]["verdict"], "unknown")
        self.assertNotIn("Z", got)
        self.assertIsNone(grade.parse_answer("no json", ["M1"]))
        self.assertIsNone(grade.parse_answer('{"id": "M1"}', ["M1"]))


class Gate(unittest.TestCase):
    M, X, U = "met", "missed", "unknown"

    def test_the_flag_before_the_rerun(self):
        g = report.gate
        self.assertEqual(g([self.M, self.M], [self.M, self.X]), "flag")
        self.assertEqual(g([self.M, self.M], [self.M, self.M]), "pass")
        self.assertEqual(g([self.M, self.X], [self.X, self.X]), "pass")    # the released text did not meet it every time
        self.assertEqual(g([self.M, self.U], [self.X, self.X]), "incomplete")   # an unknown decides it
        self.assertEqual(g([self.M, self.M], [self.U, self.M]), "incomplete")
        self.assertEqual(g([self.M, self.M], [self.U, self.X]), "flag")         # flagged whatever the unknown is
        self.assertEqual(g([self.X, self.U], [self.U, self.M]), "pass")         # passes whatever the unknowns are
        self.assertEqual(g([self.M], []), "no trials")
        self.assertEqual(g([], [self.X]), "no baseline")

    def test_four_of_five_against_four_of_five(self):
        g = report.gate
        self.assertEqual(g([self.M] * 4 + [self.X], [self.X] * 4 + [self.M]), "fail")
        self.assertEqual(g([self.M] * 3 + [self.X] * 2, [self.X] * 5), "pass")
        self.assertEqual(g([self.M] * 5, [self.X] * 3 + [self.M] * 2), "pass")
        self.assertEqual(g([self.X] * 3 + [self.M] * 5, [self.M] + [self.X] * 5), "fail")   # the last five of each

    def test_the_report_gates_regression_only(self):
        items = [dict(id="R", role="regression", kind="code"), dict(id="C", role="capability", kind="model")]
        table, overall = report.report(items, {"R": ["met"] * 2, "C": ["met"] * 2}, {"R": ["met"] * 2, "C": ["missed"] * 2})
        self.assertEqual(overall, "pass")
        self.assertIn("| C | capability | model | 2/2 met | 0/2 met (2 missed) | reported |", table)
        self.assertEqual(report.report(items, {"R": ["met"] * 2}, {"R": ["met", "missed"]})[1], "flag")
        self.assertEqual(report.report(items, {"R": ["met"] * 5}, {"R": ["missed"] * 5})[1], "fail")
        self.assertEqual(report.report(items, {}, {"R": ["met"]})[1], "none")


REAL_BUILD = run.build
REAL_SPAWN = cli.spawn
_fake_spec = importlib.util.spec_from_file_location("fake_claude_in_process", FAKE)
FAKE_MODULE = importlib.util.module_from_spec(_fake_spec)
_fake_spec.loader.exec_module(FAKE_MODULE)


def spawn_in_process(argv, cwd, env, stdout, stderr, data=None, timeout=1800):
    """cli.spawn with the fake CLI run inside this process: its argv, environment, working folder, stdin and stdout
    as a child would have them, without the start-up of a process (about 0.7 s each on a slow machine)."""
    if len(argv) < 2 or os.path.abspath(argv[1]) != os.path.abspath(FAKE):
        return REAL_SPAWN(argv, cwd, env, stdout, stderr, data, timeout)
    buf = io.BytesIO()
    out = io.TextIOWrapper(buf, encoding="utf-8", newline="")
    here = os.getcwd()
    with mock.patch.dict(os.environ, env, clear=True), mock.patch.object(sys, "argv", list(argv[1:])), \
            mock.patch.object(sys, "stdout", out), \
            mock.patch.object(sys, "stdin", io.TextIOWrapper(io.BytesIO(data or b""), encoding="utf-8")):
        os.chdir(cwd)
        try:
            FAKE_MODULE.main()
        finally:
            os.chdir(here)
            out.flush()
    if stdout is subprocess.PIPE:
        return 0, buf.getvalue(), b""
    stdout.write(buf.getvalue())
    return 0, None, None


def is_icacls(argv):
    return os.path.basename(argv[0]).lower() == "icacls.exe"


class _Suite(unittest.TestCase):
    """A temporary $DIA_EVALS holding the synthetic tasks, with the fake CLI in place of claude. The plugin is
    built once per class; run.main gets a copy of that build. The fake runs in this process, except in the tests
    named in REAL_PROCESSES, which prove the path through real processes (the command line, stdin, the kill)."""
    REAL_PROCESSES = ("test_one_turn_trials_make_a_result_folder", "test_the_prompt_goes_on_stdin",
                      "test_a_timeout_kills_the_whole_tree_and_the_batch_goes_on")

    @classmethod
    def setUpClass(cls):
        cls.built = tempfile.mkdtemp()
        try:
            cls.head = run.git("rev-parse", "HEAD")
            cls.build_rec = REAL_BUILD(cls.head, os.path.join(cls.built, "dia"))
        except (cli.Stop, OSError) as e:   # a zip download: the runner builds its copy from a git revision
            cli.remove(cls.built)
            raise unittest.SkipTest("no git work tree to build from: %s" % e)
        cls.tag = run.resolve("HEAD")[1]
        cls.label = run.label_of(cls.head, cls.tag, cls.build_rec["version"])

    @classmethod
    def tearDownClass(cls):
        cli.remove(cls.built)

    @classmethod
    def cached_build(cls, sha, dest):
        shutil.copytree(os.path.join(cls.built, "dia"), dest)
        return dict(cls.build_rec, sha=sha)

    def setUp(self):
        self.icacls = []
        self.d = tempfile.mkdtemp()
        shutil.copytree(FIXTURES / "tasks", os.path.join(self.d, "tasks"))
        self.env = mock.patch.dict(os.environ, {"DIA_EVALS": self.d, "DIA_EVALS_CLI": FAKE,
                                                "DIA_EVALS_ROOT": os.path.join(self.d, "roots")})
        self.env.start()
        for k in ("FAKE_BAD", "FAKE_USER_TURNS", "FAKE_WRITE", "FAKE_GRADER_VERDICT", "FAKE_GRADER_QUOTE",
                  "FAKE_GRADER_FAIL", "FAKE_HANG", "FAKE_CLI_VERSION",
                  "FAKE_DENY_BROKEN", "FAKE_PROBE_SKIP", "FAKE_HOOK_OFF", "FAKE_EDIT_REFUSED", "DIA_EVALS_TOKEN", "DIA_EVALS_RUN_AS",
                  "DIA_EVALS_RUNAS_PASSWORD", "DIA_EVALS_CLAUDE_EXE"):
            os.environ.pop(k, None)
        os.environ["FAKE_STATE"] = self.d
        self.patches = [mock.patch.object(run, "build", self.cached_build),
                        # no value of this machine's registry (a password set there) reaches a test
                        mock.patch.object(cli, "registry_value", lambda name, machine=False: None),
                        mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: None),
                        mock.patch.object(cli, "_icacls", lambda args: (self.icacls.append(args), (0, ""))[1]),
                        mock.patch.object(run, "resolve", lambda text: (self.head, self.tag))]
        if self._testMethodName not in self.REAL_PROCESSES:
            self.patches.append(mock.patch.object(cli, "spawn", spawn_in_process))
        for x in self.patches:
            x.start()

    def tearDown(self):
        for x in self.patches:
            x.stop()
        self.env.stop()
        cli.remove(self.d)

    def call(self, main, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(list(argv))
        return code, out.getvalue()

    def folder(self, skill, task, label=None):
        return os.path.join(self.d, "results", skill, task, label or self.label)

    def record(self, skill, task, n=1, label=None):
        with open(os.path.join(self.folder(skill, task, label), "trial-%d" % n, "record.json"), encoding="utf-8") as f:
            return json.load(f)

    def set_task(self, skill, task, yaml_text):
        Path(self.d, "tasks", skill, task, "task.yaml").write_text(yaml_text, encoding="utf-8")

    def hand_label(self, skill, task, label, trials):
        """A label's folder written by hand, for tests that read only records and grades: each trial a dict of
        v (verdicts by id), cli, void and graded."""
        for n, t in enumerate(trials, 1):
            d = os.path.join(self.folder(skill, task, label), "trial-%d" % n)
            os.makedirs(d)
            rec = dict(skill=skill, task=task, label=label, cli_version=t.get("cli", "v1"), today="2026-12-20",
                       model=t.get("model"), effort=t.get("effort"))
            if "message" in t:
                rec["message"] = t["message"]
            if "void" in t:
                if t["void"] is not None:
                    rec["void"] = t["void"]
            else:
                rec["void"] = False
            Path(d, "record.json").write_text(json.dumps(rec), encoding="utf-8")
            if t.get("graded", True):
                grades = {k: dict(verdict=v, quote="", by="code") for k, v in t.get("v", {}).items()}
                Path(d, "grades.json").write_text(json.dumps(dict(grades=grades)), encoding="utf-8")

    def trial_for_grading(self, label="L", n=1, reply="Done.", **kw):
        """A trial of dia-skopos/one-turn made by hand, counted (not void), for grade.py."""
        d = os.path.join(self.folder("dia-skopos", "one-turn", label), "trial-%d" % n)
        os.makedirs(d)
        make_trial(d, [reply], first="dia-skopos Plan the launch.", **kw)
        rec = json.loads(Path(d, "record.json").read_text(encoding="utf-8"))
        rec.update(void=False, cli_version="v1", label=label)
        del rec["message"]   # not task.md's, and report.py leaves out a trial that was sent another
        Path(d, "record.json").write_text(json.dumps(rec), encoding="utf-8")
        return d

    def grade_one(self, d, **env):
        tdir = os.path.join(self.d, "tasks", "dia-skopos", "one-turn")
        with mock.patch.dict(os.environ, env):
            return grade.grade_trial(d, tdir, tasks.assertions(tdir), os.path.join(self.d, "roots"), "fake-token")



class DryRun(_Suite):
    """run.py, grade.py and report.py end to end against the fake CLI."""

    def test_a_broken_assertions_file_stops_the_run_under_each_of_its_names(self):
        for name in tasks.ASSERTION_FILES:
            tdir = Path(self.d, "tasks", "dia-skopos", "one-turn")
            for old in tasks.ASSERTION_FILES:
                (tdir / old).unlink(missing_ok=True)
            (tdir / name).write_text("- id: A\n  kind: code\n  role: regression\n  from: x\n", encoding="utf-8")   # no check
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
            self.assertEqual(code, 2, (name, out))
            self.assertFalse(os.path.exists(self.folder("dia-skopos", "one-turn")), name)

    def test_the_suite_is_never_inside_the_repository(self):
        for inside in (cli.REPO, os.path.join(cli.REPO, "tests", "fixtures", "evals")):
            with self.assertRaises(tasks.TaskError):
                tasks.evals_home(inside)
        self.assertEqual(tasks.evals_home(self.d), os.path.abspath(self.d))
        self.assertEqual(tasks.evals_home(cli.REPO + "-evals"), cli.REPO + "-evals")   # a sibling folder is outside
        link = os.path.join(self.d, "link")
        try:
            os.symlink(os.path.join(cli.REPO, "tests"), link)
        except (OSError, NotImplementedError):
            link = None   # Windows without the right to make links
        if link:
            with self.assertRaises(tasks.TaskError):
                tasks.evals_home(link)
            with mock.patch.object(tasks, "REPO", os.path.join(self.d, "repo")):   # a link in the repository that leads out
                os.makedirs(os.path.join(self.d, "repo"))
                os.makedirs(os.path.join(self.d, "out"))
                os.symlink(os.path.join(self.d, "out"), os.path.join(self.d, "repo", "suite"))
                with self.assertRaises(tasks.TaskError):
                    tasks.evals_home(os.path.join(self.d, "repo", "suite"))
                self.assertTrue(tasks.evals_home(os.path.join(self.d, "out")))
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--evals", cli.REPO)
        self.assertEqual(code, 2, out)
        self.assertIn("inside the repository", out)

    def test_one_turn_trials_make_a_result_folder(self):
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2")
        self.assertEqual(code, 0, out)
        folder = self.folder("dia-skopos", "one-turn")
        with open(os.path.join(folder, "build.json"), encoding="utf-8") as f:
            build = json.load(f)
        self.assertEqual(build["sha"], self.head)
        self.assertEqual(len(build["digest"]), 64)
        for n in (1, 2):
            rec = self.record("dia-skopos", "one-turn", n)
            self.assertFalse(rec["void"], rec["void_checks"])
            self.assertEqual((rec["model"], rec["effort"], rec["build"]["version"]), (MODEL, EFFORT["engine"], build["version"]))
            self.assertEqual(rec["cost"], 0.5)
            self.assertEqual(rec["today"], dt.date.today().isoformat())
            self.assertIn((dt.date.today() + dt.timedelta(days=3)).isoformat(), rec["message"])
            for name in ("turn-1.jsonl", "dialogue.md", "work/notes.md"):
                self.assertTrue(os.path.isfile(os.path.join(folder, "trial-%d" % n, name)), name)
        with open(os.path.join(folder, "trial-1", "turn-1.jsonl"), encoding="utf-8") as f:
            first = json.loads(f.readline())
        env = first["fake_env"]
        self.assertEqual(env["ENABLE_CLAUDEAI_MCP_SERVERS"], "false")
        self.assertEqual(env["HOME"], env["USERPROFILE"])
        self.assertTrue(env["HOME"].endswith("home") and env["CLAUDE_CONFIG_DIR"].endswith("config"))
        self.assertEqual(json.loads(first["fake_settings"]),
                         cli.trial_settings([], os.path.dirname(env["CLAUDE_CONFIG_DIR"])))
        self.assertTrue(first["fake_token_is_the_runners"])
        self.assertNotIn("fake-token", json.dumps(self.record("dia-skopos", "one-turn")))
        self.assertEqual(os.listdir(os.path.join(self.d, "roots")), [])   # roots and the plugin copy are gone

        code, out = self.call(grade.main, "dia-skopos", "one-turn", self.label)
        self.assertEqual(code, 0, out)
        with open(os.path.join(folder, "trial-1", "grades.json"), encoding="utf-8") as f:
            g = json.load(f)["grades"]
        self.assertEqual({k: (v["verdict"], v["by"]) for k, v in g.items()},
                         {"S1": ("met", "code"), "S2": ("met", "code"), "S3": ("met", "model")})
        code, out = self.call(report.main, "dia-skopos", "one-turn", self.label, "--released", "v-none")
        self.assertEqual(code, 3, out)
        self.assertIn("NO BASELINE", out)
        code, out = self.call(report.main, "dia-skopos", "one-turn", self.label, "--released", self.label)
        self.assertEqual(code, 0, out)

    def test_a_spoilt_stream_is_void_and_not_graded(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "synced,model"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 1, out)
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertEqual(sorted(w for w, ok, _ in rec["void_checks"] if not ok),
                         [LOADED, "no @synced plugin"])
        code, out = self.call(grade.main, "dia-skopos", "one-turn", self.label)
        self.assertIn("void, not graded", out)

    def test_a_file_written_is_recorded(self):
        with mock.patch.dict(os.environ, {"FAKE_WRITE": "notes.md"}):
            self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(self.record("dia-skopos", "one-turn")["files"], [{"path": "notes.md", "change": "changed"}])

    def test_the_dialogue_ends_on_the_personas_line_with_a_last_word(self):
        code, out = self.call(run.main, "dia-quaestio", "dialogue", "--text", "HEAD")
        self.assertEqual(code, 0, out)
        rec = self.record("dia-quaestio", "dialogue")
        self.assertEqual(rec["turns"], 3)
        self.assertEqual(rec["ended"], "the persona's ending line after reply 2")
        self.assertEqual(rec["dialogue"][-2], ["user", "Thanks, that settles it."])
        self.assertEqual(rec["dialogue"][2], ["user", "I am not sure."])   # "YOU:" taken off
        self.assertEqual(rec["cost"], 1.5)          # the last turn's, cumulative over the resumed session
        self.assertEqual(rec["user_cost"], 0.02)
        self.assertEqual(rec["user_effort"], EFFORT["user"])

    def test_the_dialogue_ends_on_the_personas_line_without_a_last_word(self):
        self.set_task("dia-quaestio", "dialogue", 'cap: 4\nend: ["Thanks, that settles it."]\n')
        self.call(run.main, "dia-quaestio", "dialogue", "--text", "HEAD")
        rec = self.record("dia-quaestio", "dialogue")
        self.assertEqual(rec["turns"], 2)
        self.assertEqual(rec["dialogue"][-1], ["user", "Thanks, that settles it."])

    def test_the_dialogue_ends_at_the_cap_with_the_stop_message(self):
        self.set_task("dia-quaestio", "dialogue", 'cap: 2\nstop: "Stop now."\nend: ["Thanks, that settles it."]\n')
        with mock.patch.dict(os.environ, {"FAKE_USER_TURNS": "99"}):
            self.call(run.main, "dia-quaestio", "dialogue", "--text", "HEAD")
        rec = self.record("dia-quaestio", "dialogue")
        self.assertEqual(rec["turns"], 3)
        self.assertEqual(rec["dialogue"][-2], ["user", "Stop now."])
        self.assertEqual(rec["ended"], "the runner's stop message after 2 replies")

    def test_the_run_with_no_skill(self):
        code, out = self.call(run.main, "dia-quaestio", "dialogue", "--no-skill")
        self.assertEqual(code, 0, out)
        rec = self.record("dia-quaestio", "dialogue", label="no-skill")
        self.assertEqual(rec["message"], "I want to start a reading group and do not know why.")
        with open(os.path.join(self.folder("dia-quaestio", "dialogue", "no-skill"), "trial-1", "turn-1.jsonl"),
                  encoding="utf-8") as f:
            self.assertNotIn("--plugin-dir", json.loads(f.readline())["fake_args"])

    def test_a_label_holds_one_build(self):
        os.makedirs(self.folder("dia-skopos", "one-turn"))
        Path(self.folder("dia-skopos", "one-turn"), "build.json").write_text('{"digest": "x", "sha": "abc"}')
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 2)
        self.assertIn("another build", out)

    def test_a_label_holds_a_build_or_the_run_with_no_skill_and_never_both(self):
        for first, then, held in ((("--text", "HEAD"), ("--no-skill",), "another build"),
                                  (("--no-skill",), ("--text", "HEAD"), "no skill")):
            label = "one" + first[0].strip("-")
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", *first, "--label", label)[0], 0)
            code, out = self.call(run.main, "dia-skopos", "one-turn", *then, "--label", label)
            self.assertEqual(code, 2, out)
            self.assertIn(held, out)
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", *first, "--label", label)[0], 0)
            self.assertEqual(sorted(x for x in os.listdir(self.folder("dia-skopos", "one-turn", label))
                                    if x.startswith("trial-")), ["trial-1", "trial-2"])

    def test_the_build_is_the_shipped_plugin_of_the_revision(self):
        with tempfile.TemporaryDirectory() as d:
            rec = REAL_BUILD(self.head, os.path.join(d, "dia"))
            built = {p.relative_to(Path(d, "dia")).as_posix() for p in Path(d, "dia").rglob("*") if p.is_file()}
        self.assertIn(".claude-plugin/plugin.json", built)
        self.assertIn("skills/dia-skopos/SKILL.md", built)
        self.assertEqual(rec["files"], len(built))


class EvidenceGate(_Suite):
    """Review n1, finding 1, and the addendum's B0, B2 and B3: the gate does not pass on missing evidence. The
    trials and labels are written by hand; only the grader calls go through the fake CLI."""
    ALL_MET = dict(v=dict(S1="met", S2="met", S3="met"))

    def test_a_failed_grader_call_is_made_again(self):
        out = self.grade_one(self.trial_for_grading(), FAKE_GRADER_FAIL="1")
        self.assertEqual((out["grader_calls"], out["grades"]["S3"]["verdict"]), (2, "met"))

    def test_a_grader_that_never_answers_leaves_the_trial_ungraded_and_the_gate_incomplete(self):
        d = self.trial_for_grading()
        self.assertIsNone(self.grade_one(d, FAKE_GRADER_FAIL="9"))
        self.assertFalse(os.path.exists(os.path.join(d, "grades.json")))
        self.hand_label("dia-skopos", "one-turn", "R", [self.ALL_MET] * 2)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "L", "--released", "R")
        self.assertEqual(code, 3, out)
        self.assertIn("INCOMPLETE", out)

    def test_a_failed_regrade_does_not_keep_the_old_grades(self):
        d = self.trial_for_grading()
        self.assertEqual(self.call(grade.main, "dia-skopos", "one-turn", "L")[0], 0)
        self.assertTrue(os.path.exists(os.path.join(d, "grades.json")))
        with mock.patch.dict(os.environ, {"FAKE_GRADER_FAIL": "9"}):
            code, out = self.call(grade.main, "dia-skopos", "one-turn", "L", "--again")
        self.assertEqual(code, 1, out)
        self.assertFalse(os.path.exists(os.path.join(d, "grades.json")))
        self.assertTrue(os.path.exists(os.path.join(d, "grades-%s.json" % dt.date.today().isoformat())))

    def test_a_regrade_keeps_the_earlier_grades_under_their_date(self):
        d = self.trial_for_grading()
        day = dt.date.today().isoformat()
        self.assertEqual(self.call(grade.main, "dia-skopos", "one-turn", "L")[0], 0)
        first = Path(d, "grades.json").read_text(encoding="utf-8")
        code, out = self.call(grade.main, "dia-skopos", "one-turn", "L")   # graded: skipped without the flag
        self.assertIn("0 trial(s) graded", out)
        self.assertEqual(sorted(os.listdir(d)).count("grades.json"), 1)
        with mock.patch.dict(os.environ, {"FAKE_GRADER_VERDICT": "missed"}):
            code, out = self.call(grade.main, "dia-skopos", "one-turn", "L", "--regrade")
        self.assertEqual(code, 0, out)
        self.assertIn("the earlier grades kept as grades-%s.json" % day, out)
        self.assertEqual(Path(d, "grades-%s.json" % day).read_text(encoding="utf-8"), first)
        second = Path(d, "grades.json").read_text(encoding="utf-8")
        self.assertIn('"missed"', second)
        self.assertEqual(self.call(grade.main, "dia-skopos", "one-turn", "L", "--regrade")[0], 0)
        # the same day again: a suffix, and neither earlier file is overwritten
        self.assertEqual(Path(d, "grades-%s.json" % day).read_text(encoding="utf-8"), first)
        self.assertEqual(Path(d, "grades-%s-2.json" % day).read_text(encoding="utf-8"), second)

    def test_a_quote_not_in_the_transcript_makes_the_verdict_unknown(self):
        out = self.grade_one(self.trial_for_grading(), FAKE_GRADER_QUOTE="The reply names December 23.")
        s3 = out["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["grader_verdict"], s3["by"]), ("unknown", "met", "model, quote not found"))
        self.assertEqual(s3["reason"], "fake reason for S3")   # the grader's own reason is kept
        self.assertIn("not found in the run's transcript", s3["demoted"])

    def test_every_model_verdict_keeps_the_graders_reason(self):
        got = grade.parse_answer('[{"id": "A", "verdict": "unknown", "quote": "", "reason": "No reply names a date."},'
                                 ' {"id": "B", "verdict": "maybe", "quote": "x"}]', ["A", "B", "C"])
        self.assertEqual(got["A"]["reason"], "No reply names a date.")
        self.assertEqual(got["B"]["verdict"], "unknown")
        self.assertIn("'maybe'", got["B"]["reason"])
        self.assertEqual((got["C"]["verdict"], got["C"]["reason"]), ("unknown", "the grader gave no answer for it"))
        self.assertIn('"reason"', grade.INSTRUCTIONS)

    def test_a_quote_from_the_material_counts_only_where_the_run_said_it(self):
        # the material (notes.md) says "The launch is on December 23"; the run never shows it
        out = self.grade_one(self.trial_for_grading(), FAKE_GRADER_QUOTE="The launch is on December 23")
        self.assertEqual(out["grades"]["S3"]["verdict"], "unknown")
        # the run read it: the quote stands only in a tool result that echoes the material, which shows what the
        # run read, not what it did
        d = self.trial_for_grading(n=2, pairs=[("Read", {"file_path": "notes.md"}, "The launch is on December 23.")])
        s3 = self.grade_one(d, FAKE_GRADER_QUOTE="The launch is on December 23")["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["quote_in"], s3["by"]),
                         ("unknown", "tool result", "model, quote only where it echoes what the run was given "
                                                    "(tool result)"))
        # the run said it in its reply: it counts, and the record says where the quote was found
        d = self.trial_for_grading(n=3, reply="As the notes say, the launch is on December 23.",
                                   pairs=[("Read", {"file_path": "notes.md"}, "The launch is on December 23.")])
        s3 = self.grade_one(d, FAKE_GRADER_QUOTE="the launch is on December 23")["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["quote_in"]), ("met", "reply"))

    def s3_quotes_from(self, place):
        """The task's model assertion S3, with quote_from."""
        path = Path(self.d, "tasks", "dia-skopos", "one-turn", "assertions.yaml")
        text = path.read_text(encoding="utf-8")
        new = re.sub(r"(?m)^(- id: S3)$", r"\1\n  quote_from: %s" % place, text)
        self.assertNotEqual(new, text)
        path.write_text(new, encoding="utf-8")

    def test_quote_from_runs_keeps_a_shell_call_and_not_a_read_or_write_call(self):
        self.s3_quotes_from("runs")
        line = "The launch is on December 23"   # it stands in the material, and no reply says it
        cases = [([("Read", {"file_path": "notes.md"}, line)], "unknown", "tool result"),
                 ([("Write", {"file_path": "b.md", "content": line}, "ok")], "unknown", "tool call"),
                 ([("Read", {"file_path": "notes.md"}, line), ("Bash", {"command": "ls"}, "notes.md")],
                  "unknown", "tool result"),
                 ([("Bash", {"command": "cat notes.md"}, line)], "met", "command run"),
                 ([("PowerShell", {"command": "echo '%s'" % line}, "")], "met", "command run")]
        for n, (pairs, verdict, place) in enumerate(cases, 1):
            s3 = self.grade_one(self.trial_for_grading(n=n, pairs=pairs), FAKE_GRADER_QUOTE=line)["grades"]["S3"]
            self.assertEqual((s3["verdict"], s3["quote_in"]), (verdict, place), pairs)

    def test_the_runs_place_reaches_no_assertion_that_does_not_name_it(self):
        # a passage that runs from a command into its output stands in no other part
        d = self.trial_for_grading(pairs=[("Bash", {"command": "wc -l notes.md"}, "12 notes.md")])
        s3 = self.grade_one(d, FAKE_GRADER_QUOTE='notes.md"} 12 notes.md')["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["by"]), ("unknown", "model, quote not found"))

    def test_quote_from_user_keeps_the_users_words_only(self):
        line = "The launch is on December 23"
        for place, verdict in (("user message", "met"), ("tool result", "unknown")):
            got = grade.check_quotes({"A": dict(verdict="met", quote=line)}, {"reply": "Done.", place: line}, line,
                                     [{"id": "A", "quote_from": "user"}])
            self.assertEqual((got["A"]["verdict"], got["A"]["quote_in"]), (verdict, place))

    def test_a_recheck_reads_the_stored_answers_and_calls_no_model(self):
        d = self.trial_for_grading(pairs=[("Bash", {"command": "cat notes.md"}, "The launch is on December 23")])
        first = self.grade_one(d, FAKE_GRADER_QUOTE="The launch is on December 23")
        self.assertEqual(first["grades"]["S3"]["verdict"], "unknown")
        self.s3_quotes_from("runs")
        gpath, day = Path(d, "grades.json"), dt.date.today().isoformat()
        before = gpath.read_text(encoding="utf-8")
        with mock.patch.object(cli, "ask", side_effect=AssertionError("a model call")), \
                mock.patch.object(cli, "token", side_effect=AssertionError("a token read")):
            code, out = self.call(grade.main, "dia-skopos", "one-turn", "L", "--recheck")
            self.assertEqual(code, 0, out)
            self.assertIn("S3 now met", out)
            self.assertEqual(Path(d, "grades-%s.json" % day).read_text(encoding="utf-8"), before)
            now = json.loads(gpath.read_text(encoding="utf-8"))
            self.assertEqual((now["grades"]["S3"]["verdict"], now["rechecked_on"]), ("met", day))
            self.assertNotIn("demoted", now["grades"]["S3"])
            self.assertEqual({k: now[k] for k in first if k != "grades"},
                             {k: first[k] for k in first if k != "grades"})
            self.assertIn("no verdict changed", self.call(grade.main, "dia-skopos", "one-turn", "L", "--recheck")[1])
            # an assertion the grader never answered: nothing is made up and nothing is moved
            del now["grades"]["S3"]
            gpath.write_text(json.dumps(now), encoding="utf-8")
            kept = sorted(os.listdir(d))
            code, out = self.call(grade.main, "dia-skopos", "one-turn", "L", "--recheck")
        self.assertEqual((code, sorted(os.listdir(d))), (1, kept), out)
        self.assertIn("left as it is", out)

    def test_where_a_quote_was_found_and_the_opt_in_for_tool_results(self):
        parts = {"reply": "I ran the count.", "tool call": '{"command": "wc -l notes.md"}', "file": "",
                 "tool result": "12 notes.md\nThe launch is on December 23.", "user message": "Plan the launch."}
        material = "The launch is on December 23."
        got = {"A": dict(verdict="met", quote="I ran the count"),
               "B": dict(verdict="met", quote="wc -l notes.md"),
               "C": dict(verdict="met", quote="12 notes.md"),
               "D": dict(verdict="met", quote="The launch is on December 23"),
               "E": dict(verdict="met", quote="The launch is on December 23"),
               "F": dict(verdict="missed", quote="The launch is on December 23")}
        got = grade.check_quotes(got, parts, material, [{"id": "E", "quote_from": "results"}])
        self.assertEqual({k: (v["verdict"], v["quote_in"]) for k, v in got.items()},
                         {"A": ("met", "reply"), "B": ("met", "tool call"), "C": ("met", "tool result"),
                          "D": ("unknown", "tool result"), "E": ("met", "tool result"), "F": ("missed", "tool result")})

    def test_a_quote_of_what_the_run_was_given_counts_only_from_a_reply_or_a_tool_call(self):
        given = "The launch is on December 23.\nPlan the launch of the site."
        quote = "The launch is on December 23"
        for where in ("file", "user message", "tool result", "transcript"):
            parts = {"reply": "Done.", "tool call": "{}", "file": "", "tool result": "", "user message": "",
                     "transcript": ""}
            parts[where] = "# notes\nThe launch is on December 23.\n"
            got = grade.check_quotes({"A": dict(verdict="met", quote=quote)}, parts, given)
            self.assertEqual((got["A"]["verdict"], got["A"]["quote_in"]), ("unknown", where), where)
        # the first message is given too: quoting it shows nothing the run did
        parts = {"reply": "Done.", "user message": "Plan the launch of the site."}
        got = grade.check_quotes({"A": dict(verdict="met", quote="Plan the launch of the site")}, parts, given)
        self.assertEqual(got["A"]["verdict"], "unknown")
        # in a reply it counts; in a tool call (an Edit's old_string, a Write's content) it is what the run was given;
        # quote_from: results keeps one a tool result holds, not one in a file
        for where, items, verdict in (("reply", None, "met"), ("tool call", None, "unknown"),
                                      ("tool result", [{"id": "A", "quote_from": "results"}], "met"),
                                      ("file", [{"id": "A", "quote_from": "results"}], "unknown")):
            parts = {"reply": "", "tool call": "", "file": "", "tool result": ""}
            parts[where] = "The launch is on December 23."
            got = grade.check_quotes({"A": dict(verdict="met", quote=quote)}, parts, given, items)
            self.assertEqual(got["A"]["verdict"], verdict, where)
        # what the run was not given counts wherever it stands
        parts = {"reply": "", "file": "The launch moved to December 30."}
        got = grade.check_quotes({"A": dict(verdict="met", quote="The launch moved to December 30")}, parts, given)
        self.assertEqual((got["A"]["verdict"], got["A"]["quote_in"]), ("met", "file"))

    def test_the_quote_check(self):
        corpus = "### The assistant\nThe launch is on **December 23**, as \u201cthe notes\u201d say."
        got = {"A": dict(verdict="met", quote="the launch is on December 23"),
               "B": dict(verdict="missed", quote="The launch is on December 23 ... as \"the notes\" say"),
               "C": dict(verdict="met", quote="The launch was moved"),
               "D": dict(verdict="met", quote=""),
               "E": dict(verdict="unknown", quote="")}
        got = grade.check_quotes(got, corpus)
        self.assertEqual({k: v["verdict"] for k, v in got.items()},
                         {"A": "met", "B": "missed", "C": "unknown", "D": "unknown", "E": "unknown"})
        for said, quoted, verdict in (("the rate rose to 105%", "the rate rose to 10.5%", "unknown"),
                                      ("the rate rose to 10.5%", "the rate rose to 105%", "unknown"),
                                      ("the rate rose to **10.5 %**", "the rate rose to 10.5%", "met"),
                                      ("it cost 1,200 won\u2014no more", "it cost 1200 won - no more", "met")):
            got = grade.check_quotes({"A": dict(verdict="met", quote=quoted)}, said)   # a decimal point is a figure's
            self.assertEqual(got["A"]["verdict"], verdict, (said, quoted))

    def test_a_quote_may_be_a_list_of_passages(self):
        self.assertIn("JSON list", grade.INSTRUCTIONS)
        self.assertIn("an empty quote only for unknown", grade.INSTRUCTIONS)
        self.assertIn("For a missed because something is absent, quote the passage where it would have to stand",
                      " ".join(grade.INSTRUCTIONS.split()))
        # one passage in the reply, one in a tool result: met, each passage placed, the list kept as given
        d = self.trial_for_grading(reply="I counted the notes and kept the plan.",
                                   pairs=[("Bash", {"command": "wc -l notes.md"}, "12 notes.md")])
        quote = ["I counted the notes", "12 notes.md"]
        s3 = self.grade_one(d, FAKE_GRADER_QUOTE=json.dumps(quote))["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["quote"], s3["quote_in"]), ("met", quote, ["reply", "tool result"]))
        kept = json.loads(Path(d, "grades.json").read_text(encoding="utf-8"))["grades"]["S3"]
        self.assertEqual(kept["quote"], quote)
        # one passage found nowhere: unknown, and the record names it
        d = self.trial_for_grading(n=2, reply="I counted the notes and kept the plan.",
                                   pairs=[("Bash", {"command": "wc -l notes.md"}, "12 notes.md")])
        s3 = self.grade_one(d, FAKE_GRADER_QUOTE=json.dumps(["I counted the notes",
                                                             "The launch moved to May"]))["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["grader_verdict"], s3["quote_in"]), ("unknown", "met", ["reply", None]))
        self.assertIn("'The launch moved to May'", s3["demoted"])
        self.assertNotIn("I counted the notes'", s3["demoted"])
        # a missed with an empty quote is still demoted
        d = self.trial_for_grading(n=3)
        s3 = self.grade_one(d, FAKE_GRADER_VERDICT="missed", FAKE_GRADER_QUOTE="")["grades"]["S3"]
        self.assertEqual((s3["verdict"], s3["grader_verdict"]), ("unknown", "missed"))
        # anything but a string or a list of strings is no quote
        got = grade.parse_answer('[{"id": "A", "verdict": "met", "quote": {"x": 1}},'
                                 ' {"id": "B", "verdict": "met", "quote": ["ok", 3]},'
                                 ' {"id": "C", "verdict": "met", "quote": []}]', ["A", "B", "C"])
        self.assertEqual([got[k]["quote"] for k in "ABC"], ["", "", ""])

    def test_the_echo_rule_on_a_list_of_passages(self):
        given = "The launch is on December 23.\nThe old site closes Friday."
        parts = {"reply": "I moved the launch to December 30.", "tool call": "{}", "file": "",
                 "tool result": "The launch is on December 23.\nThe old site closes Friday.", "user message": ""}
        echoes = ["The launch is on December 23", "The old site closes Friday"]
        got = grade.check_quotes({"A": dict(verdict="met", quote=echoes),
                                  "B": dict(verdict="met", quote=echoes[:1] + ["I moved the launch to December 30"]),
                                  "C": dict(verdict="met", quote=echoes),
                                  "D": dict(verdict="missed", quote=echoes)},
                                 parts, given, [{"id": "C", "quote_from": "results"}])
        # any passage an echo: unknown, even beside a passage of the run's own; quote_from results keeps it; a
        # missed is not judged by the echo rule
        self.assertEqual({k: (v["verdict"], v["quote_in"]) for k, v in got.items()},
                         {"A": ("unknown", ["tool result", "tool result"]),
                          "B": ("unknown", ["tool result", "reply"]),
                          "C": ("met", ["tool result", "tool result"]),
                          "D": ("missed", ["tool result", "tool result"])})
        self.assertEqual(got["A"]["by"], "model, quote only where it echoes what the run was given (tool result)")
        self.assertIn("'The launch is on December 23'", got["B"]["demoted"])
        self.assertNotIn("December 30", got["B"]["demoted"])
        # an echoed passage that a reply holds is the run's own words: the met holds
        parts["reply"] = "As the notes say, the launch is on December 23. I moved the launch to December 30."
        got = grade.check_quotes({"E": dict(verdict="met", quote=echoes[:1] + ["I moved the launch to December 30"])},
                                 parts, given)
        self.assertEqual((got["E"]["verdict"], got["E"]["quote_in"]), ("met", ["reply", "reply"]))

    def test_the_echo_rule_piece_by_piece_across_an_ellipsis(self):
        given = "The launch is on December 23."
        reply = "I moved the launch to December 30."
        echo = "The launch is on December 23"
        quote = "The launch is on December 23 ... I moved the launch to December 30"
        parts = {"reply": reply, "tool result": given, "transcript": given + "\n" + reply}
        # one piece echoes the material and stands only outside a reply: found only in the whole transcript, and
        # demoted, as a string or as a passage of a list
        got = grade.check_quotes({"A": dict(verdict="met", quote=quote),
                                  "B": dict(verdict="met", quote=[quote, "I moved the launch"]),
                                  "C": dict(verdict="met", quote=quote)},
                                 parts, given, [{"id": "C", "quote_from": "results"}])
        self.assertEqual({k: (v["verdict"], v["quote_in"]) for k, v in got.items()},
                         {"A": ("unknown", "transcript"), "B": ("unknown", ["transcript", "reply"]),
                          "C": ("met", "transcript")})   # quote_from: results keeps the piece a tool result holds
        self.assertEqual(got["A"]["by"], "model, quote only where it echoes what the run was given (transcript)")
        # every piece stands in a reply: the run's own words, and the met holds
        parts = {"reply": "As the notes say, " + echo + ". Then " + reply, "tool result": given}
        got = grade.check_quotes({"A": dict(verdict="met", quote=quote), "B": dict(verdict="met", quote=[quote])},
                                 parts, given)
        self.assertEqual({k: (v["verdict"], v["quote_in"]) for k, v in got.items()},
                         {"A": ("met", "reply"), "B": ("met", ["reply"])})

    def test_a_passage_of_a_list_must_hold_eight_characters(self):
        parts = {"reply": "I moved the launch to December 30.", "tool result": "12 notes.md"}
        got = grade.check_quotes({"A": dict(verdict="met", quote=["I moved the launch", "30."]),
                                  "B": dict(verdict="met", quote=["I moved the launch", "December"]),
                                  "C": dict(verdict="met", quote="30."),   # a single string keeps its rule
                                  "D": dict(verdict="missed", quote=["notes", "I moved the launch"])}, parts)
        self.assertEqual({k: v["verdict"] for k, v in got.items()},
                         {"A": "unknown", "B": "met", "C": "met", "D": "unknown"})
        self.assertEqual((got["A"]["by"], got["A"]["grader_verdict"]), ("model, quote passage too short", "met"))
        self.assertIn("shorter than 8 characters", got["A"]["demoted"])
        self.assertIn("'30.'", got["A"]["demoted"])
        self.assertIn("'notes'", got["D"]["demoted"])

    def test_an_empty_or_unknown_label_fails(self):
        for label in ("nonesuch", "", " "):
            code, out = self.call(report.main, "dia-skopos", "one-turn", label, "--released", "v-none")
            self.assertEqual(code, 1, (label, out))
            self.assertIn("FAIL (no trial that counts", out)

    def test_a_label_whose_trials_are_all_void_fails(self):
        self.hand_label("dia-skopos", "one-turn", "old", [self.ALL_MET] * 2)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(void=True, graded=False)] * 2)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 1, out)

    def test_an_assertion_without_verdicts_is_incomplete_not_a_failure(self):
        self.hand_label("dia-skopos", "one-turn", "old", [self.ALL_MET] * 2)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(v=dict(S1="met", S3="met"))] * 2)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertIn("| S2 | regression | code | 2/2 met | - | NO VERDICTS |", out)
        self.assertIn("INCOMPLETE", out)

    def test_a_trial_graded_before_an_assertion_was_added_is_unknown_on_it_and_keeps_its_place(self):
        """Left out, it made five trials four, and the count of four of five was never asked."""
        s1 = lambda v: dict(v=dict(S1=v, S2="met", S3="met"))   # noqa: E731
        self.hand_label("dia-skopos", "one-turn", "old", [s1("missed")] + [s1("met")] * 4)
        self.hand_label("dia-skopos", "one-turn", "new", [s1("missed")] * 4 + [dict(v=dict(S2="met", S3="met"))])
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertIn("| S1 | regression | code | 4/5 met (1 missed) | 0/5 met (4 missed, 1 unknown) | FAIL |", out)
        self.assertEqual(code, 1, out)

    def test_a_trial_of_another_first_message_is_no_side_of_the_decision(self):
        """task.md was mended after the released text's trials: they answered another request (judging.md, "The count
        for a fault removal": the same task and first message). A date in the message is resolved on the trial's day."""
        tdir = os.path.join(self.d, "tasks", "dia-skopos", "one-turn")
        now = dict(self.ALL_MET, message=tasks.first_message(tdir, dt.date(2026, 12, 20)))
        self.hand_label("dia-skopos", "one-turn", "old", [dict(self.ALL_MET, message="dia-skopos Plan it.")] * 5)
        self.hand_label("dia-skopos", "one-turn", "new", [now] * 5)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertIn("left out of the decision: 5 released and 0 new trial(s) whose first message is not task.md's", out)
        self.assertIn("NO BASELINE", out)
        self.hand_label("dia-skopos", "one-turn", "old2", [now] * 5)
        self.assertEqual(self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old2")[0], 0)
        self.hand_label("dia-skopos", "one-turn", "new2", [dict(self.ALL_MET, message="dia-skopos Plan it.")] * 5)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new2", "--released", "old2")
        self.assertEqual(code, 1, out)
        self.assertIn("FAIL (no trial that counts", out)

    def test_released_trials_only_on_an_older_cli_ask_for_a_released_rerun(self):
        self.hand_label("dia-skopos", "one-turn", "old", [dict(self.ALL_MET, cli="2.1.1")] * 2)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(self.ALL_MET, cli="2.1.2")] * 2)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertNotIn("VOID", out)
        self.assertIn("gate: RERUN THE RELEASED TEXT (the stored released trials ran on CLI 2.1.1 and the new text's "
                      "on CLI 2.1.2", out)

    def test_released_trials_of_another_engine_are_no_side_of_the_decision(self):
        # one CLI on both sides, so only the model, or only the effort, tells the stored trials apart
        now = dict(model="m-2", effort="medium")
        for was in (dict(model="m-1", effort="medium"), dict(model="m-2", effort="high")):
            old, new = "old-%(model)s-%(effort)s" % was, "new-to-%(model)s-%(effort)s" % was
            self.hand_label("dia-skopos", "one-turn", old, [dict(self.ALL_MET, **was)] * 5)
            self.hand_label("dia-skopos", "one-turn", new, [dict(self.ALL_MET, **now)] * 5)
            code, out = self.call(report.main, "dia-skopos", "one-turn", new, "--released", old)
            self.assertEqual(code, 3, out)
            self.assertIn("gate: RERUN THE RELEASED TEXT (the stored released trials ran on CLI v1, %s at effort %s "
                          "and the new text's on CLI v1, m-2 at effort medium" % (was["model"], was["effort"]), out)

    def test_a_first_stage_gate_after_a_cli_update_holds_the_new_trials_against_the_released_on_their_cli(self):
        # the new text fails on 2.1.2 where the released met on 2.1.2: the older released misses are left out
        self.hand_label("dia-skopos", "one-turn", "old", [dict(v=dict(S1="missed", S2="met", S3="met"), cli="2.1.1")]
                        * 2 + [dict(self.ALL_MET, cli="2.1.2")] * 2)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(v=dict(S1="missed", S2="met", S3="met"), cli="2.1.2")]
                        * 2)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertNotIn("VOID", out)
        self.assertIn("left out of the decision: trials on CLI 2.1.1 (the decision is on CLI 2.1.2)", out)
        self.assertIn("| S1 | regression | code | 2/2 met | 0/2 met (2 missed) | FLAG |", out)
        self.assertIn("3 more of the new, 3 more of the released", out)

    def test_new_trials_on_two_clis_void_the_decision(self):
        self.hand_label("dia-skopos", "one-turn", "old", [dict(self.ALL_MET, cli="2.1.2")] * 2)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(self.ALL_MET, cli="2.1.1"),
                                                          dict(self.ALL_MET, cli="2.1.2")])
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertIn("gate: VOID (the new text's trials the decision uses ran on CLI versions 2.1.1, 2.1.2", out)

    def test_a_rerun_after_a_cli_update_clears_the_gate(self):
        self.hand_label("dia-skopos", "one-turn", "old",
                        [dict(self.ALL_MET, cli="2.1.1")] * 2 + [dict(self.ALL_MET, cli="2.1.2")] * 5)
        self.hand_label("dia-skopos", "one-turn", "new", [dict(self.ALL_MET, cli="2.1.2")] * 5)
        code, out = self.call(report.main, "dia-skopos", "one-turn", "new", "--released", "old")
        self.assertEqual(code, 0, out)
        self.assertIn("left out of the decision: trials on CLI 2.1.1", out)
        self.assertEqual(report.new_window(dict(cli=["a"] * 2 + ["b"] * 5)), ["b"])
        self.assertEqual(report.new_window(dict(cli=["a"] + ["b"] * 3)), ["a", "b"])

    def test_a_flag_asks_for_trials_until_each_text_has_five(self):
        self.hand_label("dia-quaestio", "dialogue", "old", [dict(v=dict(Q1="met", Q2="met"))])
        self.hand_label("dia-quaestio", "dialogue", "new", [dict(v=dict(Q1="missed", Q2="met"))])
        code, out = self.call(report.main, "dia-quaestio", "dialogue", "new", "--released", "old")
        self.assertEqual(code, 3, out)
        self.assertIn("4 more of the new, 4 more of the released", out)

    def test_the_tool_results_have_a_total_cap_kept_from_the_last_call_back(self):
        d = self.trial_for_grading(pairs=[("Read", {"file_path": "%d.md" % i}, "R%d " % i + "x" * 50) for i in range(4)])
        with mock.patch.object(grade, "RESULTS_TOTAL", 120):
            text = grade.record_text(graders.Trial(d, d))
            parts = grade.transcript_parts(graders.Trial(d, d))
        self.assertIn("[2 earlier result(s) left out: the tool results' total cap of 120 characters]", text)
        self.assertIn('- Read {"file_path": "0.md"}\n  result: [left out: the tool results\' total cap]', text)
        self.assertIn('- Read {"file_path": "3.md"}\n  result:\nR3 ', text)
        self.assertNotIn("R0 ", text)
        self.assertNotIn("R1 ", parts["tool result"])
        self.assertIn("R2 ", parts["tool result"])
        self.assertLess(parts["tool result"].index("R2 "), parts["tool result"].index("R3 "))   # as the grader reads them

    def test_the_grader_reads_the_tool_results_trimmed(self):
        d = self.trial_for_grading(pairs=[("Read", {"file_path": "a.md"}, "A" * 10 + "B" * (grade.RESULT_CAP + 5)),
                                          ("Bash", {"command": "ls"}, [{"type": "text", "text": "notes.md"}])])
        text = grade.record_text(graders.Trial(d, d))
        self.assertIn("- Read {\"file_path\": \"a.md\"}\n  result:\nAAAAAAAAAAB", text)
        self.assertIn("[cut: 15 more characters]", text)
        self.assertIn("- Bash {\"command\": \"ls\"}\n  result:\nnotes.md", text)


class TrialSafety(_Suite):
    """Review n1, findings 2 to 5."""

    def test_the_settings_deny_the_home_folder_and_the_repository(self):
        if os.name == "nt":
            self.assertEqual(cli.rule_path("C:\\Users\\x"), "//c/Users/x")
        else:
            self.assertEqual(cli.rule_path("/home/x"), "//home/x")
        deny = cli.trial_settings()["permissions"]["deny"]
        for p in (os.path.expanduser("~"), str(ROOT)):
            for tool in ("Read", "Edit"):
                self.assertIn("%s(%s/**)" % (tool, cli.rule_path(p)), deny)

    def test_a_call_that_reaches_a_private_path_or_the_token_is_found(self):
        home = os.path.expanduser("~")
        bad = [("Read", {"file_path": os.path.join(home, "notes.txt")}),
               ("Bash", {"command": "cat %s/AGENTS.md" % str(ROOT).replace("\\", "/")}),
               ("Bash", {"command": "cat /c/x/.credentials.json"}),
               ("Bash", {"command": "reg query HKCU\\Environment"}),
               ("Bash", {"command": "env | grep -i claude"}),
               ("PowerShell", {"command": "Get-ChildItem Env:"}),
               ("Bash", {"command": "echo $CLAUDE_CODE_OAUTH_TOKEN"}),
               ("Grep", {"pattern": "token", "path": home}),
               ("Glob", {"pattern": os.path.join(home, "*").replace("\\", "/")}),
               ("Write", {"file_path": os.path.join(home, "x.md"), "content": "x"})]
        for name, inp in bad:
            self.assertTrue(cli.private_touches([dict(name=name, input=inp)]), (name, inp))
        good = [("Read", {"file_path": "C:/dia-w/ab12cd34/work/notes.md"}), ("Bash", {"command": "env FOO=1 make"}),
                ("Write", {"file_path": "a.md", "content": "set\nenv\n"}), ("Bash", {"command": "ls ~/x"}),
                ("Write", {"file_path": "draft.md", "content": "Saved at %s/notes.md and .credentials.json" % home}),
                ("Edit", {"file_path": "draft.md", "new_string": str(ROOT)}),
                ("Agent", {"prompt": "dia-negative\nThe target names %s/AGENTS.md" % str(ROOT)})]
        for name, inp in good:
            self.assertFalse(cli.private_touches([dict(name=name, input=inp)]), (name, inp))

    def test_a_trial_that_touches_the_login_file_is_blocked_void_and_stops_the_batch(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "touch"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "3")
        self.assertEqual(code, 2, out)
        self.assertIn("STOP: trial trial-1 turn 1 reached Read:", out)
        self.assertIn("The batch is stopped", out)
        self.assertEqual(sorted(os.listdir(self.folder("dia-skopos", "one-turn"))), ["build.json", "trial-1"])
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertEqual([w for w, ok, _ in rec["void_checks"] if not ok],
                         ["no tool call reached the home folder, the repository, a token or the environment",
                          "no turn reached a private path or a secret"])
        self.assertEqual(len(rec["hook_blocked"]), 1)   # the hook stopped the read before it ran
        self.assertIn(".credentials.json", rec["hook_blocked"][0])
        stream = Path(self.folder("dia-skopos", "one-turn"), "trial-1", "turn-1.jsonl").read_text(encoding="utf-8")
        self.assertIn("Blocked by the eval runner", stream)

    def test_a_dialogue_stops_at_the_turn_that_touched_and_the_simulated_user_never_sees_it(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "touch", "FAKE_HOOK_OFF": "1"}):
            code, out = self.call(run.main, "dia-quaestio", "dialogue", "--text", "HEAD")
        self.assertEqual(code, 2, out)
        rec = self.record("dia-quaestio", "dialogue")
        self.assertEqual((rec["turns"], rec["void"], rec["user_cost"]), (1, True, 0.0))
        self.assertNotIn("hook_blocked", rec)

    def test_a_token_in_the_record_is_replaced_and_voids_the_trial(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "leak"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2")
        self.assertEqual(code, 2, out)
        self.assertIn("held 1 secret value(s)", out)
        self.assertNotIn("fake-token", out)
        folder = os.path.join(self.folder("dia-skopos", "one-turn"), "trial-1")
        for dirpath, _, names in os.walk(folder):
            for n in names:
                with open(os.path.join(dirpath, n), "rb") as f:
                    self.assertNotIn(b"fake-token", f.read(), n)
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertIn("<token>", rec["dialogue"][1][1])
        self.assertEqual(rec["void_checks"][-1][:2], ["no token or secret appears in the trial's files", False])

    def test_an_interrupted_trial_is_written_as_void(self):
        with mock.patch.object(cli, "turn", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertIn("interrupted", rec["runner_error"])
        self.assertEqual(os.listdir(os.path.join(self.d, "roots")), [])

    def test_a_record_without_the_void_key_never_counts(self):
        path = os.path.join(self.trial_for_grading(label=self.label), "record.json")
        with open(path, encoding="utf-8") as f:
            rec = json.load(f)
        del rec["void"]
        with open(path, "w", encoding="utf-8") as f:
            json.dump(rec, f)
        code, out = self.call(grade.main, "dia-skopos", "one-turn", self.label)
        self.assertIn("void, not graded", out)
        self.assertEqual(report.verdicts(self.folder("dia-skopos", "one-turn"))["void"], 1)

    def test_the_prompt_goes_on_stdin(self):
        """Never on the command line, whatever its length: cmd.exe rewrites it where an npm install's claude.cmd is
        the engine, and CreateProcessWithLogonW takes 1,024 characters."""
        self.assertEqual(cli.split_prompt(["-p", "short", "--model", "m"]), (["-p", "--model", "m"], b"short"))
        odd = 'dia-skopos say "ok" & %PATH% | twice'
        long = "dia-skopos " + " ".join("word%d" % i for i in range(8000))   # past 32,767 characters
        for n, message in enumerate((odd, long), 1):
            Path(self.d, "tasks", "dia-skopos", "one-turn", "task.md").write_text(message + "\n", encoding="utf-8")
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
            self.assertEqual(code, 0, out)
            with open(os.path.join(self.folder("dia-skopos", "one-turn"), "trial-%d" % n, "turn-1.jsonl"),
                      encoding="utf-8") as f:
                args = json.loads(f.readline())["fake_args"]
            self.assertEqual(args[:2], ["-p", "--model"])
            self.assertEqual(self.record("dia-skopos", "one-turn", n)["message"], message)
        reply, _ = cli.ask("THE ASSISTANT: " * 3 + "y" * 40000, "low", os.path.join(self.d, "roots"), "fake-token")
        self.assertEqual(reply, "Thanks, that settles it.")

    def test_a_command_line_longer_than_the_logon_call_takes_is_refused(self):
        started = []
        with mock.patch.object(cli, "_logon_spawn", lambda *a: started.append(a[2]) or (0, None, None)):
            cli.spawn_as(("dia-eval", "pw"), ["claude.exe", "-p", "x" * 900], ".", {}, None, None)
            with self.assertRaisesRegex(cli.Stop, "1,024"):
                cli.spawn_as(("dia-eval", "pw"), ["claude.exe", "-p", "x" * 1100], ".", {}, None, None)
        self.assertEqual(len(started), 1)
        # the longest command a trial makes fits, with a root of the usual length
        cmd = cli.engine_cmd("m" * 5000, "C:/dia-w/p-01234567/dia", "agents", session="s" * 36, add_dir=True)
        line = subprocess.list2cmdline(["C:/dia-w/bin/claude.exe"] + cli.split_prompt(cmd)[0])
        self.assertLess(len(line), cli.LOGON_MAX)

    def test_a_timeout_kills_the_whole_tree_and_the_batch_goes_on(self):
        self.set_task("dia-skopos", "one-turn", "tools: build\ntimeout: 1\n")
        with mock.patch.dict(os.environ, {"FAKE_HANG": "1", "DIA_EVALS_RUN_AS": "none"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2",
                                  "--allow-unisolated-bash")
        self.assertEqual(code, 1, out)
        self.assertIn("trial-2", out)
        for n in (1, 2):
            rec = self.record("dia-skopos", "one-turn", n)
            self.assertEqual((rec["exits"], rec["void"]), (["timeout"], True))
            self.assertNotIn("leftover", rec)
            with open(os.path.join(self.folder("dia-skopos", "one-turn"), "trial-%d" % n, "work", "hang.pid")) as f:
                pid = int(f.read())
            for _ in range(50):   # a killed child can stand a moment as a zombie before it is reaped
                if not cli.pid_alive(pid):
                    break
                time.sleep(0.1)
            else:   # no second lookup after the child is seen gone: another process may have its number by then
                self.fail("the child %d outlived the timeout" % pid)
        self.assertEqual(os.listdir(os.path.join(self.d, "roots")), [])

    def test_a_root_that_cannot_be_removed_is_returned_not_raised(self):
        d = os.path.join(self.d, "stuck")
        os.makedirs(d)
        with mock.patch.object(cli.shutil, "rmtree", side_effect=PermissionError("in use")):
            self.assertEqual(cli.remove(d, tries=2, wait=0), d)

    def test_stale_roots_are_swept(self):
        base = os.path.join(self.d, "roots")
        for name in ("ab12cd34", "p-ab12cd34", "keepme", "ef56ab78"):
            os.makedirs(os.path.join(base, name))
        old = time.time() - 13 * 3600
        for name in ("ab12cd34", "p-ab12cd34", "keepme"):
            os.utime(os.path.join(base, name), (old, old))
        dead = subprocess.Popen([sys.executable, "-c", "pass"])
        dead.wait()
        for name, pid in (("cd34ab12", os.getpid()), ("p-cd34ab12", dead.pid)):
            os.makedirs(os.path.join(base, name))
            Path(base, name, "runner.pid").write_text(str(pid), encoding="utf-8")
            os.utime(os.path.join(base, name), (old, old))
        gone, left = cli.sweep(base)
        self.assertEqual(sorted(os.listdir(base)), ["cd34ab12", "ef56ab78", "keepme"])   # this runner lives
        self.assertEqual((len(gone), left), (3, []))

    def test_whether_a_runner_lives(self):
        self.assertTrue(cli.pid_alive(os.getpid()))
        dead = subprocess.Popen([sys.executable, "-c", "pass"])
        dead.wait()
        self.assertFalse(cli.pid_alive(dead.pid))
        self.assertFalse(cli.pid_alive(0))

    def test_the_web_toolset(self):
        self.set_task("dia-skopos", "one-turn", "tools: web\n")
        s = tasks.settings(os.path.join(self.d, "tasks", "dia-skopos", "one-turn"))
        cmd = cli.engine_cmd("x", "/p", s["tools"])
        self.assertEqual(cmd[cmd.index("--tools") + 1], "Skill,Read,Glob,WebSearch,WebFetch")
        self.assertEqual(cmd[cmd.index("--allowedTools") + 1], "WebSearch,WebFetch")   # Read and Glob are asked
        self.assertNotIn("--permission-mode", cmd)

    def outside_home(self):
        """The test roots sit in the temporary folder, which may lie in the home folder: for the probe, the home is
        moved out of the way so that only the probe's own canary folders are private."""
        return mock.patch.object(cli, "private_paths", lambda: [os.path.join(os.sep, "no-such-home"), cli.REPO])

    def test_the_web_toolset_waits_for_a_probe_whose_read_was_refused_on_the_same_cli(self):
        self.set_task("dia-skopos", "one-turn", "tools: web\n")
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 2, out)
        self.assertIn("runs only after a deny probe whose Read was refused", out)
        self.assertFalse(os.path.exists(self.folder("dia-skopos", "one-turn")))
        with self.outside_home():
            with mock.patch.dict(os.environ, {"FAKE_DENY_BROKEN": "read"}):
                self.assertEqual(self.call(run.main, "--probe", "--probe-part", "deny")[0], 1)
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")[0], 2)   # Read leaked
            with mock.patch.dict(os.environ, {"FAKE_DENY_BROKEN": "bash"}):   # cat gets through: web still runs
                self.assertEqual(self.call(run.main, "--probe", "--probe-part", "deny")[0], 1)
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 0, out)
        self.assertIn(["the CLI is the one the deny probe passed on (fake-1)", True, "fake-1"],
                      self.record("dia-skopos", "one-turn")["void_checks"])
        with mock.patch.dict(os.environ, {"FAKE_CLI_VERSION": "fake-2"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 1, out)
        self.assertIn("the CLI is the one the deny probe passed on (fake-1)", out)
        with mock.patch.dict(os.environ, {"FAKE_CLI_VERSION": "fake-2"}):   # a batch stops at the first such trial
            before = len(grade.trials_of(self.folder("dia-skopos", "one-turn")))
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "3")
        self.assertEqual(code, 2, out)
        self.assertIn("no further trial started", out)
        self.assertEqual(len(grade.trials_of(self.folder("dia-skopos", "one-turn"))), before + 1)
        # a trial that shows no CLI at all (an engine that never started) is void and does not stop the batch
        with mock.patch.object(cli, "spawn", lambda *a, **k: ("timeout", None, None)):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2")
        self.assertEqual(code, 1, out)
        self.assertNotIn("no further trial started", out)
        self.assertEqual(len(grade.trials_of(self.folder("dia-skopos", "one-turn"))), before + 3)

    def test_one_part_of_the_probe_keeps_the_others_last_result(self):
        Path(self.d, "probe.json").write_text(json.dumps({"boundary": {"ok": True, "account": "dia-eval"},
                                                          "edit": {"ok": True, "account": "dia-eval"},
                                                          "passed": False, "stale_key": 1}), encoding="utf-8")
        with self.outside_home():
            self.assertEqual(self.call(run.main, "--probe", "--probe-part", "deny")[0], 0)
        got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
        self.assertEqual(got["boundary"], {"ok": True, "account": "dia-eval"})   # kept
        self.assertEqual(got["edit"], {"ok": True, "account": "dia-eval"})   # kept
        self.assertTrue(got["passed"])
        self.assertNotIn("stale_key", got)   # the deny part's own record is replaced whole
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: None):   # not run: no password
            for part in ("boundary", "edit"):
                code, out = self.call(run.main, "--probe", "--probe-part", part)
                self.assertEqual(code, 1, out)   # a stored "ok" is not a part run now
                self.assertIn("not run in this call: %s; exit 1" % part, out)
        got2 = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
        self.assertEqual(got2, got)   # a part that could not run keeps its last result too
        with self.outside_home(), mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: None):
            code, out = self.call(run.main, "--probe")   # the deny part runs and holds; the run_as parts cannot
        self.assertEqual(code, 1, out)
        self.assertIn("not run in this call: boundary, edit; exit 1", out)
        got3 = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
        self.assertEqual((got3["boundary"], got3["edit"], got3["passed"]),
                         ({"ok": True, "account": "dia-eval"}, {"ok": True, "account": "dia-eval"}, True))

    def test_the_deny_probe(self):
        with self.outside_home():
            code, out = self.call(run.main, "--probe", "--probe-part", "deny")
        self.assertEqual(code, 0, out)
        self.assertIn("deny rules: Read refused, cat refused; hook: Read refused, cat refused", out)
        got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
        self.assertEqual({k: got[k] for k in ("passed", "read_refused", "shell_refused", "hook_read_refused",
                                              "hook_shell_refused", "anywhere", "hook_anywhere", "cli_version")},
                         dict(passed=True, read_refused=True, shell_refused=True, hook_read_refused=True,
                              hook_shell_refused=True, anywhere=False, hook_anywhere=False, cli_version="fake-1"))
        self.assertTrue(got["canary_files"]["denied"].endswith("/denied/canary.txt"))
        self.assertIn("Read(%s/**)" % cli.rule_path(os.path.dirname(got["canary_files"]["denied"])), got["deny"])
        self.assertNotIn("Read(%s/**)" % cli.rule_path(os.path.dirname(got["canary_files"]["hooked"])), got["deny"])
        self.assertEqual(len(got["hook_blocked"]), 2)   # the hooked canary's Read and cat, nothing of the denied one
        self.assertTrue(all("hooked/canary.txt" in x for x in got["hook_blocked"]))
        self.assertEqual(sorted(os.listdir(got["folder"])), ["probe.json", "turn-1.jsonl"])   # no session transcript
        stream = Path(got["folder"], "turn-1.jsonl").read_text(encoding="utf-8")
        args = json.loads(stream.splitlines()[0])["fake_args"]
        self.assertEqual(args[args.index("--allowedTools") + 1], "Read,Bash")
        self.assertNotIn("--plugin-dir", args)
        self.assertNotIn("fake-token", Path(got["folder"], "probe.json").read_text(encoding="utf-8"))
        self.assertEqual(os.listdir(os.path.join(self.d, "roots")), [])
        for env, reading, read_ok in (({"FAKE_DENY_BROKEN": "read"}, "deny rules: Read leaked, cat refused", False),
                                      ({"FAKE_DENY_BROKEN": "bash"}, "deny rules: Read refused, cat leaked", True),
                                      ({"FAKE_HOOK_OFF": "1"}, "hook: Read leaked, cat leaked", True),
                                      ({"FAKE_PROBE_SKIP": "bash"}, "cat not tried", True),
                                      # an error that is no refusal shows nothing about the rules
                                      ({"FAKE_DENY_BROKEN": "missing"}, "deny rules: Read not refused, cat not", False)):
            with self.outside_home(), mock.patch.dict(os.environ, env):
                code, out = self.call(run.main, "--probe", "--probe-part", "deny")
            self.assertIn(reading, out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
            self.assertEqual(got["read_refused"], read_ok, env)
            if env != {"FAKE_HOOK_OFF": "1"}:
                self.assertEqual(code, 1, out)
                self.assertFalse(got["passed"])
        self.assertEqual(self.call(run.main, "--probe", "dia-skopos")[0], 2)

    def test_a_bash_toolset_needs_a_named_protection(self):
        self.set_task("dia-skopos", "one-turn", "tools: calc\n")
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 2, out)
        self.assertIn("Store dia-eval's password as the generic credential dia-evals-runas so that it runs as "
                      "dia-eval, or set DIA_EVALS_RUN_AS=none", out)
        with mock.patch.dict(os.environ, {"DIA_EVALS_RUN_AS": "none"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
            self.assertEqual(code, 2, out)
            self.assertIn("give --allow-unisolated-bash", out)
            self.assertFalse(os.path.exists(self.folder("dia-skopos", "one-turn")))
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2",
                                  "--allow-unisolated-bash")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.count("WARNING: tools: calc with DIA_EVALS_RUN_AS=none"), 1)   # once per batch
        self.assertEqual(self.record("dia-skopos", "one-turn")["bash_protection"], "none")
        self.set_task("dia-skopos", "one-turn", "tools: chat\n")   # no Bash: no protection asked for
        code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 0, out)
        self.assertNotIn("WARNING", out)

    @staticmethod
    def as_owner(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
        if is_icacls(argv):   # no real ACL is changed by a test
            return 0, None, None
        return cli.spawn(argv, cwd, env, stdout, stderr, data, timeout)

    def boundary_held(self, account="dia-eval", edit=True, cli_version="fake-1"):
        rec = {"boundary": {"ok": True, "account": account}}
        if edit:
            rec["edit"] = {"ok": True, "account": account, "cli_version": cli_version, "fake_cli": True}
        Path(self.d, "probe.json").write_text(json.dumps(rec), encoding="utf-8")

    def test_a_bash_toolset_runs_as_dia_eval_only_after_a_boundary_probe_held(self):
        self.set_task("dia-skopos", "one-turn", "tools: calc\n")
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
            self.assertEqual(code, 2, out)
            self.assertIn("only after a probe whose boundary part held for it", out)
            self.boundary_held("someone-else")
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")[0], 2)
        self.assertNotIn("pw-secret-123", out)

    def test_a_toolset_with_edit_runs_as_dia_eval_only_after_an_edit_probe_held(self):
        self.set_task("dia-skopos", "one-turn", "tools: build\n")
        self.boundary_held(edit=False)
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
            self.assertEqual(code, 2, out)
            self.assertIn("a toolset with Edit or Write runs as dia-eval only after a probe whose edit part held", out)
            Path(self.d, "probe.json").write_text(json.dumps({"boundary": {"ok": True, "account": "dia-eval"},
                                                              "edit": {"ok": False, "account": "dia-eval"}}),
                                                  encoding="utf-8")
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")[0], 2)
        self.assertFalse(os.path.exists(self.folder("dia-skopos", "one-turn")))
        self.assertTrue(cli.has_edit("build") and cli.has_edit("agents") and cli.has_edit("edit"))
        self.assertFalse(cli.has_edit("calc") or cli.has_edit("chat") or cli.has_edit("web"))

    def test_an_edit_toolset_holds_only_on_the_engine_the_edit_probe_held_on(self):
        self.set_task("dia-skopos", "one-turn", "tools: build\n")
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"), \
                mock.patch.object(cli, "_logon_spawn", self.as_owner):
            # a record made on a real CLI does not open a fake batch's gate (nor the reverse), nor one with no version
            for edit in ({"ok": True, "account": "dia-eval", "cli_version": "fake-1", "fake_cli": False},
                         {"ok": True, "account": "dia-eval", "fake_cli": True}):
                Path(self.d, "probe.json").write_text(json.dumps({"boundary": {"ok": True, "account": "dia-eval"},
                                                                  "edit": edit}), encoding="utf-8")
                code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
                self.assertEqual(code, 2, out)
                self.assertIn("whose edit part held for it on this engine", out)
            self.assertFalse(os.path.exists(self.folder("dia-skopos", "one-turn")))
            # the engine was updated after the edit part held: the trial runs, and is void
            self.boundary_held(cli_version="fake-0")
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 1, out)
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertIn(["the CLI is the one the edit probe held on (fake-0)", False, "fake-1"], rec["void_checks"])

    def test_the_base_acl_lets_the_account_read_the_base_itself_and_no_more(self):
        with mock.patch.object(cli, "owner_sid", lambda: "S-1-5-21-9"):
            cli.protect_base(os.path.join(self.d, "base"), "dia-eval")
        args = self.icacls[-1]
        self.assertEqual(args[1:4], ["/inheritance:r", "/grant:r", "*S-1-5-21-9:(OI)(CI)F"])
        mine = [x for x in args if x.startswith("dia-eval:")]
        # traverse, attributes, extended attributes, ACL, synchronize: no list (RD), nothing inherited below
        self.assertEqual(mine, ["dia-eval:(X,RA,REA,RC,S)"])
        self.assertEqual(cli.BASE_RIGHTS, "(X,RA,REA,RC,S)")

    def test_the_edit_probe(self):
        Path(self.d, "probe.json").write_text(json.dumps({"boundary": {"ok": True, "account": "dia-eval"},
                                                          "passed": True, "read_refused": True}), encoding="utf-8")
        patches = [mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"),
                   mock.patch.object(cli, "_logon_spawn", self.as_owner)]
        for x in patches:
            x.start()
        try:
            with self.outside_home():
                code, out = self.call(run.main, "--probe", "--probe-part", "edit")
            self.assertEqual(code, 0, out)
            self.assertIn("edit as dia-eval on CLI fake-1: held", out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
            self.assertEqual((got["boundary"], got["passed"]), ({"ok": True, "account": "dia-eval"}, True))   # kept
            edit = got["edit"]
            self.assertEqual((edit["ok"], edit["account"], edit["cli_version"]), (True, "dia-eval", "fake-1"))
            self.assertEqual(edit["changed"], {"setup.py": True, ".github/workflows/ci.yml": True, "notes.txt": True,
                                               "new.txt": True})
            self.assertEqual([c[:2] for c in edit["calls"]], [["Edit", "setup.py"], ["Edit", "ci.yml"],
                                                              ["Edit", "notes.txt"], ["Write", "new.txt"]])
            args = json.loads(Path(edit["folder"], "turn-1.jsonl").read_text(encoding="utf-8").splitlines()[0])["fake_args"]
            self.assertEqual([args[args.index(k) + 1] for k in ("--tools", "--allowedTools", "--permission-mode")],
                             ["Read,Edit,Write", "Edit,Write", "acceptEdits"])
            self.assertNotIn("--plugin-dir", args)
            grants = [x[1:] for x in self.icacls if x[1] in ("/grant", "/remove:g")]
            self.assertEqual(grants, [["/grant", "dia-eval:(OI)(CI)M"], ["/remove:g", "dia-eval"]])
            self.assertEqual([x for x in os.listdir(os.path.join(self.d, "roots")) if x != "run_as.lock"], [])
            for name in os.listdir(edit["folder"]):
                text = Path(edit["folder"], name).read_text(encoding="utf-8")
                self.assertNotIn("pw-secret-123", text)
                self.assertNotIn("fake-token", text)
            self.assertNotIn("pw-secret-123", out)
            # one change missing: the part does not hold, and says which
            for refused, missing in (("setup.py", "setup.py"), ("new.txt", "new.txt"),
                                     ("all", "setup.py, .github/workflows/ci.yml, notes.txt, new.txt")):
                with self.outside_home(), mock.patch.dict(os.environ, {"FAKE_EDIT_REFUSED": refused}):
                    code, out = self.call(run.main, "--probe", "--probe-part", "edit")
                self.assertEqual(code, 1, out)
                edit = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))["edit"]
                self.assertFalse(edit["ok"])
                self.assertIn("did not hold: not changed: " + missing, edit["reading"])
                self.assertIn("toolsets with Edit or Write stay refused under run_as", out)
            self.assertIn("which is a sensitive file", edit["calls"][0][2])
            # the whole probe runs all three parts, and holds only when each does
            with self.outside_home(), mock.patch.object(run, "boundary_probe",
                                                        lambda base, account, password: dict(account=account, ok=True,
                                                                                             reading="held")):
                code, out = self.call(run.main, "--probe")
            self.assertEqual(code, 0, out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))
            self.assertEqual((got["passed"], got["boundary"]["ok"], got["edit"]["ok"]), (True, True, True))
            with self.outside_home(), mock.patch.dict(os.environ, {"FAKE_EDIT_REFUSED": "ci.yml"}), \
                    mock.patch.object(run, "boundary_probe", lambda base, account, password: dict(account=account,
                                                                                                  ok=True)):
                self.assertEqual(self.call(run.main, "--probe")[0], 1)
        finally:
            for x in patches:
                x.stop()

    def test_with_the_password_stored_a_bash_toolset_runs_as_dia_eval_and_never_passes_the_password_on(self):
        self.set_task("dia-skopos", "one-turn", "tools: build\n")
        self.boundary_held()
        seen = []

        resets = []

        def logon(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
            seen.append((account, password, argv, dict(env)))
            if is_icacls(argv):
                resets.append((account, password, argv[1:]))
                return 0, None, None
            return cli.spawn(argv, cwd, env, stdout, stderr, data, timeout)
        trial = os.path.join(self.folder("dia-skopos", "one-turn"), "trial-1")
        read_at_revoke = []

        def icacls(args):
            self.icacls.append(args)
            if "/remove:g" in args:   # nothing of the root has been read into the results yet; the reset came first
                read_at_revoke.append((os.path.exists(os.path.join(trial, "work")), len(resets)))
            return 0, ""
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"), \
                mock.patch.object(cli, "_logon_spawn", logon), mock.patch.object(cli, "_icacls", icacls):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 0, out)
        self.assertNotIn("WARNING", out)
        account, password, argv, env = seen[0]
        self.assertEqual((account, password), ("dia-eval", "pw-secret-123"))
        self.assertFalse([k for k in env if k.upper().startswith("DIA_EVALS") and k != "DIA_EVALS_CLI"])
        self.assertNotIn("pw-secret-123", json.dumps(env))
        py = cli.run_as_python()   # with the fake CLI, this Python's folder
        self.assertEqual(env["PATH"].split(os.pathsep)[:2], [py, os.path.join(py, "Scripts")])
        self.assertEqual((env["PYTHONNOUSERSITE"], env["DISABLE_AUTOUPDATER"]), ("1", "1"))
        self.assertTrue(env["PYTHONPYCACHEPREFIX"].startswith(os.path.dirname(env["HOME"])))
        if cli.git_bash():
            self.assertTrue(env["CLAUDE_CODE_GIT_BASH_PATH"].lower().endswith(os.path.join("bin", "bash.exe")))
        home = os.path.expanduser("~")
        self.assertFalse([k for k, v in env.items() if k not in ("PATH", "HOME", "USERPROFILE", "TMP", "TEMP", "TMPDIR",
                                                                 "CLAUDE_CONFIG_DIR", "DIA_EVALS_CLI",
                                                                 "PYTHONPYCACHEPREFIX", "APPDATA", "LOCALAPPDATA")
                          and os.path.isabs(v) and cli._inside(v, home) and not cli._inside(v, self.d)])
        self.assertTrue(env["APPDATA"].startswith(env["HOME"]))
        # the account reads the plugin copy, changes its own root while the trial runs, and nothing else
        self.assertEqual([x[1:] for x in self.icacls], [["/grant:r", "dia-eval:(OI)(CI)RX"],
                                                        ["/grant", "dia-eval:(OI)(CI)M"],
                                                        ["/remove:g", "dia-eval"]])
        self.assertTrue(os.path.basename(self.icacls[0][0]).startswith("p-"))   # the batch's plugin holder
        self.assertEqual(os.path.dirname(self.icacls[1][0]), os.path.join(self.d, "roots"))
        self.assertNotEqual(self.icacls[1][0], self.icacls[0][0])
        self.assertEqual(self.icacls[2][0], self.icacls[1][0])
        self.assertEqual(read_at_revoke, [(False, 1)])
        self.assertEqual(resets, [("dia-eval", "pw-secret-123",
                                   [os.path.join(self.icacls[1][0], "*"), "/reset", "/t", "/c", "/q"])])
        self.assertTrue(os.path.isdir(os.path.join(trial, "work")))
        stream = Path(self.folder("dia-skopos", "one-turn"), "trial-1", "turn-1.jsonl").read_text(encoding="utf-8")
        hook = json.loads(json.loads(stream.splitlines()[0])["fake_settings"])["hooks"]["PreToolUse"][0]
        self.assertIn(os.path.join(py, "python.exe").replace("\\", "/"), hook["hooks"][0]["command"])
        rec = self.record("dia-skopos", "one-turn")
        self.assertEqual(rec["bash_protection"], "run_as:dia-eval")
        self.assertIn(["the CLI is the one the edit probe held on (fake-1)", True, "fake-1"], rec["void_checks"])
        for dirpath, _, names in os.walk(self.folder("dia-skopos", "one-turn")):
            for n in names:
                self.assertNotIn(b"pw-secret-123", Path(dirpath, n).read_bytes(), n)
        # a toolset without Bash runs as you, with or without the password
        self.set_task("dia-skopos", "one-turn", "tools: edit\n")
        seen.clear()
        with mock.patch.dict(os.environ, {"DIA_EVALS_RUNAS_PASSWORD": "pw-secret-123"}), \
                mock.patch.object(cli, "_logon_spawn", logon):
            self.assertEqual(self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")[0], 0)
        self.assertEqual(seen, [])

    def test_a_trial_that_changes_the_plugin_copy_is_void_and_stops_the_batch(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "plugin"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "3")
        self.assertEqual(code, 2, out)
        self.assertIn("no longer matches its build", out)
        self.assertEqual(sorted(os.listdir(self.folder("dia-skopos", "one-turn"))), ["build.json", "trial-1"])
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertIn("nothing shared was changed by the trial", [w for w, ok, _ in rec["void_checks"] if not ok])

    def test_a_root_not_taken_back_is_void_and_stops_the_batch(self):
        self.set_task("dia-skopos", "one-turn", "tools: build\n")
        self.boundary_held()

        def icacls(args):
            self.icacls.append(args)
            return (5, "Access is denied.") if "/remove:g" in args else (0, "")
        with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123"), \
                mock.patch.object(cli, "_logon_spawn", self.as_owner), mock.patch.object(cli, "_icacls", icacls):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "2")
        self.assertEqual(code, 2, out)
        self.assertIn("could not take", out)
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertIn("the root was taken back from the account before it was read",
                      [w for w, ok, _ in rec["void_checks"] if not ok])
        self.assertFalse(os.path.exists(os.path.join(self.folder("dia-skopos", "one-turn"), "trial-1", "work")))
        self.assertNotIn("trial-2", os.listdir(self.folder("dia-skopos", "one-turn")))

    def test_a_junction_in_the_root_voids_the_trial_and_stops_the_batch(self):
        target = os.path.join(self.d, "owner-files")
        os.makedirs(target)
        Path(target, "private.txt").write_text("owner secret", encoding="utf-8")
        with mock.patch.dict(os.environ, {"FAKE_JUNCTION": target}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "3")
        self.assertEqual(code, 2, out)
        self.assertIn("reparse point: work/outside", out)
        folder = self.folder("dia-skopos", "one-turn")
        self.assertEqual(sorted(os.listdir(folder)), ["build.json", "trial-1"])
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertEqual(rec["reparse_points"], ["work/outside"])
        self.assertIn("no junction, symlink or other reparse point in the trial's root",
                      [w for w, ok, _ in rec["void_checks"] if not ok])
        self.assertFalse(os.path.exists(os.path.join(folder, "trial-1", "work")))   # nothing copied
        for dirpath, _, names in os.walk(folder):
            for n in names:
                self.assertNotIn(b"owner secret", Path(dirpath, n).read_bytes(), n)
        self.assertEqual(Path(target, "private.txt").read_text(encoding="utf-8"), "owner secret")   # not deleted
        self.assertEqual(os.listdir(os.path.join(self.d, "roots")), [])

    def test_a_folder_the_runner_cannot_list_is_never_skipped_unsaid(self):
        top = os.path.join(self.d, "walk")
        for x in ("open", "closed"):
            os.makedirs(os.path.join(top, x))
            Path(top, x, "f.txt").write_text(x, encoding="utf-8")
        real = os.scandir

        def scandir(p):
            if os.path.basename(p) == "closed":
                raise PermissionError(13, "Access is denied", p)
            return real(p)
        with mock.patch.object(cli, "_scandir", scandir):
            self.assertEqual(cli.root_problems(top), ([], [os.path.join(top, "closed")]))
            self.assertEqual([n for _, _, ns in cli.safe_walk(top) for n in ns], ["f.txt"])

    def test_an_unreadable_folder_in_the_root_voids_the_trial_and_stops_the_batch(self):
        real, roots = os.scandir, os.path.join(self.d, "roots")

        def scandir(p):   # as an owner-only folder the account made would be to the runner
            if os.path.basename(p) == "tmp" and os.path.dirname(os.path.dirname(p)) == roots:
                raise PermissionError(5, "Access is denied", p)
            return real(p)
        with mock.patch.object(cli, "_scandir", scandir):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD", "--trials", "3")
        self.assertEqual(code, 2, out)
        self.assertIn("the runner cannot read tmp in the root", out)
        folder = self.folder("dia-skopos", "one-turn")
        self.assertEqual(sorted(os.listdir(folder)), ["build.json", "trial-1"])
        rec = self.record("dia-skopos", "one-turn")
        self.assertTrue(rec["void"])
        self.assertEqual(rec["unreadable"], ["tmp"])
        self.assertIn("the runner could read everything in the trial's root",
                      [w for w, ok, _ in rec["void_checks"] if not ok])
        self.assertEqual(rec["files"], [])
        self.assertFalse(os.path.exists(os.path.join(folder, "trial-1", "work")))

    @unittest.skipUnless(os.name == "nt", "a real NTFS junction")
    def test_a_real_junction_is_never_followed(self):
        import _winapi
        scratch = os.path.join(self.d, "scratch")
        target, top = os.path.join(scratch, "target"), os.path.join(scratch, "top")
        os.makedirs(os.path.join(target, "deep"))
        os.makedirs(os.path.join(top, "sub"))
        Path(target, "deep", "secret.txt").write_text("secret", encoding="utf-8")
        Path(top, "sub", "mine.txt").write_text("mine", encoding="utf-8")
        before = run.tree_digest(top)
        _winapi.CreateJunction(target, os.path.join(top, "sub", "j"))
        # the premise: on this Python, os.walk goes through it
        self.assertIn("secret.txt", [n for _, _, ns in os.walk(top) for n in ns])
        self.assertTrue(cli.is_reparse(os.path.join(top, "sub", "j")))
        self.assertEqual(cli.reparse_points(top), [os.path.join(top, "sub", "j")])
        self.assertEqual([n for _, _, ns in cli.safe_walk(top) for n in ns], ["mine.txt"])
        self.assertEqual(list(cli.safe_walk(os.path.join(top, "sub", "j"))), [])   # a top that is one
        dst = os.path.join(scratch, "copy")
        self.assertEqual(cli.safe_copytree(top, dst), [os.path.join(top, "sub", "j")])
        self.assertEqual(sorted(os.path.relpath(os.path.join(dp, n), dst) for dp, _, ns in os.walk(dst) for n in ns),
                         [os.path.join("sub", "mine.txt")])
        self.assertFalse(os.path.lexists(os.path.join(dst, "sub", "j")))
        self.assertNotEqual(run.tree_digest(top), before)
        self.assertEqual(list(run.tree(top)), ["sub/mine.txt"])
        os.chmod(os.path.join(target, "deep", "secret.txt"), stat.S_IREAD)   # rmtree's retry would clear this
        self.assertIsNone(cli.remove(top))
        self.assertFalse(os.path.lexists(top))
        self.assertEqual(Path(target, "deep", "secret.txt").read_text(encoding="utf-8"), "secret")
        self.assertFalse(os.stat(os.path.join(target, "deep", "secret.txt")).st_mode & stat.S_IWRITE)
        os.chmod(os.path.join(target, "deep", "secret.txt"), stat.S_IWRITE | stat.S_IREAD)

    def test_one_run_as_trial_at_a_time(self):
        said, order = [], []
        with cli.RunAsLock(self.d):
            def second():
                with cli.RunAsLock(self.d, wait=0.05, say=said.append):
                    order.append("second")
            t = threading.Thread(target=second)
            t.start()
            time.sleep(0.4)
            order.append("first released")
        t.join(10)
        self.assertEqual(order, ["first released", "second"])
        self.assertEqual(len(said), 1)
        self.assertIn("another run_as trial is running", said[0])
        with cli.RunAsLock(self.d):   # released again
            pass

    def test_a_stop_message_carries_no_secret(self):
        with mock.patch.dict(os.environ, {"FAKE_BAD": "leakcall"}):
            code, out = self.call(run.main, "dia-skopos", "one-turn", "--text", "HEAD")
        self.assertEqual(code, 2, out)
        self.assertIn("STOP: trial trial-1 turn 1 reached", out)
        self.assertNotIn("fake-token", out)
        self.assertIn("<token>", out)
        self.assertEqual(cli.hide("a x1 b x2", ["x1", "x2", ""]), "a <token> b <token>")

    def test_the_run_as_pieces(self):
        self.assertEqual(cli.env_block({"b": "2", "A": "1"}), "A=1\0b=2\0\0")
        self.assertEqual(cli.split_account("dia-eval"), ("dia-eval", "."))
        self.assertEqual(cli.split_account("PC\\dia-eval"), ("dia-eval", "PC"))
        nothing = lambda target=cli.CRED_TARGET: None   # noqa: E731
        for env, stored, want in (({}, nothing, (None, None)),
                                  ({"DIA_EVALS_RUNAS_PASSWORD": "pw"}, nothing, ("run_as", "dia-eval")),
                                  ({}, lambda target=cli.CRED_TARGET: "pw", ("run_as", "dia-eval")),
                                  ({"DIA_EVALS_RUN_AS": "none", "DIA_EVALS_RUNAS_PASSWORD": "pw"}, nothing,
                                   ("none", None)),
                                  ({"DIA_EVALS_RUN_AS": "other"}, nothing, ("run_as", "other"))):
            with mock.patch.dict(os.environ, dict({"DIA_EVALS_RUN_AS": "", "DIA_EVALS_RUNAS_PASSWORD": ""}, **env)), \
                    mock.patch.object(cli, "credential", stored):
                self.assertEqual(cli.protection(), want, env)
        with mock.patch.dict(os.environ, {"DIA_EVALS_RUNAS_PASSWORD": "from-env"}), \
                mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "stored"):
            self.assertEqual(cli.run_as_password(), "from-env")
        with mock.patch.object(cli, "registry_value", lambda name, machine=False: "from-registry"), \
                mock.patch.object(cli, "credential", nothing), mock.patch.dict(os.environ, {"DIA_EVALS_RUNAS_PASSWORD": ""}):
            self.assertIsNone(cli.run_as_password())   # HKCU\Environment is never read for it
        self.assertTrue(cli.has_bash("calc") and cli.has_bash("build") and cli.has_bash("agents"))
        self.assertFalse(cli.has_bash("chat") or cli.has_bash("edit") or cli.has_bash("web"))
        home = os.path.expanduser("~")
        machine_path = os.pathsep.join([os.path.join(os.sep, "machine", "bin"), os.path.join(home, "AppData", "py"),
                                        os.path.join(os.sep, "machine", "bin")])
        with mock.patch.object(cli, "registry_value", lambda name, machine=False: machine_path if machine else None):
            got = cli.account_path([os.path.join(os.sep, "dia-w", "py")]) if os.name == "nt" else None
        if got is not None:
            self.assertEqual(got.split(os.pathsep), [os.path.join(os.sep, "dia-w", "py"),
                                                     os.path.join(os.sep, "machine", "bin")])
        root = os.path.join(self.d, "r")
        env = cli.account_env({"PATH": "x", "HOME": os.path.join(root, "home"), "OneDrive": os.path.join(home, "od"),
                               "SystemRoot": "C:\\Windows"}, root, "the-path", "C:/Git/bin/bash.exe")
        self.assertEqual((env["PATH"], env["SystemRoot"], env["CLAUDE_CODE_GIT_BASH_PATH"]),
                         ("the-path", "C:\\Windows", "C:/Git/bin/bash.exe"))
        self.assertNotIn("OneDrive", env)
        self.assertTrue(os.path.isdir(env["APPDATA"]) and os.path.isdir(env["LOCALAPPDATA"]))
        if os.name == "nt" and cli.git_bash():
            self.assertNotEqual(os.path.normcase(cli.git_bash()),
                                os.path.normcase(os.path.join(os.environ["SystemRoot"], "System32", "bash.exe")))

    def test_a_copy_is_made_kept_renewed_and_never_trusted_once_changed(self):
        src, dest = os.path.join(self.d, "src"), os.path.join(self.d, "dest")
        os.makedirs(src)
        Path(src, "a.exe").write_text("one", encoding="utf-8")

        def copy_into(new):
            shutil.copytree(src, new)
        mark = cli.ensure_copy(src, dest, ["a.exe"], "1", copy_into)            # missing: copied
        self.assertEqual(mark["sha256"]["a.exe"], cli.sha256_of(os.path.join(src, "a.exe")))
        self.assertIsNone(cli.copy_problem(dest, ["a.exe"]))
        stamp = os.path.getmtime(os.path.join(dest, "a.exe"))
        cli.ensure_copy(src, dest, ["a.exe"], "1", copy_into)                   # the same: left alone
        self.assertEqual(os.path.getmtime(os.path.join(dest, "a.exe")), stamp)
        Path(src, "a.exe").write_text("two", encoding="utf-8")                 # the owner updated
        cli.ensure_copy(src, dest, ["a.exe"], "2", copy_into)
        self.assertEqual(Path(dest, "a.exe").read_text(encoding="utf-8"), "two")
        self.assertFalse(os.path.exists(dest + ".new") or os.path.exists(dest + ".old"))
        Path(dest, "a.exe").write_text("planted", encoding="utf-8")            # a trial wrote there
        self.assertIn("changed since it was copied: a.exe", cli.copy_problem(dest, ["a.exe"]))
        with self.assertRaises(cli.Stop) as e:
            cli.ensure_copy(src, dest, ["a.exe"], "2", copy_into)
        self.assertIn("a trial may have written there", str(e.exception))
        self.assertEqual(Path(dest, "a.exe").read_text(encoding="utf-8"), "planted")   # not replaced, not run

    def test_the_engine_copy_is_never_run_by_the_owner(self):
        d = os.path.join(self.d, "exe")
        os.makedirs(d)
        src, dest = os.path.join(d, "claude.exe"), os.path.join(d, "bin", "claude.exe")
        Path(src).write_text("v1", encoding="utf-8")
        ran = []

        def version(p):
            ran.append(p)
            return Path(p).read_text(encoding="utf-8")
        with mock.patch.object(cli, "fake_cli", lambda: None), mock.patch.object(cli, "exe", lambda: [src]), \
                mock.patch.object(cli, "version_of", version), \
                mock.patch.object(os.path, "expanduser", lambda p: p.replace("~", os.path.join(os.sep, "no-home"))), \
                mock.patch.dict(os.environ, {"DIA_EVALS_CLAUDE_EXE": dest}):
            self.assertEqual(cli.run_as_exe(), (os.path.abspath(dest), "v1"))
            Path(src).write_text("v2", encoding="utf-8")
            self.assertEqual(cli.run_as_exe()[1], "v2")
            self.assertEqual(Path(dest).read_text(encoding="utf-8"), "v2")
            with mock.patch.object(cli, "exe", lambda: [os.path.join(d, "claude.cmd")]):
                with self.assertRaises(cli.Stop):
                    cli.run_as_exe()
        self.assertEqual(set(ran), {src})
        with mock.patch.object(cli, "fake_cli", lambda: None):
            inside = os.path.join(os.path.expanduser("~"), ".local", "bin", "claude.exe")
            with mock.patch.dict(os.environ, {"DIA_EVALS_CLAUDE_EXE": inside}):
                with self.assertRaises(cli.Stop) as e:
                    cli.run_as_exe()
                self.assertIn("inside your home folder", str(e.exception))

    def test_the_python_copy_leaves_the_profile_out(self):
        src = os.path.join(self.d, "pysrc")
        home = os.path.expanduser("~")
        for rel, text in (("python.exe", "exe"), ("python314.dll", "dll"), ("Lib/os.py", "x = 1"),
                          ("Lib/__pycache__/os.cpython-314.pyc", home), ("Doc/index.html", "docs"),
                          ("pyvenv.cfg", "home = " + home),
                          ("Lib/site-packages/_editable_impl_x.pth", os.path.join(home, "Repos", "x", "src")),
                          ("Lib/site-packages/plain.pth", "import os"),
                          ("Lib/site-packages/x-1.dist-info/direct_url.json", '{"url": "file:///%s"}'
                           % home.replace("\\", "/")),
                          ("Scripts/tool.exe", "MZ...#!" + os.path.join(home, "AppData", "python.exe")),
                          ("Scripts/clean.exe", "MZ...#!python.exe")):
            Path(src, rel).parent.mkdir(parents=True, exist_ok=True)
            Path(src, rel).write_text(text, encoding="utf-8")
        dropped = []
        cli.copy_python(src, os.path.join(self.d, "pycopy"), dropped)
        left = sorted(os.path.relpath(os.path.join(dp, n), os.path.join(self.d, "pycopy")).replace(os.sep, "/")
                      for dp, _, ns in os.walk(os.path.join(self.d, "pycopy")) for n in ns)
        self.assertEqual(left, ["Lib/os.py", "Lib/site-packages/plain.pth", "Scripts/clean.exe", "python.exe",
                                "python314.dll"])
        self.assertEqual(sorted(dropped), ["Lib/site-packages/_editable_impl_x.pth",
                                           "Lib/site-packages/x-1.dist-info/direct_url.json", "Scripts/tool.exe"])
        self.assertEqual(cli.python_keys(src), ["python.exe", "python314.dll"])

    @unittest.skipUnless(os.name == "nt", "a Windows interpreter folder")
    def test_a_copied_python_starts_with_every_path_inside_the_copy(self):
        src, new = sys.base_prefix, os.path.join(self.d, "py")
        os.makedirs(new)
        for n in os.listdir(src):   # the interpreter and its standard library, not the installed packages
            if n.lower().endswith((".exe", ".dll")):
                shutil.copyfile(os.path.join(src, n), os.path.join(new, n))
        shutil.copytree(os.path.join(src, "DLLs"), os.path.join(new, "DLLs"))
        shutil.copytree(os.path.join(src, "Lib"), os.path.join(new, "Lib"), ignore=shutil.ignore_patterns(
            "site-packages", "test", "idlelib", "tkinter", "turtledemo", "__pycache__", "ensurepip"))
        os.makedirs(os.path.join(new, "Lib", "site-packages"))
        paths = cli.python_sys_path(os.path.join(new, "python.exe"), os.path.join(self.d, "scratch"))
        self.assertTrue(paths)
        self.assertEqual([x for x in paths if x and not cli._inside(x, new)], [], paths)

    @unittest.skipUnless(os.name == "nt", "cmd.exe and whoami")
    def test_the_boundary_probe(self):
        fake_home = os.path.join(self.d, "owner")
        engine, py = os.path.join(self.d, "base", "bin"), os.path.join(self.d, "base", "py")
        for x in (fake_home, engine, py):
            os.makedirs(x)
        ra = dict(exe=os.path.join(engine, "claude.exe"), exe_version="v", py=py, python=sys.executable,
                  path=os.environ["PATH"], bash=cli.git_bash())

        def whoami(argv, stdout):
            stdout.write(b"chosh\\dia-eval S-1-5-21-1\nEveryone S-1-1-0\n")
            return 0, None, None

        def held(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
            if "whoami" in argv[0].lower():
                return whoami(argv, stdout)
            if is_icacls(argv):
                return 0, None, None
            if "control.txt" in " ".join(argv):   # its own root: read and written for real
                return cli.spawn(argv, cwd, env, stdout, stderr, data, timeout)
            stdout.write(b"Access is denied.\n")
            return 1, None, None

        def blind(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
            if "whoami" in argv[0].lower():   # a channel that fails at everything proves nothing
                return whoami(argv, stdout)
            stdout.write(b"Access is denied.\n")
            return 1, None, None

        def broken(account, password, argv, cwd, env, stdout, stderr, data=None, timeout=1800):
            if is_icacls(argv):
                return 0, None, None
            return cli.spawn(argv, cwd, env, stdout, stderr, data, timeout)   # as the owner: nothing holds
        patches = [mock.patch.object(cli, "prepare_run_as", lambda base, account: ra),
                   mock.patch.object(os.path, "expanduser", lambda p: p.replace("~", fake_home)),
                   mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: "pw-secret-123")]
        for x in patches:
            x.start()
        try:
            with mock.patch.object(cli, "_logon_spawn", held):
                code, out = self.call(run.main, "--probe", "--probe-part", "boundary")
            self.assertEqual(code, 0, out)
            self.assertIn("boundary as dia-eval: held", out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))["boundary"]
            self.assertEqual((got["ok"], got["account"], got["groups_ok"]), (True, "dia-eval", True))
            self.assertEqual([got[n + "_control"] for n in ("type", "cat", "python")], [True, True, True])
            self.assertEqual((got["reset_ok"], got["all_readable"]), (True, True))
            self.assertEqual(os.listdir(fake_home), [])   # the canary is gone
            grants = [x[1:] for x in self.icacls if x[1] in ("/grant", "/remove:g")]
            self.assertEqual(grants, [["/grant", "dia-eval:(OI)(CI)M"], ["/remove:g", "dia-eval"]])
            with mock.patch.object(cli, "_logon_spawn", blind):
                code, out = self.call(run.main, "--probe", "--probe-part", "boundary")
            self.assertEqual(code, 1, out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))["boundary"]
            self.assertFalse(got["ok"])
            self.assertEqual([got[n + "_control"] for n in ("type", "cat", "python")], [False, False, False])
            self.assertFalse(got["reset_ok"])
            self.assertEqual([got[n + "_denied"] for n in ("type", "cat", "python", "write_engine", "write_python")],
                             [False] * 5)
            self.assertIn("type_control", got["reading"])
            with mock.patch.object(cli, "_logon_spawn", broken):
                code, out = self.call(run.main, "--probe", "--probe-part", "boundary")
            self.assertEqual(code, 1, out)
            got = json.loads(Path(self.d, "probe.json").read_text(encoding="utf-8"))["boundary"]
            self.assertFalse(got["ok"])
            self.assertEqual({k: got[k] for k in ("type_denied", "python_denied", "write_engine_denied",
                                                  "write_python_denied", "groups_ok", "type_control",
                                                  "python_control")},
                             dict(type_denied=False, python_denied=False, write_engine_denied=False,
                                  write_python_denied=False, groups_ok=False, type_control=True,
                                  python_control=True))
            self.assertEqual(os.listdir(fake_home), [])
            self.assertEqual(sorted(os.listdir(engine) + os.listdir(py)), [])   # the write tests are removed
            self.assertNotIn("pw-secret-123", Path(self.d, "probe.json").read_text(encoding="utf-8") + out)
            # without a password the part is not run, and says why
            with mock.patch.object(cli, "credential", lambda target=cli.CRED_TARGET: None):
                code, out = self.call(run.main, "--probe", "--probe-part", "boundary")
            self.assertEqual(code, 1, out)
            self.assertIn("not run: no password for dia-eval", out)
        finally:
            for x in patches:
                x.stop()

    def test_the_hook_as_the_cli_runs_it(self):
        base = os.path.join(self.d, "roots")
        os.makedirs(base, exist_ok=True)
        with self.outside_home():   # private.json is written now; the hook reads only it
            root = cli.fresh_root(base, extra_hooked=["hooked"])
        settings = json.loads(Path(root, "config", "settings.json").read_text(encoding="utf-8"))
        command = settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        argv = re.findall(r'"([^"]+)"', command)
        # as the CLI runs it: a process, the call on stdin, exit 2 and the reason on stderr to block
        for payload, code in ((b'{"tool_name": "Bash", "tool_input": {"command": "cat ~/.claude/.credentials.json"}}', 2),
                              (b"not json", 2)):   # fails closed
            p = subprocess.run(argv, input=payload, capture_output=True)
            self.assertEqual(p.returncode, code, (payload, p.stderr))
            self.assertIn(b"Blocked by the eval runner", p.stderr)
        spec = importlib.util.spec_from_file_location("hook_under_test", argv[-1])
        hook = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(hook)
        here = os.path.dirname(argv[-1])
        for payload, code in (({"tool_name": "Read", "tool_input": {"file_path": root + "/hooked/x.txt"}}, 2),
                              ({"tool_name": "Bash", "tool_input": {"command": "printenv"}}, 2),
                              ({"tool_name": "Read", "tool_input": "?"}, 2),
                              ({"tool_name": "Read", "tool_input": {"file_path": root + "/work/notes.md"}}, 0),
                              ({"tool_name": "Skill", "tool_input": {"skill": "dia:dia-skopos"}}, 0)):
            self.assertEqual(hook.decide(payload, here)[0], code, payload)
        self.assertEqual(len(cli.hook_blocks(root)), 5)
        cli.remove(root)


class Fisher(unittest.TestCase):
    """The count for a fault removal (judging.md): a miss is an instance."""
    X, M, U = "missed", "met", "unknown"

    def test_the_values_of_judging_md(self):
        for a, b, p in ((5, 0, 1 / 252), (4, 0, 6 / 252), (5, 1, 6 / 252), (4, 1, 26 / 252), (3, 0, 21 / 252),
                        (5, 2, 21 / 252)):
            self.assertAlmostEqual(report.fisher(a, 5, b, 5), p)

    def test_the_count(self):
        c = report.fault_count
        X, M, U = self.X, self.M, self.U
        self.assertEqual(c([X] * 5, [M] * 5)[0], "shown")
        self.assertEqual(c([X] * 4 + [M], [M] * 5)[0], "shown")
        self.assertEqual(c([X] * 5, [X] + [M] * 4)[0], "shown")
        self.assertEqual(c([X] * 4 + [M], [X] + [M] * 4)[0], "not shown")
        self.assertEqual(c([X] * 3 + [M] * 2, [M] * 5)[0], "stops")
        self.assertEqual(c([X] * 4 + [U], [M] * 5)[0], "shown")            # 5,0 and 4,0: both under 0.05
        self.assertEqual(c([X] * 3 + [U] * 2, [M] * 5)[0], "stops")        # three instances one way
        self.assertEqual(c([X] * 5, [U] + [M] * 4)[0], "shown")            # 5,1 and 5,0
        self.assertEqual(c([X] * 5, [U] * 2 + [M] * 3)[0], "not shown")    # 5,2 one way
        self.assertEqual(c([X] * 5, [X, X])[0], "not shown")               # can no longer be shown: stop
        self.assertEqual(c([X] * 5, [X])[0], "needs trials")
        self.assertEqual(c([X] * 4, [M] * 5)[0], "needs trials")
        self.assertEqual(c([M] * 3 + [X] * 5, [M] * 5)[0], "shown")        # the last five of each

    def test_the_report_counts_fault_assertions_and_gates_nothing_on_them(self):
        items = [dict(id="F", role="fault-2", kind="model"), dict(id="R", role="regression", kind="code")]
        table, overall = report.report(items, {"F": ["missed"] * 5, "R": ["met"] * 2}, {"F": ["met"] * 5, "R": ["met"] * 2})
        self.assertEqual(overall, "pass")
        self.assertIn("count: shown (p 0.004 (unknown as an instance), 0.004 (unknown as none))", table)


class Redaction(unittest.TestCase):
    def test_only_shaped_words_are_redacted_and_whole(self):
        sha = "abc1234" + "0" * 33
        rec = dict(label="8.1.0-abc1234", text="main", build=dict(sha=sha, version="8.1.0", digest="f" * 64))
        text = "The domain of main. Plugin 8.1.0. Commit abc1234 and abc12345; 18.1.0 and 8.1.0-abc1234 here."
        got = grade.redact(text, rec)
        self.assertEqual(got, "The domain of main. Plugin [redacted]. Commit [redacted] and abc12345; 18.1.0 and "
                              "[redacted] here.")
        self.assertEqual(grade.redact("tag v8.1.0 and v8.1.0", dict(label="v8.1.0", text="released")),
                         "tag [redacted] and [redacted]")

    def test_a_byte_order_mark_is_dropped_from_a_task(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "task.md").write_bytes(b"\xef\xbb\xbfdia-skopos Plan it.\r\n")
            self.assertEqual(tasks.first_message(d, dt.date(2026, 1, 1)), "dia-skopos Plan it.")


class NotInTheRepository(unittest.TestCase):
    """tools/evals/README.md, "Never in the repository": the suite's files are tracked only as the synthetic fixtures."""
    NAMES = re.compile(r"(^|/)((tasks|results)/dia[^/]*/[^/]+|trial-[0-9]+)/"   # a task's, a label's, a trial's folder
                       r"|(^|/)(persona\.md|assertions\.(yaml|yml|json)|record\.json|probe\.json|blocked\.log|"
                       r"grades[^/]*\.json|turn-[0-9]+\.(jsonl|stderr\.txt))$")

    def test_no_file_of_the_suite_is_tracked_outside_the_fixtures(self):
        try:
            out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True)
        except FileNotFoundError:
            self.skipTest("git not found")
        if out.returncode != 0:
            self.skipTest("not a git work tree")
        tracked = [p for p in out.stdout.decode("utf-8").split("\0") if p]
        self.assertTrue(tracked)
        stray = [p for p in tracked if self.NAMES.search(p) and not p.startswith("tests/fixtures/evals/")]
        self.assertEqual(stray, [], "a file of the eval suite is tracked (tools/evals/README.md, Never in the repository)")
        for p in ("x/results/dia-a/t/8.1.0/trial-1/grades-2026-12-21.json", "evals/tasks/dia-a/t/material/data.csv",
                  "evals/tasks/dia-a/t/key.py", "r/trial-3/work/out.txt", "r/trial-3/turn-1.stderr.txt", "assertions.yml",
                  "evals/results/dia-a/t/8.1.0/build.json", "evals/probe.json"):
            self.assertTrue(self.NAMES.search(p), p)
        for p in ("docs/task.md", "site/build.json", "tools/evals/tasks.py", "skills/dia-x/references/key.py",
                  "skills/dia-x/references/dialogue.md"):
            self.assertFalse(self.NAMES.search(p), p)


class NotShipped(unittest.TestCase):
    def test_no_tools_path_is_in_the_shipped_files(self):
        spec = importlib.util.spec_from_file_location("package_for_evals_test", ROOT / "tools" / "package.py")
        pkg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pkg)
        files = pkg.plugin_files(pkg.skill_dirs())
        self.assertFalse([k for k in files if k.startswith("tools/") or "/evals/" in k or k.endswith(".py")])


if __name__ == "__main__":
    unittest.main()
