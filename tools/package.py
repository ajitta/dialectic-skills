#!/usr/bin/env python3
"""Validate the dia skills and build the shipped plugin (developer-only, stdlib only).

Source: skills/<skill>/ are plain Agent Skills (SKILL.md, references/, agents/openai.yaml)
with no manifest inside: the thirteen dia-<name> skills and `dia`, the one skill that calls them. The one manifest lives in plugin-manifest.json and is injected
only into the generated output (docs/spec.md §7.5):

    plugins/dia/                       marketplaces point here (committed)
      .claude-plugin/plugin.json       from plugin-manifest.json
      README.md                        from packaging/plugin-README.md (directory listings need it)
      skills/<skill>/...               copied from skills/
    releases/dialectic-skills-openai.zip
                                       OpenAI directory upload (committed): the same files under
                                       one top-level dia/ folder, but
                                       .codex-plugin/plugin.json (manifest + packaging/openai/
                                       interface.json) instead of .claude-plugin/, plus assets/

The zip is byte-reproducible on every OS: fixed timestamps, modes and create_system,
LF line endings, and entries stored without compression (deflate output differs between
zlib builds, e.g. zlib-ng in some CPython builds, so a deflated zip is not reproducible).

--check also compares the shipped sources (skills/, packaging/, plugin-manifest.json) with
the base in git: `git merge-base HEAD origin/main`, or HEAD^1 when HEAD is on main. Changed
sources under an unchanged plugin version fail, because Claude Code updates an installed
plugin only when its version changes, and so does a changed skill under an unchanged
metadata.version. Without git or origin/main (a zip download) the comparison is skipped with
a notice. The build prints the same findings as warnings and writes its output anyway.

Usage:
    python tools/package.py           validate, then write plugins/dia/ and the OpenAI zip
    python tools/package.py --check   validate, and check the committed output is current
"""

from __future__ import annotations

import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
PLUGINS = ROOT / "plugins"
DIST = ROOT / "releases"
OPENAI_ZIP_NAME = "dialectic-skills-openai.zip"
PACKAGING = ROOT / "packaging"
PLUGIN_README = PACKAGING / "plugin-README.md"
OPENAI_DIR = PACKAGING / "openai"
README_MIN_WORDS = 40  # Anthropic directory: README of at least 40 words outside code blocks
# OpenAI directory final-submission limits (developers.openai.com/plugins/deploy/submission-errors)
OPENAI_CATEGORIES = {
    "Productivity", "Creativity", "Developer Tools", "Business & Operations", "Data & Analytics",
    "Communication", "Education & Research", "Security", "Finance", "Healthcare", "Travel",
    "Entertainment", "Other",
}
MANIFEST = ROOT / "plugin-manifest.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
META_KEYS = {"version"}  # metadata holds the version and nothing else
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SKILL_PREFIX = "dia-"
CALLER = "dia"  # the one skill without the prefix: it calls the thirteen
MAX_BODY_LINES = 200
SHORT_DESC_MIN, SHORT_DESC_MAX = 25, 64  # interface.short_description, openai/skills openai_yaml.md
# A source folder stays a plain skill (spec §7.5).
FORBIDDEN_SOURCE_DIRS = ("skills", "bin", ".claude-plugin", ".codex-plugin")
# The shipped package is instructions only (spec §7.1).
SHIPPED_SUFFIXES = {".md", ".json", ".yaml", ".yml"}
ASSET_SUFFIXES = {".svg"}  # the listing images of the OpenAI zip, under assets/ only
# What the package holds beside those images (spec §7.1): a manifest, the README, and for each skill its SKILL.md,
# its references (one level, and references/ko/ below it) and its agents/openai.yaml.
SHIPPED_PATH_RE = re.compile(
    r"^(\.claude-plugin/plugin\.json|\.codex-plugin/plugin\.json|README\.md"
    r"|skills/[^/]+/(SKILL\.md|agents/openai\.yaml|references/(ko/)?[^/]+\.md))$")
