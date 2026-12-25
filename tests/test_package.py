"""Developer-only checks for tools/package.py and the shipped output.

Run: python -m unittest discover -s tests -v   (stdlib only; PyYAML is used when installed;
the version check runs on a throwaway git repository and is skipped without git)
"""

from __future__ import annotations

import contextlib
import hashlib
import html
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
import unittest.mock
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("package", ROOT / "tools" / "package.py")
assert _spec is not None and _spec.loader is not None
pkg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pkg)

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None


class TestSource(unittest.TestCase):
    def setUp(self):
        self.skills = pkg.skill_dirs()
        self.files = pkg.plugin_files(self.skills)

    def test_validation_passes(self):
        self.assertEqual(pkg.collect_errors(self.skills, self.files), [])

    def test_committed_output_is_current(self):
        self.assertEqual(pkg.check_generated(self.files), [])

    def test_versions_bumped_since_base(self):
        self.assertEqual(pkg.check_release(), [])

    def test_no_upstream_in_shipped(self):
        self.assertFalse([k for k in self.files if k.startswith("upstream/") or "/upstream/" in k])

    def test_no_tools_or_tests_in_shipped(self):
        # the shipped maps are built from skills/, the manifest and packaging/ only
        for files in (self.files, pkg.openai_files(self.files)):
            for rel in files:
                self.assertFalse(rel.startswith(("tools/", "tests/")) or "/tools/" in rel or "/tests/" in rel, rel)
                self.assertIn(rel.split("/")[0], {".claude-plugin", ".codex-plugin", "README.md", "skills", "assets"}, rel)
                if rel.startswith("skills/"):
                    self.assertTrue((ROOT / rel).is_file(), rel)

    def test_shipped_files_are_lf(self):
        for f in (ROOT / "plugins" / "dia").rglob("*"):
            if f.is_file():
                self.assertNotIn(b"\r", f.read_bytes(), f)

    @unittest.skipIf(yaml is None, "PyYAML not installed")
    def test_frontmatter_and_openai_yaml_parse(self):
        for s in self.skills:
            text = (s / "SKILL.md").read_text(encoding="utf-8")
            fm = yaml.safe_load(text.split("---\n")[1])
            self.assertEqual(fm["name"], s.name)
            data, _, _ = pkg.frontmatter(text)
            self.assertEqual(fm["description"], data["description"], s.name)
            oy = yaml.safe_load((s / "agents" / "openai.yaml").read_text(encoding="utf-8"))
            self.assertEqual(oy["policy"]["allow_implicit_invocation"], pkg.openai_policy(s), s.name)
            self.assertTrue(oy["interface"]["default_prompt"].startswith(f"Use $dia:{s.name} "))
            self.assertEqual(oy["interface"]["display_name"], pkg.openai_field(s, "display_name"), s.name)


