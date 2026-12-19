"""Offline tests of tools/evals/: synthetic tasks under tests/fixtures/evals/ and a fake CLI. No network, no model."""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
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
MODEL = "claude-opus-5-5"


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
            self.assertEqual(sorted(os.listdir(root)), ["config", "home", "tmp", "work"])
            self.assertEqual(os.listdir(os.path.join(root, "config")), ["settings.json"])
            with open(os.path.join(root, "config", "settings.json"), encoding="utf-8") as f:
                self.assertEqual(json.load(f), {"syncClaudeAiSkills": False, "syncClaudeAiPlugins": False})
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

    def test_the_engine_command(self):
        cmd = cli.engine_cmd("dia-skopos x", "/p/dia", "build")
        for a, b in (("--model", MODEL), ("--effort", "high"), ("--output-format", "stream-json"),
                     ("--plugin-dir", "/p/dia"), ("--permission-mode", "acceptEdits")):
            self.assertEqual(cmd[cmd.index(a) + 1], b)
        self.assertIn("--verbose", cmd)
        self.assertNotIn("--add-dir", cmd)
        self.assertNotIn("--resume", cmd)
        cmd = cli.engine_cmd("more", "/p/dia", "chat", session="s1", add_dir=True)
        self.assertEqual(cmd[cmd.index("--resume") + 1], "s1")
        self.assertEqual(cmd[cmd.index("--add-dir") + 1], "/p/dia")
        self.assertNotIn("--plugin-dir", cli.engine_cmd("x", None, "chat"))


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
            "every init names claude-opus-5-5": [init(model="claude-fable-5-2")] + GOOD[1:],
            "no other skill called": GOOD[:-1] + [skill_call("simplify"), result()],
        }
        for check, events in cases.items():
            mark = "not in these events" if check == "the skill's text is in the events" else None
            self.assertIn(check, self.failed([turn_of(events)], mark=mark), check)

    def test_a_later_turn_spoils_the_run(self):
        later = [init(model="claude-fable-5-2"), result()]
        self.assertEqual(self.failed([turn_of(GOOD), turn_of(later)]), ["every init names claude-opus-5-5"])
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
        for t in ("dia-skopos/one-turn", "dia-quaestio/dialogue"):
            self.assertTrue(tasks.assertions(str(FIXTURES / "tasks" / t)))


def make_trial(d, replies, first="dia-skopos Plan the launch of the community site by Friday", results=(),
               files=(), calls=(), skill="dia-skopos"):
    events = [init()] + [{"type": "assistant", "parent_tool_use_id": None, "message": {"content": [
        {"type": "tool_use", "id": "c%d" % i, "name": n, "input": inp}]}} for i, (n, inp) in enumerate(calls)]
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
        self.assertEqual(grade.parse_answer("no json", ["M1"])["M1"]["verdict"], "unknown")


class Gate(unittest.TestCase):
    M, X, U = "met", "missed", "unknown"

    def test_the_flag_before_the_rerun(self):
        g = report.gate
        self.assertEqual(g([self.M, self.M], [self.M, self.X]), "flag")
        self.assertEqual(g([self.M, self.M], [self.M, self.M]), "pass")
        self.assertEqual(g([self.M, self.X], [self.X, self.X]), "pass")    # the released text did not meet it every time
        self.assertEqual(g([self.M, self.U], [self.X, self.X]), "pass")
        self.assertEqual(g([self.M, self.M], [self.U, self.M]), "pass")    # unknown is not a miss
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


class DryRun(unittest.TestCase):
    """run.py, grade.py and report.py end to end against the fake CLI."""

    def setUp(self):
        self.d = tempfile.mkdtemp()
        shutil.copytree(FIXTURES / "tasks", os.path.join(self.d, "tasks"))
        self.env = mock.patch.dict(os.environ, {"DIA_EVALS": self.d, "DIA_EVALS_CLI": FAKE,
                                                "DIA_EVALS_ROOT": os.path.join(self.d, "roots")})
        self.env.start()
        for k in ("FAKE_BAD", "FAKE_USER_TURNS", "FAKE_WRITE", "FAKE_GRADER_VERDICT"):
            os.environ.pop(k, None)
        self.head = run.git("rev-parse", "HEAD")
        self.label = run.label_of(self.head, run.resolve("HEAD")[1], json.loads(
            run.git("show", "HEAD:plugin-manifest.json"))["version"])

    def tearDown(self):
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
            self.assertEqual((rec["model"], rec["effort"], rec["build"]["version"]), (MODEL, "high", build["version"]))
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
        self.assertEqual(json.loads(first["fake_settings"]), cli.NO_SYNC)
        self.assertEqual(first["fake_token"], "fake-token")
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
                         ["every init names claude-opus-5-5", "no @synced plugin"])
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
        self.assertEqual(rec["user_effort"], "low")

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

    def test_the_build_is_the_shipped_plugin_of_the_revision(self):
        with tempfile.TemporaryDirectory() as d:
            rec = run.build(self.head, os.path.join(d, "dia"))
            built = {p.relative_to(Path(d, "dia")).as_posix() for p in Path(d, "dia").rglob("*") if p.is_file()}
        self.assertIn(".claude-plugin/plugin.json", built)
        self.assertIn("skills/dia-skopos/SKILL.md", built)
        self.assertEqual(rec["files"], len(built))


class NotShipped(unittest.TestCase):
    def test_no_tools_path_is_in_the_shipped_files(self):
        spec = importlib.util.spec_from_file_location("package_for_evals_test", ROOT / "tools" / "package.py")
        pkg = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pkg)
        files = pkg.plugin_files(pkg.skill_dirs())
        self.assertFalse([k for k in files if k.startswith("tools/") or "/evals/" in k or k.endswith(".py")])


if __name__ == "__main__":
    unittest.main()