FORBIDDEN_SHIPPED_DIRS = {"scripts", "bin", "hooks", "monitors"}
FORBIDDEN_SHIPPED_FILES = {".mcp.json", ".lsp.json"}
HANGUL_RE = re.compile("[\u1100-\u11ff\u3130-\u318f\ua960-\ua97f\uac00-\ud7ff]")
KO_DIR = "/references/ko/"
KO_HEADER = ("Scope:", "Source:", "As of:", "Use when:")
SKILL_REF_RE = re.compile(r"\bdia-[a-z]+(?:-[a-z]+)*\b")
# A skill is named by its name only: no skill file names a `dia <n> …` selector.
# A number followed by a word is a counting example (`dia 3 reasons …`) and passes.
MENU_NUMBER_RE = re.compile(r"\bdia \d+(?!\d|[ ]+[^\W\d_])|dia <n(?:umber)?>", re.I)
# Names of the skills dia was rebuilt from; no shipped file names them. A dia- name that is not
# a skill is caught as an unknown skill, so retired dia- names need no list.
OLD_NAMES_RE = re.compile(r"\b(socratic-brainstorm|socratic-elenchus|confirm-intent|negative-dialectics|self-refine|recursive-refine)\b")
# User-facing docs name only the forms that work: no former dia skill name, no three-letter
# code or number after dia, and no wording about codes or menu numbers. The escaped terms are
# "short code" and "menu number" in Korean, for README.ko.md.
DOC_PATHS = ("README.md", "README.ko.md", "site/index.html",
             "plugin-manifest.json", ".claude-plugin/marketplace.json", "packaging/plugin-README.md")
DOC_RETIRED = (
    # Lookarounds, not \b: a CJK character after a name counts as a word character.
    (re.compile(r"(?<![\w-])dia-(?:confirm|iterate|intent|brainstorm|refine|instruct|menu|router)(?![a-z-])|\bdia (?:confirm|iterate|intent|brainstorm|refine|instruct)(?![a-z-])"), "former skill name"),
    # The thirteen codes of 2.0.0 and the two that dia-menu 1.x read for skills since renamed.
    (re.compile(r"\bdia (?:sko|qua|ele|red|neg|war|con|cou|eme|rat|adj|reg|tec|int|ins)(?![a-z-])"), "three-letter code"),
    (re.compile(r"\bdia \d+(?!\d|\.\d)|dia <n(?:umber)?>", re.I), "number after dia"),  # a version such as dia 2.16.0 passes
    (re.compile("short codes?|three-letter codes?|menu numbers?|\uc9e7\uc740 \ucf54\ub4dc|\uba54\ub274 \ubc88\ud638", re.I), "wording about a removed form"),
)
# The fourteen skills (spec §4). Every one allows implicit invocation (spec §7.3).
SKILL_NAMES = (
    "dia", "dia-skopos", "dia-elenchus", "dia-quaestio", "dia-reductio", "dia-negative", "dia-emend",
    "dia-ratchet", "dia-warrant", "dia-conjecture", "dia-counterplan", "dia-adjudicate", "dia-regula", "dia-techne",
)
# What the bump check compares with the base, relative to the repository root.
SOURCE_PATHS = ("skills", "packaging", "plugin-manifest.json")


# ---------------------------------------------------------------- parsing


def frontmatter(text: str) -> tuple[dict, dict, str]:
    """Return (top-level keys, metadata map, body). Minimal YAML subset: `key: value`
    lines plus one indented level of `key: value` under metadata."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with '---' on line 1")
    end = text.index("\n---\n", 4)
    block, body = text[4:end], text[end + 5 :]
    data: dict = {}
    meta: dict = {}
    current = None
    for line in block.splitlines():
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            if current != "metadata":
                raise ValueError(f"unexpected indented line: {line!r}")
            k, _, v = line.strip().partition(":")
            meta[k.strip()] = v.strip().strip('"')
            continue
        key, _, value = line.partition(":")
        current = key.strip()
        value = value.strip()
        if value and not value.startswith('"') and (": " in value or " #" in value):
            raise ValueError(f"{current}: plain YAML scalar contains ': ' or ' #'; quote it or reword")
        data[current] = value.strip('"')
    return data, meta, body


def skill_dirs() -> list[Path]:
    return sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())


def openai_short_description(skill_dir: Path) -> str | None:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.is_file():
        return None
    m = re.search(r'^\s*short_description:\s*"([^"]*)"\s*$', path.read_text(encoding="utf-8"), re.M)
    return None if m is None else m.group(1)


def openai_field(skill_dir: Path, key: str) -> str | None:
    """A quoted one-line value of agents/openai.yaml's interface block."""
    path = skill_dir / "agents" / "openai.yaml"
    if not path.is_file():
        return None
    m = re.search(rf'^\s*{key}:\s*"([^"]*)"\s*$', path.read_text(encoding="utf-8"), re.M)
    return None if m is None else m.group(1)