class TestRules(unittest.TestCase):
    def test_short_description_length(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "dia-emend"
            shutil.copytree(ROOT / "skills" / "dia-emend", s)
            y = s / "agents" / "openai.yaml"
            y.write_text(y.read_text(encoding="utf-8").replace('short_description: "', 'short_description: "' + "x" * 64, 1), encoding="utf-8", newline="\n")
            self.assertTrue(any("short_description" in e for e in pkg.validate_skill(s)))

    def test_prefix_rule(self):
        errs = pkg.validate_names(["dia-emend", "dia-emend-loop"])
        self.assertTrue(any("prefix" in e for e in errs))
        # the caller is a first word of its own, so it is not a prefix of the thirteen
        self.assertFalse([e for e in pkg.validate_names(list(pkg.SKILL_NAMES)) if "prefix" in e])

    def test_implicit_invocation_is_true(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "dia-emend"
            shutil.copytree(ROOT / "skills" / "dia-emend", s)
            self.assertFalse([e for e in pkg.validate_skill(s) if "allow_implicit_invocation" in e])
            y = s / "agents" / "openai.yaml"
            y.write_text(y.read_text(encoding="utf-8").replace("allow_implicit_invocation: true", "allow_implicit_invocation: false"), encoding="utf-8", newline="\n")
            self.assertTrue(any("allow_implicit_invocation" in e for e in pkg.validate_skill(s)))

    def test_metadata_holds_the_version_only(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "dia-emend"
            shutil.copytree(ROOT / "skills" / "dia-emend", s)
            self.assertFalse([e for e in pkg.validate_skill(s) if "metadata" in e])
            f = s / "SKILL.md"
            f.write_text(f.read_text(encoding="utf-8").replace("metadata:\n", "metadata:\n  author: x\n", 1), encoding="utf-8", newline="\n")
            self.assertTrue(any("metadata" in e for e in pkg.validate_skill(s)))

    def test_caller_name_is_admitted(self):
        self.assertFalse([e for e in pkg.validate_skill(ROOT / "skills" / "dia") if "prefix" in e or "name" in e])

    def test_hangul_boundary(self):
        bad = {"skills/dia-x/SKILL.md": "설명".encode()}
        ok = {"skills/dia-x/references/ko/law.md": "설명".encode()}
        self.assertTrue(pkg.shipped_violations(bad))
        self.assertEqual(pkg.shipped_violations(ok), [])

    def test_forbidden_shipped_paths(self):
        for rel in (
            "skills/dia-x/scripts/run.md",
            "bin/tool.md",
            "hooks/hooks.json",
            ".mcp.json",
            "skills/dia-x/helper.py",
            "upstream/README.md",
        ):
            self.assertTrue(pkg.shipped_violations({rel: b"x"}), rel)

    def test_the_zips_assets_are_the_listing_images_only(self):
        self.assertEqual(pkg.shipped_violations({"assets/logo.svg": b"<svg/>"}), [])
        for rel, data in (("assets/run.sh", b"x"), ("assets/shot.png", b"\x89PNG\xff"), ("assets/a/logo.svg", b"<svg/>"),
                          ("assets/logo.svg", "<svg>\uc124\uba85</svg>".encode()), ("logo.svg", b"<svg/>")):
            self.assertTrue(pkg.shipped_violations({rel: data}), rel)
        interface, assets = pkg.openai_parts()
        extra = dict(assets, **{"assets/extra.svg": b'<svg viewBox="0 0 64 64"/>'})
        self.assertTrue(any("extra.svg" in e for e in pkg.validate_openai_interface(interface, extra)))

    def test_the_marketplace_holds_no_hangul(self):
        self.assertEqual(pkg.validate_marketplace(), [])
        data = json.loads(pkg.MARKETPLACE.read_text(encoding="utf-8"))
        data["description"] += " \uc124\uba85"
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "marketplace.json"
            f.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            with unittest.mock.patch.object(pkg, "MARKETPLACE", f):
                self.assertTrue(any("Hangul" in e for e in pkg.validate_marketplace()))

    def test_a_manifest_names_only_skills_that_exist(self):
        errs = pkg.crossref_violations({".claude-plugin/plugin.json": b'{"description": "See dia-foo and dia-a."}'}, ["dia-a"])
        self.assertEqual(len(errs), 1, errs)
        files = pkg.plugin_files(pkg.skill_dirs())
        zipped = {k: v for k, v in pkg.openai_files(files).items() if k.startswith(".codex-plugin/")}
        self.assertTrue(zipped)
        self.assertEqual(pkg.crossref_violations(zipped, list(pkg.SKILL_NAMES)), [])

    def test_a_name_after_an_escaped_line_break_is_read(self):
        manifest = json.dumps({"interface": {"longDescription": "them.\ndia-foo\n- dia-a: ok", "dia-key": 1}}).encode()
        self.assertEqual(pkg.crossref_violations({".codex-plugin/plugin.json": manifest}, ["dia-a"]),
                         [".codex-plugin/plugin.json: unknown skill 'dia-foo'"])

    def test_the_marketplace_names_only_skills_that_exist(self):
        self.assertEqual(pkg.crossref_violations(pkg.marketplace_text(), list(pkg.SKILL_NAMES)), [])   # renames is left out
        data = json.loads(pkg.MARKETPLACE.read_text(encoding="utf-8"))
        data["plugins"][0]["description"] += " See dia-foo."
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "marketplace.json"
            f.write_text(json.dumps(data), encoding="utf-8")
            with unittest.mock.patch.object(pkg, "MARKETPLACE", f):
                self.assertEqual(len(pkg.crossref_violations(pkg.marketplace_text(), list(pkg.SKILL_NAMES))), 1)

    def test_the_whole_check_reads_the_zip_and_the_marketplace(self):
        # the validators above are held one by one; this holds that collect_errors calls them on the zip's own files
        skills = pkg.skill_dirs()
        files = pkg.plugin_files(skills)
        self.assertEqual(pkg.collect_errors(skills, files), [])
        interface, assets = pkg.openai_parts()
        spoiled = (dict(interface, longDescription=interface["longDescription"] + "\ndia-foo"),
                   dict(assets, **{"assets/run.sh": b"x"}))
        with unittest.mock.patch.object(pkg, "openai_parts", lambda: spoiled):
            errs = pkg.collect_errors(skills, files)
        self.assertTrue(any("openai zip" in e and "dia-foo" in e for e in errs), errs)
        self.assertTrue(any("openai zip" in e and "assets/run.sh" in e for e in errs), errs)
        with unittest.mock.patch.object(pkg, "marketplace_text", lambda: {".claude-plugin/marketplace.json": b'{"d": "dia-foo"}'}):
            self.assertTrue(any("marketplace.json" in e and "dia-foo" in e for e in pkg.collect_errors(skills, files)))

    def test_only_the_paths_of_the_package_are_shipped(self):
        for rel in (".claude-plugin/plugin.json", ".codex-plugin/plugin.json", "README.md", "skills/dia-x/SKILL.md",
                    "skills/dia-x/agents/openai.yaml", "skills/dia-x/references/theory.md", "assets/logo.svg"):
            self.assertEqual(pkg.shipped_violations({rel: b"x"}), [], rel)
        for rel in ("skills/dia-x/notes.md", "skills/dia-x/data.json", "skills/dia-x/agents/extra.yaml",
                    "skills/dia-x/references/tool.yaml", "skills/dia-x/references/a/b.md",
                    "skills/dia-x/references/ko/law.yaml", "skills/dia-x/references/ko/sub/x.md", "NOTES.md",
                    "skills/SKILL.md"):
            self.assertTrue(pkg.shipped_violations({rel: b"x"}), rel)
        self.assertEqual(pkg.shipped_violations(pkg.plugin_files(pkg.skill_dirs())), [])

    def test_openai_yaml_names_the_skill_and_starts_its_prompt_with_it(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "dia-emend"
            shutil.copytree(ROOT / "skills" / "dia-emend", s)
            y = s / "agents" / "openai.yaml"
            good = y.read_text(encoding="utf-8")
            self.assertFalse([e for e in pkg.validate_skill(s) if "display_name" in e or "default_prompt" in e])
            y.write_text(good.replace("Use $dia:dia-emend ", "Use $dia:dia-ratchet "), encoding="utf-8", newline="\n")
            self.assertTrue(any("default_prompt" in e for e in pkg.validate_skill(s)))
            y.write_text("\n".join(x for x in good.split("\n") if "display_name" not in x), encoding="utf-8", newline="\n")
            self.assertTrue(any("display_name" in e for e in pkg.validate_skill(s)))

    def test_a_link_to_a_file_that_is_not_there_is_refused_with_or_without_a_fragment(self):
        with tempfile.TemporaryDirectory() as d:
            s = Path(d) / "dia-ratchet"
            shutil.copytree(ROOT / "skills" / "dia-ratchet", s)
            md = s / "SKILL.md"
            good = md.read_text(encoding="utf-8")
            there = "references/" + sorted(p.name for p in (s / "references").glob("*.md"))[0]
            for link, broken in ((there, 0), (there + "#part", 0), ("#part", 0), ("references/gone.md", 1), ("references/gone.md#part", 1)):
                md.write_text(good + f"\n[x]({link})\n", encoding="utf-8", newline="\n")
                self.assertEqual(len([e for e in pkg.validate_skill(s) if "broken relative link" in e]), broken, link)

    def test_the_manifest_keeps_its_keywords_and_the_listing_its_named_prompts(self):
        self.assertEqual(pkg.validate_manifest(), [])
        data = json.loads(pkg.MANIFEST.read_text(encoding="utf-8"))
        del data["keywords"]
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "plugin-manifest.json"
            f.write_text(json.dumps(data), encoding="utf-8")
            with unittest.mock.patch.object(pkg, "MANIFEST", f):
                self.assertTrue(any("keywords" in e for e in pkg.validate_manifest()))
                for bad in ([], [""], "reasoning", [1]):
                    f.write_text(json.dumps(dict(data, keywords=bad)), encoding="utf-8")
                    self.assertTrue(any("keywords" in e for e in pkg.validate_manifest()), bad)
        interface, assets = pkg.openai_parts()
        errs = pkg.validate_openai_interface(dict(interface, defaultPrompt=["please review my draft"]), assets)
        self.assertTrue(any("starts with a skill's name" in e for e in errs), errs)

    # Named products and projects a SKILL.md could come to name (AGENTS.md: "A SKILL.md names no product and no
    # other project"). A reference may name one as a source, so only SKILL.md is read.
    PRODUCTS = re.compile(r"\b(Claude|ChatGPT|Codex|OpenAI|Anthropic|GitHub|Copilot|Gemini|GPT|Opus|Sonnet|"
                          r"[Ss]uper[Cc]laude)\b")

    def test_no_skill_text_names_a_product_and_the_thirteen_do_not_name_dia(self):
        self.assertTrue(self.PRODUCTS.search("as Claude Code does"))
        bare = re.compile(r"(?<![\w$:/`-])dia(?![\w-])")
        self.assertTrue(bare.search("hand it to dia, which"))
        self.assertFalse(bare.search("Use only when the message starts with dia-emend, or `$dia:dia-emend`"))
        for s in pkg.skill_dirs():
            self.assertIsNone(self.PRODUCTS.search((s / "SKILL.md").read_text(encoding="utf-8")), s.name)
            for f in sorted(s.rglob("*.md")) if s.name != pkg.CALLER else []:
                self.assertIsNone(bare.search(f.read_text(encoding="utf-8")), f"{f.relative_to(ROOT).as_posix()} names dia")

    def test_an_unknown_argument_builds_nothing(self):
        with unittest.mock.patch.object(pkg, "write_outputs") as write, contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(pkg.main(["--chekc"]), 2)
            self.assertEqual(pkg.main(["--check", "extra"]), 2)
            self.assertEqual(pkg.main(["--help"]), 0)
            write.assert_not_called()
        self.assertIn("unknown argument --chekc", out.getvalue())
        self.assertIn("Usage:", out.getvalue())

    def test_crossrefs(self):
        files = {"skills/dia-a/SKILL.md": b"use dia-b, then self-refine\nsee https://x/negative-dialectics"}
        errs = pkg.crossref_violations(files, ["dia-a"])
        self.assertEqual(len(errs), 2, errs)  # unknown dia-b; the old name on line 1; a URL is no reference

    def test_retired_names(self):
        for old in ("self-refine", "negative-dialectics"):
            errs = pkg.crossref_violations({"skills/dia-a/SKILL.md": f"run {old} first".encode()}, ["dia-a"])
            self.assertEqual(errs, [f"skills/dia-a/SKILL.md:1: old skill name {old!r}"])
        # a retired dia- name is no skill, so it is caught as unknown
        errs = pkg.crossref_violations({"skills/dia-a/SKILL.md": b"run dia-refine first"}, ["dia-a"])
        self.assertEqual(errs, ["skills/dia-a/SKILL.md:1: unknown skill 'dia-refine'"])

    def test_every_description_is_gated(self):
        for s in pkg.skill_dirs():
            fm, _, _ = pkg.frontmatter((s / "SKILL.md").read_text(encoding="utf-8"))
            if s.name == pkg.CALLER:
                self.assertIn("Use only when the first word of the message is dia on its own, or when this skill is invoked by name;", fm["description"])
            else:
                self.assertTrue(fm["description"].endswith(
                    f" Use only when the message starts with {s.name}, or when the skill is invoked by name;"
                    " a request that only sounds like this is not an invocation."), s.name)

    TABLE_HEAD = "| Skill | What it is for | Hand it | It returns | Needs a respondent |"

    def _contract_table(self, text):
        lines = text.split("\n")
        start = lines.index(self.TABLE_HEAD)
        rows = []
        for line in lines[start:]:
            if not line.startswith("|"):
                break
            rows.append(line)
        return rows

    def test_contract_table_in_dia_and_the_plugin_readme(self):
        # the model reads the table in `dia`; a person reads it in the plugin README; they are one table
        body = (ROOT / "skills" / "dia" / "SKILL.md").read_text(encoding="utf-8")
        readme = (ROOT / "packaging" / "plugin-README.md").read_text(encoding="utf-8")
        rows = self._contract_table(body)
        self.assertEqual(rows, self._contract_table(readme))
        names = [r.split("|")[1].strip() for r in rows[2:]]
        self.assertEqual(sorted(names), sorted(set(pkg.SKILL_NAMES) - {pkg.CALLER}))
        self.assertNotRegex(body, pkg.MENU_NUMBER_RE)

    # The repository README carries the table a third time, said to the reader: "the user" is "you".
    SECOND_PERSON = (("the user's", "your"), ("the user", "you"), ("their facts", "your facts"),
                     ("you approves", "you approve"), ("you knows", "you know"), ("you has", "you have"))

    def test_the_readme_table_is_the_same_table_said_to_the_reader(self):
        rows = self._contract_table((ROOT / "skills" / "dia" / "SKILL.md").read_text(encoding="utf-8"))
        said = []
        for row in rows:
            cells = row.split("|")
            if cells[1].strip() in pkg.SKILL_NAMES:
                cells[1] = cells[1].replace(cells[1].strip(), f"`{cells[1].strip()}`")
            row = "|".join(cells)
            for a, b in self.SECOND_PERSON:
                row = row.replace(a, b)
            said.append(row)
        self.assertEqual(said, self._contract_table((ROOT / "README.md").read_text(encoding="utf-8")))

    def test_no_skill_names_another(self):
        # a skill is a function: only the caller knows the others
        for s in pkg.skill_dirs():
            if s.name == pkg.CALLER:
                continue
            for f in sorted(s.rglob("*")):
                if f.is_file():
                    others = set(pkg.SKILL_REF_RE.findall(f.read_text(encoding="utf-8"))) - {s.name}
                    self.assertFalse(others, f"{f.relative_to(ROOT).as_posix()} names {sorted(others)}")

    def test_no_menu_numbers_in_skills(self):
        errs = pkg.selector_violations({"skills/dia-x/SKILL.md": "picked by `dia 11 \u2026` here".encode(), "skills/dia-y/SKILL.md": b"the form `dia <number> <request>`", "skills/dia-z/SKILL.md": b"send dia 10 --max 2 <draft>", "skills/dia-w/agents/openai.yaml": b"or dia 11 <reports>", "skills/dia/SKILL.md": "`dia 4 \u2026` runs it".encode()})
        self.assertEqual(len(errs), 5)
        ok = {"skills/dia/SKILL.md": "a number (`3 reasons \u2026`) is a request".encode(), "skills/dia-skopos/SKILL.md": "as in `dia 1 thing I keep forgetting: \u2026` or `dia 11 reasons`".encode(), "docs/probes.md": "`dia 4 \u2026`".encode()}
        self.assertEqual(pkg.selector_violations(ok), [])

    def test_docs_name_only_working_forms(self):
        self.assertEqual(pkg.docs_violations(pkg.doc_files()), [])
        self.assertEqual(set(pkg.doc_files()), set(pkg.DOC_PATHS))
        bad = {  # each line, with the kinds of fault it holds
            "`dia-intent` is now `dia-skopos`; send `dia refine \u2026`": ["former skill name"],
            "the code `dia red \u2026` or the form `dia <number> <request>`": ["three-letter code", "number after dia"],
            "Short codes and \uba54\ub274 \ubc88\ud638 were removed": ["wording about a removed form"],
        }
        for line, kinds in bad.items():
            for rel in ("README.md", "site/index.html"):
                errs = pkg.docs_violations({rel: line.encode()})
                self.assertEqual([k for k in kinds if any(f": {k} " in e for e in errs)], kinds, (line, errs))
                self.assertEqual(len(errs), len(kinds), (line, errs))
        self.assertEqual(len(pkg.docs_violations({"README.ko.md": "\uc9e7\uc740 \ucf54\ub4dc".encode()})), 1)
        ok = ["`dia reductio \u2026` or `dia dia-reductio \u2026`", "dia 2.16.0 adds a skill; `dia redo the outline` on media",
              "> \"against the dia-instruct rules\""]
        self.assertEqual(pkg.docs_violations({"README.md": "\n".join(ok).encode()}), [])
        self.assertEqual(len(pkg.docs_violations({"site/index.html": b"> dia-instruct"})), 1)  # the quote exemption is for Markdown

    def test_plain_scalar_guard(self):
        with self.assertRaises(ValueError):
            pkg.frontmatter("---\nname: x\ndescription: Delegated form: y\n---\nbody\n")


class TestZip(unittest.TestCase):
    def test_reproducible_and_rooted(self):
        files = pkg.plugin_files(pkg.skill_dirs())
        files = pkg.openai_files(files)
        a, b = pkg.zip_bytes(files), pkg.zip_bytes(files)
        self.assertEqual(a, b)
        with zipfile.ZipFile(io.BytesIO(a)) as zf:
            for info in zf.infolist():
                self.assertTrue(info.filename.startswith("dia/"), info.filename)
                self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(info.create_system, 3)
            self.assertIn("dia/.codex-plugin/plugin.json", zf.namelist())



@unittest.skipIf(shutil.which("git") is None, "git not installed")
class TestReleaseCheck(unittest.TestCase):
    """check_release on a throwaway repository: main, origin/main, and a branch from it."""

    ENV = {"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid"}

    def setUp(self):
        self._env = unittest.mock.patch.dict(os.environ, self.ENV)
        self._env.start()
        self.addCleanup(self._env.stop)
        # Inside a git hook or a linked worktree git exports these, and `git -C <tmp>` would then write this
        # repository's own refs and index instead of the throwaway one.
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX"):
            os.environ.pop(name, None)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.git("init", "-q", "-b", "main")
        self.write(".gitattributes", "* text=auto eol=lf\n")
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.0.0"}))
        for skill in ("dia-a", "dia-b"):
            self.skill(skill, "1.0.0")
        self.write("packaging/plugin-README.md", "readme\n")
        self.write("docs/notes.md", "notes\n")
        self.commit("release 1.0.0")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("checkout", "-q", "-b", "work")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def write(self, rel, text):
        (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.root / rel).write_bytes(text.encode())

    def skill(self, name, version, body="body\n"):
        self.write(f"skills/{name}/SKILL.md", f'---\nname: {name}\nmetadata:\n  version: "{version}"\n---\n{body}')

    def commit(self, msg):
        self.git("add", "-A")
        self.git("commit", "-q", "--no-verify", "-m", msg)

    def errors(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            errs = pkg.check_release(self.root)
        self.assertNotIn("skipped", out.getvalue())
        return errs

    def test_unchanged_or_docs_only_passes(self):
        self.assertEqual(self.errors(), [])
        self.write("docs/notes.md", "more notes\n")
        self.write("packaging/plugin-README.md", "readme\r\n")  # line endings alone are no change
        self.assertEqual(self.errors(), [])

    def test_changed_skill_needs_both_versions(self):
        self.write("skills/dia-a/references/new.md", "x\n")  # untracked files count
        errs = self.errors()
        self.assertEqual(len(errs), 2, errs)
        self.assertIn("plugin version is still 1.0.0", errs[0])
        self.assertIn("skills/dia-a/ changed", errs[1])
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.1.0"}))
        self.assertEqual([e[:21] for e in self.errors()], ["skills/dia-a/ changed"])
        self.skill("dia-a", "1.1.0")
        self.assertEqual(self.errors(), [])
        self.commit("bump")
        self.skill("dia-a", "1.1.0", "body edited again\n")  # a second edit after the bump needs nothing more
        self.assertEqual(self.errors(), [])

    def test_gits_own_variables_do_not_reach_the_throwaway_repository(self):
        # as inside a git hook: without the clean-up in setUp, `git -C <tmp>` would write the repository GIT_DIR names
        with unittest.mock.patch.dict(os.environ, {"GIT_DIR": os.path.join(str(self.root), "no-such.git"),
                                                   "GIT_INDEX_FILE": os.path.join(str(self.root), "no-such-index")}):
            inner = TestReleaseCheck("test_unchanged_or_docs_only_passes")
            result = unittest.TestResult()
            inner.run(result)
        self.assertTrue(result.wasSuccessful(), result.errors + result.failures)
        self.assertEqual(result.testsRun, 1)

    def test_a_version_only_rises(self):
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "0.9.9"}))
        self.skill("dia-a", "0.9.0", "body edited\n")
        errs = self.errors()
        self.assertEqual(len(errs), 2, errs)
        self.assertTrue(all("only rises" in e for e in errs), errs)
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.0.10"}))
        self.skill("dia-a", "1.0.10", "body edited\n")
        self.assertEqual(self.errors(), [])
        self.commit("1.0.10")   # from 1.0.10 as the base, 1.0.9 is lower and 1.0.11 higher: numbers, not text
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.0.9"}))
        self.skill("dia-a", "1.0.9", "body edited twice\n")
        self.assertEqual(len(self.errors()), 2)
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.0.11"}))
        self.skill("dia-a", "1.0.11", "body edited twice\n")
        self.assertEqual(self.errors(), [])
        self.assertTrue(pkg._lower("1.0.9", "1.0.10"))
        self.assertFalse(pkg._lower("1.0.10", "1.0.9"))
        self.assertFalse(pkg._lower("10.0.0", "9.9.9"))
        self.assertFalse(pkg._lower("8.2.0-rc1", "8.2.0"))   # not dotted numbers: not compared

    def test_packaging_needs_the_plugin_version_only(self):
        self.write("packaging/plugin-README.md", "readme changed\n")
        self.commit("listing")
        errs = self.errors()
        self.assertEqual(len(errs), 1, errs)
        self.assertIn("packaging/plugin-README.md", errs[0])

    def test_on_main_compares_with_the_parent(self):
        self.git("checkout", "-q", "main")
        self.skill("dia-b", "1.0.0", "changed\n")
        self.commit("unbumped change on main")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.assertEqual(len(self.errors()), 2)
        self.write("plugin-manifest.json", json.dumps({"name": "dia", "version": "1.1.0"}))
        self.skill("dia-b", "1.1.0", "changed again\n")
        self.commit("bumped change on main")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.assertEqual(self.errors(), [])

    def test_skipped_without_origin_main_or_git(self):
        self.git("update-ref", "-d", "refs/remotes/origin/main")
        self.skill("dia-a", "1.0.0", "changed\n")
        for root in (self.root, self.root / "skills"):  # no origin/main; not the top of a work tree
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(pkg.check_release(root), [])
            self.assertIn("version check skipped", out.getvalue())


class TestReadmeTranslations(unittest.TestCase):
    """README.ko.md mirrors README.md's structure."""

    LANGS = ("ko",)
    VERBATIM_PREFIXES = ("/plugin", "codex ", "python ", "skills/", "ajitta/")

    @staticmethod
    def _parse(text):
        heads, blocks, tables, links = [], [], 0, set()
        in_code, buf = False, []
        for line in text.split("\n"):
            if line.lstrip().startswith("```"):
                if in_code:
                    blocks.append("\n".join(buf).strip())
                    buf = []
                in_code = not in_code
                continue
            if in_code:
                buf.append(line)
                continue
            m = re.match(r"^(#{1,6}) ", line)
            if m:
                heads.append(len(m.group(1)))
            if re.match(r"^\|[-|: ]+\|$", line):
                tables += 1
            links |= {u for u in re.findall(r"\]\(([^)#][^)]*)\)", line) if not re.match(r"README(\.[\w-]+)?\.md$", u)}
        return heads, blocks, tables, links

    @staticmethod
    def _slug(heading):
        s = heading.strip().lower()
        s = re.sub(r"[^\w\- ]", "", s)
        return s.replace(" ", "-")

    def test_translations_mirror_english(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        en_heads, en_blocks, en_tables, en_links = self._parse(en)
        en_anchors = {self._slug(h) for h in re.findall(r"^#{2,6} (.+)$", en, re.M)}
        for anchor in re.findall(r"\]\(#([^)]+)\)", en):
            self.assertIn(anchor, en_anchors, f"README.md: dead anchor #{anchor}")
        for lang in self.LANGS:
            path = ROOT / f"README.{lang}.md"
            self.assertTrue(path.is_file(), path)
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(b"\r", path.read_bytes(), path)
            heads, blocks, tables, links = self._parse(text)
            self.assertEqual(heads, en_heads, f"{path.name}: heading levels differ")
            self.assertEqual(len(blocks), len(en_blocks), f"{path.name}: code block count")
            self.assertEqual(tables, en_tables, f"{path.name}: table count")
            self.assertEqual(links, en_links, f"{path.name}: link targets differ")
            for a, b in zip(en_blocks, blocks):
                if a.startswith(self.VERBATIM_PREFIXES):
                    self.assertEqual(a, b, f"{path.name}: command block changed")
            switcher = text.split("\n")[2]
            for target in ("README.md", "README.ko.md"):
                if not target.endswith(f".{lang}.md"):
                    self.assertIn(f"]({target})", switcher, f"{path.name}: switcher misses {target}")
            anchors = {self._slug(h) for h in re.findall(r"^#{2,6} (.+)$", text, re.M)}
            for anchor in re.findall(r"\]\(#([^)]+)\)", text):
                self.assertIn(anchor, anchors, f"{path.name}: dead anchor #{anchor}")


class TestHandoff(unittest.TestCase):
    """docs/handoff.md holds the current state only, so it stays short."""

    LIMIT = 10000

    def test_handoff_stays_short(self):
        size = len((ROOT / "docs" / "handoff.md").read_bytes())
        self.assertLessEqual(
            size, self.LIMIT,
            "docs/handoff.md is %d bytes (limit %d). Replace a fact that changed and delete the line of an item "
            "that closed; a finished batch's account belongs in its REPORT.md outside the repository, not here."
            % (size, self.LIMIT))


class TestSite(unittest.TestCase):
    """site/index.html: what a reader copies starts the skill whose plate it stands on."""

    def test_each_plate_copies_the_prompt_it_shows(self):
        page = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
        plates = re.findall(r'<article class="plate[^>]*data-skill="([^"]+)">(.*?)</article>', page, re.S)
        self.assertEqual(sorted(name for name, _ in plates), sorted({p.name for p in pkg.skill_dirs()} - {"dia"}))
        for name, body in plates:
            shown = html.unescape(re.search(r"<pre><code>(.*?)</code></pre>", body, re.S).group(1))
            copied = html.unescape(re.search(r"""data-copy=(["'])(.*?)\1""", body, re.S).group(2))
            self.assertEqual(shown, copied, name)
            self.assertEqual(copied.split()[0], name)


class TestUpstream(unittest.TestCase):
    """upstream/ is read-only provenance: every file but its README is a hashed item, and each hash holds."""

    def test_every_item_keeps_its_sha256(self):
        root = ROOT / "upstream"
        rows = re.findall(r"^\| `([^`]+)` \|.*\| `([0-9a-f]{64})` \|$", (root / "README.md").read_text(encoding="utf-8"), re.M)
        self.assertTrue(rows)
        covered = {root / "README.md"}
        for item, want in rows:
            path = root / item
            files = [path] if path.is_file() else sorted(
                (f for f in path.rglob("*") if f.is_file()), key=lambda f: f.relative_to(path).as_posix())
            self.assertTrue(files, item)
            h = hashlib.sha256()
            for f in files:  # path, NUL, bytes, NUL; a file item goes by its own name
                rel = f.name if path.is_file() else f.relative_to(path).as_posix()
                h.update(rel.encode() + b"\0" + f.read_bytes() + b"\0")
            self.assertEqual(h.hexdigest(), want, f"upstream/{item} was edited")
            covered |= set(files)
        self.assertEqual(sorted(f for f in root.rglob("*") if f.is_file() and f not in covered), [])


class TestDirectoryPackages(unittest.TestCase):
    """What a directory listing needs of the two packages."""

    def setUp(self):
        self.files = pkg.plugin_files(pkg.skill_dirs())

    def test_plugin_readme_shipped(self):
        self.assertIn("README.md", self.files)
        self.assertEqual(pkg.validate_plugin_readme(self.files), [])
        self.assertTrue(pkg.validate_plugin_readme({"README.md": b"too short"}))

    def test_openai_zip_layout(self):
        names = zipfile.ZipFile(ROOT / "releases" / pkg.OPENAI_ZIP_NAME).namelist()
        self.assertEqual({n.split("/")[0] for n in names}, {"dia"})
        self.assertIn("dia/.codex-plugin/plugin.json", names)
        self.assertFalse([n for n in names if n.startswith("dia/.claude-plugin/")])
        self.assertIn("dia/assets/logo.svg", names)
        self.assertIn("dia/assets/icon.svg", names)
        self.assertEqual(
            sorted(n for n in names if "/skills/" in n),
            sorted(f"dia/{k}" for k in self.files if k.startswith("skills/")),
        )

    def test_openai_interface_rules(self):
        interface, assets = pkg.openai_parts()
        self.assertEqual(pkg.validate_openai_interface(interface, assets), [])
        bad = dict(interface, shortDescription="x" * 31, category="Games", defaultPrompt=["a", "b", "c", "d"])
        errs = pkg.validate_openai_interface(bad, assets)
        for field in ("shortDescription", "category", "defaultPrompt"):
            self.assertTrue(any(field in e for e in errs), (field, errs))
        self.assertTrue(pkg.validate_openai_interface(dict(interface, logo="./assets/missing.svg"), assets))


if __name__ == "__main__":
    unittest.main()