def openai_policy(skill_dir: Path) -> bool | None:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.is_file():
        return None
    m = re.search(r"^\s*allow_implicit_invocation:\s*(true|false)\s*$", path.read_text(encoding="utf-8"), re.M)
    return None if m is None else m.group(1) == "true"


# ---------------------------------------------------------------- checks


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    try:
        data, meta, body = frontmatter((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"{skill_dir.name}: {e}"]
    extra = set(data) - ALLOWED_KEYS
    if extra:
        errors.append(f"unexpected frontmatter keys (claude.ai upload fails on them): {sorted(extra)}")
    name = data.get("name", "")
    if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
        errors.append(f"invalid name {name!r}")
    if name != skill_dir.name:
        errors.append(f"name {name!r} != folder {skill_dir.name!r}")
    if name != CALLER and not name.startswith(SKILL_PREFIX):
        errors.append(f"name {name!r} is neither {CALLER!r} nor prefixed {SKILL_PREFIX!r} (spec §4)")
    desc = data.get("description", "")
    if not 1 <= len(desc) <= 1024:
        errors.append(f"description length {len(desc)} not in 1..1024")
    if "<" in desc or ">" in desc:
        errors.append("description contains angle brackets")
    if len(data.get("compatibility", "")) > 500:
        errors.append("compatibility > 500 chars")
    if data.get("license") != "MIT":
        errors.append("license must be MIT")
    if set(meta) != META_KEYS or not meta.get("version"):
        errors.append(f"metadata must hold version and nothing else, found {sorted(meta)}")
    for d in FORBIDDEN_SOURCE_DIRS:
        if (skill_dir / d).exists():
            errors.append(f"{d}/ must not be in a source skill folder (spec §7.5)")
    n = len(body.splitlines())
    if n > MAX_BODY_LINES:
        errors.append(f"body {n} lines > {MAX_BODY_LINES}")
    for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", body):
        if not link.startswith("http") and not (skill_dir / link).exists():
            errors.append(f"broken relative link {link}")
    policy = openai_policy(skill_dir)
    if policy is None:
        errors.append("agents/openai.yaml missing or has no policy.allow_implicit_invocation")
    elif policy is not True:
        errors.append("allow_implicit_invocation is false, spec §7.3 says true")
    short = openai_short_description(skill_dir)
    if short is None or not SHORT_DESC_MIN <= len(short) <= SHORT_DESC_MAX:
        errors.append(f"agents/openai.yaml short_description must be {SHORT_DESC_MIN}-{SHORT_DESC_MAX} chars (OpenAI UI guidance)")
    if not openai_field(skill_dir, "display_name"):
        errors.append("agents/openai.yaml has no interface.display_name (spec §7.3)")
    if not (openai_field(skill_dir, "default_prompt") or "").startswith(f"Use $dia:{skill_dir.name} "):
        errors.append(f"agents/openai.yaml default_prompt must start with 'Use $dia:{skill_dir.name} ' (spec §7.3)")
    for ko in sorted((skill_dir / "references" / "ko").glob("*.md")):
        head = ko.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")[:4]
        if tuple(line.split(":")[0] + ":" for line in head) != KO_HEADER:
            errors.append(f"references/ko/{ko.name}: must start with {', '.join(KO_HEADER)} (spec §6)")
        if f"references/ko/{ko.name}" not in body:
            errors.append(f"references/ko/{ko.name} is not named in SKILL.md (spec §6)")
    return [f"{skill_dir.name}: {e}" for e in errors]


def validate_names(names: list[str]) -> list[str]:
    """No skill name is a prefix of another (first-word invocation, spec §4). The caller's name is a
    first word of its own (`dia`, then a space or nothing), so it is not held to the rule."""
    errors = []
    for a in names:
        for b in names:
            if a != b and a != CALLER and b.startswith(a):
                errors.append(f"skill name {a!r} is a prefix of {b!r}")
    if sorted(names) != sorted(SKILL_NAMES):
        errors.append(f"skill set {sorted(names)} != spec §4 {sorted(SKILL_NAMES)}")
    return errors


def validate_manifest() -> list[str]:
    try:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [f"plugin-manifest.json: {e}"]
    errors = []
    if data.get("name") != "dia":
        errors.append("name must be 'dia' (spec §4)")
    if data.get("displayName") != "Dialectic Skills":
        errors.append("displayName must be 'Dialectic Skills' (spec §4)")
    for key in ("version", "description", "author", "license", "homepage", "repository"):
        if not data.get(key):
            errors.append(f"{key} missing (spec §7.4)")
    if not (isinstance(data.get("keywords"), list) and data["keywords"] and all(isinstance(k, str) and k for k in data["keywords"])):
        errors.append("keywords missing or not a list of words (spec §7.4)")
    if "skills" in data:
        errors.append("'skills' key: skills/ is scanned by default")
    if HANGUL_RE.search(json.dumps(data, ensure_ascii=False)):
        errors.append("contains Hangul (spec §6)")
    return [f"plugin-manifest.json: {e}" for e in errors]


def validate_marketplace() -> list[str]:
    try:
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        return [f"marketplace.json: {e}"]
    errors = []
    if data.get("name") != "dialectic-skills":
        errors.append("name must be 'dialectic-skills'")
    plugins = data.get("plugins", [])
    pairs = [(p.get("name"), p.get("source")) for p in plugins]
    if pairs != [("dia", "./plugins/dia")]:
        errors.append("the marketplace lists one plugin: dia -> ./plugins/dia")
    # The companion plugin retired in 6.0.0 is taken off users' machines the documented way:
    # its name mapped to null in `renames`, and removed plugins uninstalled.
    if data.get("renames") != {"dia-panel": None} or data.get("forceRemoveDeletedPlugins") is not True:
        errors.append("renames must map dia-panel to null, with forceRemoveDeletedPlugins true")
    if HANGUL_RE.search(json.dumps(data, ensure_ascii=False)):
        errors.append("contains Hangul (spec §6)")
    return [f".claude-plugin/marketplace.json: {e}" for e in errors]


def validate_plugin_readme(files: dict[str, bytes]) -> list[str]:
    text = files.get("README.md", b"").decode("utf-8")
    words = len(re.sub(r"```.*?```", "", text, flags=re.S).split())
    if words < README_MIN_WORDS:
        return [f"packaging/plugin-README.md: {words} words outside code blocks, need {README_MIN_WORDS} (Anthropic directory)"]
    return []


def _one_line(s: object) -> bool:
    return isinstance(s, str) and s.strip() != "" and "\n" not in s and "\r" not in s


def validate_openai_interface(interface: dict, assets: dict[str, bytes]) -> list[str]:
    """The OpenAI directory's final-submission rules for interface fields and images."""
    e = []
    if not (_one_line(interface.get("displayName")) and len(interface["displayName"]) <= 30):
        e.append("displayName: one line, at most 30 characters")
    if not (_one_line(interface.get("shortDescription")) and len(interface["shortDescription"]) <= 30):
        e.append("shortDescription: one line, at most 30 characters")
    long = interface.get("longDescription")
    if not (isinstance(long, str) and long.strip() and len(long) <= 4000):
        e.append("longDescription: required, at most 4,000 characters")
    if not (_one_line(interface.get("developerName")) and len(interface["developerName"]) <= 80):
        e.append("developerName: one line, at most 80 characters")
    if interface.get("category") not in OPENAI_CATEGORIES:
        e.append(f"category must be one of {sorted(OPENAI_CATEGORIES)}")
    caps = interface.get("capabilities", [])
    if len(caps) > 20 or not all(_one_line(c) and len(c) <= 120 for c in caps):
        e.append("capabilities: at most 20, each one line and at most 120 characters")
    prompts = interface.get("defaultPrompt", [])
    if isinstance(prompts, str):
        prompts = [prompts]
    if len(prompts) > 3 or len(set(prompts)) != len(prompts) or not all(
        _one_line(p) and len(p) <= 128 and "@" not in p for p in prompts
    ):
        e.append("defaultPrompt: at most 3 unique one-line prompts of at most 128 characters, no @mention")
    elif any(str(p).split(" ", 1)[0] not in SKILL_NAMES for p in prompts):
        e.append("defaultPrompt: each sample prompt starts with a skill's name (spec §3)")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if key in interface and not (isinstance(interface[key], str) and interface[key].startswith("https://") and len(interface[key]) <= 1024):
            e.append(f"{key}: an https:// URL of at most 1,024 characters")
    for key in ("logo", "composerIcon"):
        path = interface.get(key, "")
        if not (isinstance(path, str) and path.startswith("./assets/") and path.endswith(".svg")):
            e.append(f"{key}: must be ./assets/<name>.svg")
            continue
        data = assets.get(path[2:])
        if data is None:
            e.append(f"{key}: {path} not found in packaging/openai/")
            continue
        m = re.search(r'<svg\b[^>]*\bviewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', data.decode("utf-8", "replace"))
        if not m or m.group(1) != m.group(2) or float(m.group(1)) < 48 or float(m.group(1)) > 4096:
            e.append(f"{key}: SVG needs a square numeric viewBox between 48 and 4,096")
    named = {interface.get(key, "")[2:] for key in ("logo", "composerIcon") if isinstance(interface.get(key), str)}
    for rel in sorted(set(assets) - named):
        e.append(f"{rel}: in packaging/openai/assets/ and named by neither logo nor composerIcon")
    return [f"packaging/openai/interface.json: {x}" for x in e]


def openai_parts() -> tuple[dict, dict[str, bytes]]:
    interface = json.loads(OPENAI_DIR.joinpath("interface.json").read_text(encoding="utf-8"))
    assets = {
        f"assets/{f.name}": _normalized(f) for f in sorted((OPENAI_DIR / "assets").glob("*")) if f.is_file()
    }
    return interface, assets


def openai_files(files: dict[str, bytes]) -> dict[str, bytes]:
    """The OpenAI directory upload: Codex manifest with interface, plus image assets."""
    interface, assets = openai_parts()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    manifest.pop("displayName", None)  # interface.displayName carries it in the Codex manifest
    manifest["skills"] = "./skills/"
    manifest["interface"] = interface
    out = {k: v for k, v in files.items() if not k.startswith(".claude-plugin/")}
    out[".codex-plugin/plugin.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
    out.update(assets)
    return out


def shipped_violations(files: dict[str, bytes]) -> list[str]:
    """Forbidden paths, non-text files, Hangul outside references/ko/ (spec §7.1, §6)."""
    errors = []
    for rel, data in sorted(files.items()):
        parts = rel.split("/")
        if parts[0] == "assets":
            if len(parts) != 2 or Path(rel).suffix not in ASSET_SUFFIXES:
                errors.append(f"{rel}: assets/ holds only the .svg listing images")
            try:
                if HANGUL_RE.search(data.decode("utf-8")):
                    errors.append(f"{rel}: Hangul outside references/ko/ (spec §6)")
            except UnicodeDecodeError:
                errors.append(f"{rel}: not UTF-8 text")
            continue
        if parts[0] == "upstream" or "upstream" in parts:
            errors.append(f"{rel}: upstream/ material is never shipped")
        if not SHIPPED_PATH_RE.match(rel):
            errors.append(f"{rel}: not a path of the package (spec §7.1)")
        if FORBIDDEN_SHIPPED_DIRS & set(parts[:-1]):
            errors.append(f"{rel}: scripts/, bin/, hooks/ and monitors/ are not allowed")
        if parts[-1] in FORBIDDEN_SHIPPED_FILES:
            errors.append(f"{rel}: MCP/LSP config is not allowed")
        if Path(rel).suffix not in SHIPPED_SUFFIXES:
            errors.append(f"{rel}: only .md, .json, .yaml files are shipped")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            errors.append(f"{rel}: not UTF-8 text")
            continue
        if KO_DIR not in "/" + rel and HANGUL_RE.search(text):
            errors.append(f"{rel}: Hangul outside references/ko/ (spec §6)")
    return errors


def crossref_violations(files: dict[str, bytes], names: list[str]) -> list[str]:
    """Every dia-* name mentioned exists, and no old skill name appears."""
    errors = []
    known = set(names)
    for rel, data in sorted(files.items()):
        if not rel.endswith((".md", ".yaml", ".json")):
            continue
        text = data.decode("utf-8")
        if rel.endswith(".json"):  # the values as a reader sees them: an escaped line break hides a name's start
            try:
                text = "\n".join(_json_strings(json.loads(text)))
            except json.JSONDecodeError:
                pass
        for lineno, line in enumerate(text.split("\n"), 1):
            where = rel if rel.endswith(".json") else f"{rel}:{lineno}"
            line = re.sub(r"https?://\S+", "", line)  # URLs are not skill references
            old = OLD_NAMES_RE.search(line)
            if old:
                errors.append(f"{where}: old skill name {old.group(0)!r}")
                line = OLD_NAMES_RE.sub("", line)
            for ref in SKILL_REF_RE.findall(line):
                if ref not in known:
                    errors.append(f"{where}: unknown skill {ref!r}")
    return errors


def _json_strings(value) -> list[str]:
    """Every string value of a parsed JSON document, in order; keys are not values."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _json_strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _json_strings(v)]
    return []


def marketplace_text() -> dict[str, bytes]:
    """The marketplace file as a user reads it at install: without `renames`, whose keys are retired plugin names."""
    try:
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}  # validate_marketplace reports it
    data.pop("renames", None)
    return {".claude-plugin/marketplace.json": json.dumps(data, ensure_ascii=False).encode()}


def selector_violations(files: dict[str, bytes]) -> list[str]:
    """No skill file offers a menu number after dia."""
    errors = []
    for rel, data in sorted(files.items()):
        if not rel.startswith("skills/"):
            continue
        for lineno, line in enumerate(data.decode("utf-8").split("\n"), 1):
            m = MENU_NUMBER_RE.search(line)
            if m:
                errors.append(f"{rel}:{lineno}: menu number {m.group(0)!r} (a skill is named by its name only)")
    return errors


def doc_files() -> dict[str, bytes]:
    return {rel: (ROOT / rel).read_bytes() for rel in DOC_PATHS if (ROOT / rel).is_file()}


def docs_violations(files: dict[str, bytes]) -> list[str]:
    """The READMEs and the site show no removed way to name a skill."""
    errors = []
    for rel, data in sorted(files.items()):
        for lineno, line in enumerate(data.decode("utf-8").split("\n"), 1):
            if rel.endswith(".md") and line.startswith(">"):
                continue  # recorded output is quoted as it was produced
            for pattern, what in DOC_RETIRED:
                m = pattern.search(line)
                if m:
                    errors.append(f"{rel}:{lineno}: {what} {m.group(0)!r} (docs name only the forms that work)")
    return errors


# ---------------------------------------------------------------- build


def _normalized(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def plugin_files(skills: list[Path]) -> dict[str, bytes]:
    """Keys are paths relative to the plugin folder."""
    files = {".claude-plugin/plugin.json": _normalized(MANIFEST), "README.md": _normalized(PLUGIN_README)}
    for skill_dir in skills:
        for f in sorted(skill_dir.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store":
                files[f"skills/{skill_dir.name}/{f.relative_to(skill_dir).as_posix()}"] = _normalized(f)
    return files


def plugin_name() -> str:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["name"]


def zip_bytes(files: dict[str, bytes]) -> bytes:
    top = plugin_name()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        for rel in sorted(files):
            info = zipfile.ZipInfo(f"{top}/{rel}", (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.create_system = 3  # unix; ZipInfo defaults to 0 on Windows
            info.external_attr = 0o644 << 16
            zf.writestr(info, files[rel])
    return buf.getvalue()


def _git(root: Path, *args: str, stdin: bytes | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], input=stdin, capture_output=True)


def git_base(root: Path = ROOT) -> tuple[str | None, str]:
    """(base commit, "") or (None, why the bump check cannot run). The base is
    `git merge-base HEAD origin/main`, or HEAD^1 when HEAD is on main: the branch main, or a
    detached HEAD that origin/main contains (CI's checkout of a push or a tag)."""
    try:
        top = _git(root, "rev-parse", "--show-toplevel")
    except FileNotFoundError:
        return None, "git not found"
    if top.returncode != 0 or Path(top.stdout.decode().strip()).resolve() != root.resolve():
        return None, f"{root} is not the top of a git work tree"
    if _git(root, "rev-parse", "--verify", "--quiet", "origin/main^{commit}").returncode != 0:
        return None, "no origin/main"
    head = _git(root, "rev-parse", "HEAD").stdout.decode().strip()
    mb = _git(root, "merge-base", "HEAD", "origin/main")
    if mb.returncode != 0:
        return None, "HEAD and origin/main have no merge base (a shallow clone needs fetch-depth: 0)"
    base = mb.stdout.decode().strip()
    branch = _git(root, "symbolic-ref", "--quiet", "--short", "HEAD").stdout.decode().strip()
    if base == head and branch in ("", "main"):  # HEAD is on main (or a tag of it): compare with its parent
        parent = _git(root, "rev-parse", "--verify", "--quiet", "HEAD^1")
        if parent.returncode != 0:
            return None, "HEAD is on main and has no parent in this clone"
        base = parent.stdout.decode().strip()
    return base, ""


def _shipped_sources(root: Path) -> list[str]:
    """Paths under SOURCE_PATHS in the work tree, tracked or untracked but not ignored."""
    out = _git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *SOURCE_PATHS)
    paths = {p for p in out.stdout.decode().split("\0") if p}
    return sorted(p for p in paths if (root / p).is_file() and "__pycache__" not in p and not p.endswith(".DS_Store"))


def changed_sources(root: Path, base: str) -> list[str]:
    """Shipped source paths whose blob differs from base, or that exist on one side only. The work
    tree is hashed by git, so its line-ending rules apply and uncommitted edits count."""
    now_paths = _shipped_sources(root)
    hashed = _git(root, "hash-object", "--stdin-paths", stdin="\n".join(now_paths).encode()).stdout.decode().split()
    now = dict(zip(now_paths, hashed))
    then = {}
    for entry in _git(root, "ls-tree", "-r", "-z", base, "--", *SOURCE_PATHS).stdout.decode().split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            then[path] = meta.split()[2]
    return sorted(p for p in set(now) | set(then) if now.get(p) != then.get(p))


def _git_text(root: Path, base: str, path: str) -> str | None:
    out = _git(root, "show", f"{base}:{path}")
    return out.stdout.decode("utf-8") if out.returncode == 0 else None


def _skill_version(text: str | None) -> str | None:
    try:
        return None if text is None else frontmatter(text)[1].get("version")
    except ValueError:
        return None


def _lower(now: str | None, then: str | None) -> bool:
    """Whether version `now` is below `then`, read as dotted numbers; False where either is not one."""
    pat = re.compile(r"\d+(\.\d+)*")
    if not (now and then and pat.fullmatch(now) and pat.fullmatch(then)):
        return False
    return [int(x) for x in now.split(".")] < [int(x) for x in then.split(".")]


def check_release(root: Path = ROOT) -> list[str]:
    """Changed shipped sources need a new plugin version, and a changed skill a new metadata.version."""
    base, why = git_base(root)
    if base is None:
        print(f"NOTE version check skipped: {why}")
        return []
    changed = changed_sources(root, base)
    if not changed:
        return []
    errors = []
    short = base[:9]
    version = json.loads((root / "plugin-manifest.json").read_text(encoding="utf-8")).get("version")
    try:
        base_version = json.loads(_git_text(root, base, "plugin-manifest.json") or "{}").get("version")
    except json.JSONDecodeError:
        base_version = None
    if version == base_version:
        errors.append(f"shipped files changed since {short} ({', '.join(changed[:5])}): "
                      f"plugin version is still {version}; bump it in plugin-manifest.json")
    elif _lower(version, base_version):
        errors.append(f"plugin version {version} is lower than {base_version} at {short}: a version only rises")
    for skill in sorted({p.split("/")[1] for p in changed if p.startswith("skills/") and p.count("/") >= 2}):
        md = root / "skills" / skill / "SKILL.md"
        if not md.is_file():
            continue  # a removed skill has no version to bump
        now = _skill_version(md.read_text(encoding="utf-8"))
        then = _skill_version(_git_text(root, base, f"skills/{skill}/SKILL.md"))
        if now == then:
            errors.append(f"skills/{skill}/ changed since {short}: metadata.version is still {now}; bump it in its SKILL.md")
        elif _lower(now, then):
            errors.append(f"skills/{skill}/: metadata.version {now} is lower than {then} at {short}: a version only rises")
    return errors


def check_generated(files: dict[str, bytes]) -> list[str]:
    """plugins/dia/ and the OpenAI zip match the source byte for byte, and releases/ holds nothing else (spec §9)."""
    errors = []
    out = PLUGINS / plugin_name()
    on_disk = {f.relative_to(out).as_posix(): f.read_bytes() for f in out.rglob("*") if f.is_file()} if out.is_dir() else {}
    if on_disk != files:
        stale = sorted(set(on_disk) ^ set(files)) + sorted(k for k in files if k in on_disk and on_disk[k] != files[k])
        errors.append(f"plugins/{plugin_name()}/ lags the source ({', '.join(stale[:5]) or 'missing'}): run tools/package.py")
    opath = DIST / OPENAI_ZIP_NAME
    if not opath.is_file() or opath.read_bytes() != zip_bytes(openai_files(files)):
        errors.append(f"releases/{OPENAI_ZIP_NAME} lags the source: run tools/package.py")
    extra = sorted(f.name for f in DIST.iterdir() if f.name != OPENAI_ZIP_NAME) if DIST.is_dir() else []
    if extra:
        errors.append(f"releases/ holds files that are not built: {', '.join(extra)}")
    return errors


def write_outputs(files: dict[str, bytes]) -> None:
    out = PLUGINS / plugin_name()
    if out.exists():
        for f in sorted(out.rglob("*"), reverse=True):
            f.unlink() if f.is_file() else f.rmdir()
    for rel, data in files.items():
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    DIST.mkdir(parents=True, exist_ok=True)
    (DIST / OPENAI_ZIP_NAME).write_bytes(zip_bytes(openai_files(files)))


def collect_errors(skills: list[Path], files: dict[str, bytes]) -> list[str]:
    names = [s.name for s in skills]
    return (
        validate_manifest()
        + validate_marketplace()
        + [e for s in skills for e in validate_skill(s)]
        + validate_names(names)
        + shipped_violations(files)
        + crossref_violations(files, names)
        + [f"openai zip: {e}" for e in crossref_violations(
            {k: v for k, v in openai_files(files).items() if k.startswith(".codex-plugin/")}, names)]
        + crossref_violations(marketplace_text(), names)
        + selector_violations(files)
        + docs_violations(doc_files())
        + [f"{rel}: missing, so the docs check cannot read it" for rel in DOC_PATHS if not (ROOT / rel).is_file()]
        + validate_plugin_readme(files)
        + validate_openai_interface(*openai_parts())
        + [f"openai zip: {e}" for e in shipped_violations(openai_files(files))]
    )


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__.strip())
        return 0
    unknown = [a for a in argv if a != "--check"]
    if unknown:  # a mistyped --check must not turn the check into a build that passes
        print("ERROR unknown argument %s; usage: python tools/package.py [--check]" % " ".join(unknown))
        return 2
    check_only = "--check" in argv
    skills = skill_dirs()
    files = plugin_files(skills)
    errors = collect_errors(skills, files)
    if not errors:
        if check_only:
            errors = check_release() + check_generated(files)
        else:
            for w in check_release():
                print("WARNING", w)  # the branch may build before its one version bump; --check fails on it
    for e in errors:
        print("ERROR", e)
    if errors:
        return 1
    for s in skills:
        print("ok", s.name)
    if not check_only:
        write_outputs(files)
        print(f"-> plugins/{plugin_name()}/ + releases/{OPENAI_ZIP_NAME}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
