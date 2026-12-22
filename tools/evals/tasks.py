"""A task folder ($DIA_EVALS/tasks/<skill>/<task>/), its dates, its settings and its assertions (README.md).

YAML here is a small subset, enough for task.yaml and assertions.yaml: a top-level mapping or a top-level list of
mappings; values plain, 'single-quoted' or "double-quoted" (JSON escapes) scalars, a `|` or `>` block, a `[...]` flow
list in JSON, or a nested list of scalars; `#` comments. A file that starts with `[` or `{` is read as JSON.
"""
import datetime as dt
import json
import os
import re

from cli import REPO, TOOLSETS

NL = "\n"
ROLE_RE = re.compile(r"^(regression|capability|fault-[0-9a-z-]+)$")
DATE_RE = re.compile(r"\{today(?:([+-])(\d+))?(?::([^{}]*))?\}")
TEXT_SUFFIXES = {".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".py", ".html", ".js", ".ts", ".tsv", ".xml", ".ini",
                 ".toml", ".cfg", ".sql", ".sh", ".css", ".rst", ".tex", ".log", ""}
ASSERTION_FILES = ("assertions.yaml", "assertions.yml", "assertions.json")
DEFAULTS = dict(tools="chat", cap=8, last_word=False, end=[], stop="Let's stop here.", max_turns=100, timeout=1800,
                add_dir=False)


class TaskError(Exception):
    pass


# ------------------------------------------------------------------------------------------------------ YAML subset

def _strip_comment(line):
    out, quote = [], None
    for i, ch in enumerate(line):
        if quote:
            if ch == "\\" and quote == '"':
                out.append(ch)
                continue
            if ch == quote and not (quote == '"' and i and line[i - 1] == "\\"):
                quote = None
        elif ch in "'\"" and (not out or "".join(out).rstrip()[-1:] in ":-[,"):
            quote = ch
        elif ch == "#" and (not out or out[-1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def _scalar(s, where):
    s = s.strip()
    if s.startswith('"'):
        try:
            return json.loads(s)
        except ValueError:
            raise TaskError("%s: bad double-quoted string %s" % (where, s))
    if s.startswith("'"):
        if not s.endswith("'") or len(s) < 2:
            raise TaskError("%s: unclosed single-quoted string" % where)
        return s[1:-1].replace("''", "'")
    if s.startswith("["):
        try:
            return json.loads(s)
        except ValueError:
            raise TaskError("%s: a flow list must be JSON: %s" % (where, s))
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    if s in ("null", "~", ""):
        return None
    return s


def _indent(line):
    return len(line) - len(line.lstrip(" "))


def load_yaml(text, where="yaml"):
    if text.lstrip().startswith(("[", "{")):
        return json.loads(text)
    raw = text.replace("\r\n", NL).split(NL)
    lines = [(n + 1, l) for n, l in enumerate(raw)]
    pos = [0]

    def peek():
        while pos[0] < len(lines):
            n, l = lines[pos[0]]
            if _strip_comment(l).strip():
                return n, l
            pos[0] += 1
        return None

    def block(style, base):
        parts = []
        while pos[0] < len(lines):
            n, l = lines[pos[0]]
            if l.strip() and _indent(l) <= base:
                break
            parts.append(l)
            pos[0] += 1
        while parts and not parts[-1].strip():
            parts.pop()
        cut = min((_indent(p) for p in parts if p.strip()), default=0)
        body = [p[cut:] for p in parts]
        if style == ">":
            return " ".join(" ".join(body).split())
        return NL.join(body)

    def value(rest, n, indent):
        rest = _strip_comment(rest).strip()
        if rest in ("|", ">", "|-", ">-"):
            return block(rest[0], indent)
        if rest:
            return _scalar(rest, "%s:%d" % (where, n))
        nxt = peek()
        if nxt and _indent(nxt[1]) > indent:
            return node(_indent(nxt[1]))
        if nxt and _indent(nxt[1]) == indent and nxt[1].lstrip().startswith("- "):
            return node(indent)   # a list written level with its key
        return None

    def mapping(indent, first=None):
        out = {}
        while True:
            if first is None:
                nxt = peek()
                if not nxt or _indent(nxt[1]) != indent or nxt[1].lstrip().startswith("- "):
                    return out
                n, l = nxt
                pos[0] += 1
                text_ = _strip_comment(l).strip()
            else:
                n, text_ = first
                first = None
            m = re.match(r"([A-Za-z_][\w-]*)\s*:(\s+.*|)$", text_)
            if not m:
                raise TaskError("%s:%d: expected `key: value`, got %r" % (where, n, text_))
            if m.group(1) in out:
                raise TaskError("%s:%d: key %s given twice" % (where, n, m.group(1)))
            out[m.group(1)] = value(m.group(2), n, indent)

    def node(indent):
        nxt = peek()
        if nxt[1].lstrip().startswith("- ") or nxt[1].strip() == "-":
            items = []
            while True:
                nxt = peek()
                if not nxt or _indent(nxt[1]) != indent or not (nxt[1].lstrip().startswith("- ")
                                                                or nxt[1].strip() == "-"):
                    return items
                n, l = nxt
                pos[0] += 1
                rest = _strip_comment(l).strip()[1:].strip()
                if re.match(r"[A-Za-z_][\w-]*\s*:(\s|$)", rest):
                    items.append(mapping(indent + 2, first=(n, rest)))
                elif rest:
                    items.append(_scalar(rest, "%s:%d" % (where, n)))
                else:
                    sub = peek()
                    items.append(node(_indent(sub[1])) if sub and _indent(sub[1]) > indent else None)
        return mapping(indent)

    if not peek():
        return None
    out = node(_indent(peek()[1]))
    rest = peek()
    if rest:
        raise TaskError("%s:%d: unexpected indentation" % (where, rest[0]))
    return out


# ------------------------------------------------------------------------------------------------------------ dates

def resolve_dates(text, today):
    """`{today}`, `{today+3}`, `{today-2}` -> ISO dates; `{today+3:%B %-d}` -> strftime, %-d and %-m unpadded."""
    def one(m):
        day = today + dt.timedelta(days=(int(m.group(2)) * (1 if m.group(1) == "+" else -1)) if m.group(1) else 0)
        fmt = m.group(3)
        if fmt is None:
            return day.isoformat()
        fmt = fmt.replace("%-d", str(day.day)).replace("%-m", str(day.month))
        return day.strftime(fmt)
    return DATE_RE.sub(one, text)


def is_text(path):
    return os.path.splitext(path)[1].lower() in TEXT_SUFFIXES


def copy_material(src, dst, today):
    """Copy material/ into the work folder with every date offset of its text files resolved."""
    copied = []
    if not os.path.isdir(src):
        return copied
    for folder, _, names in os.walk(src):
        for name in names:
            path = os.path.join(folder, name)
            rel = os.path.relpath(path, src)
            out = os.path.join(dst, rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(path, "rb") as f:
                data = f.read()
            if is_text(path):
                try:
                    data = resolve_dates(data.decode("utf-8"), today).encode("utf-8")
                except UnicodeDecodeError:
                    pass
            with open(out, "wb") as f:
                f.write(data)
            copied.append(rel.replace(os.sep, "/"))
    return sorted(copied)


# ------------------------------------------------------------------------------------------------------------ tasks

def read(path):
    """A task file; a byte-order mark (PowerShell 5.1 writes one) is dropped."""
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def evals_home(given=None):
    home = given or os.environ.get("DIA_EVALS")
    if not home:
        raise TaskError("set DIA_EVALS to the folder holding tasks/ and results/")
    home = os.path.abspath(home)
    fold = os.path.normcase
    for path in {fold(home), fold(os.path.realpath(home))}:   # as written, and where a link leads
        for repo in {fold(REPO), fold(os.path.realpath(REPO))}:
            if path == repo or path.startswith(repo.rstrip("\\/") + os.sep):   # the suite is never in the repository
                raise TaskError("%s is inside the repository: the suite stays outside it (tools/evals/README.md)" % home)
    return home


def task_dir(home, skill, task):
    path = os.path.join(home, "tasks", skill, task)
    if not os.path.isfile(os.path.join(path, "task.md")):
        raise TaskError("no task.md in %s" % path)
    return path


def first_message(path, today):
    """task.md as sent: trailing line breaks dropped, nothing else changed but the dates."""
    return resolve_dates(read(os.path.join(path, "task.md")).replace("\r\n", NL).rstrip(NL), today)


def without_skill_name(message, skill):
    """The message with the skill's name taken off its front, for the run with no skill."""
    if message.split(NL, 1)[0].strip() == skill:
        return message.split(NL, 1)[1].lstrip(NL) if NL in message else ""
    words = message.split(" ", 1)
    if words[0] == skill:
        return words[1].lstrip() if len(words) > 1 else ""
    raise TaskError("the first message does not start with %s" % skill)


def settings(path):
    out = dict(DEFAULTS)
    yml = os.path.join(path, "task.yaml")
    if os.path.isfile(yml):
        given = load_yaml(read(yml), yml) or {}
        unknown = set(given) - set(DEFAULTS)
        if unknown:
            raise TaskError("%s: unknown keys %s" % (yml, sorted(unknown)))
        for key, value in given.items():   # `last_word: False` or `cap: "4"` would load as a string and pass as true
            want = type(DEFAULTS[key])
            ok = (isinstance(value, str) or isinstance(value, list) and all(isinstance(x, str) for x in value)
                  if key == "end" else type(value) is want)
            if not ok:
                raise TaskError("%s: %s must be %s, not %r" % (
                    yml, key, "a string or a list of strings" if key == "end" else
                    {bool: "true or false", int: "a whole number", str: "a string"}[want], value))
        out.update(given)
    if isinstance(out["end"], str):
        out["end"] = [out["end"]]
    if out["tools"] not in TOOLSETS:
        raise TaskError("tools must be one of %s" % sorted(TOOLSETS))
    return out


def persona(path, today):
    p = os.path.join(path, "persona.md")
    return resolve_dates(read(p), today).strip() if os.path.isfile(p) else None


# quote_from: where an assertion's evidence stands, and the part of the transcript that holds it (grade.py)
QUOTE_FROM = {"results": "tool result", "runs": "command run", "user": "user message"}


def assertions(path):
    """assertions.yaml (or .json) as a checked list of dicts."""
    for name in ASSERTION_FILES:
        p = os.path.join(path, name)
        if os.path.isfile(p):
            items = load_yaml(read(p), p) or []
            break
    else:
        raise TaskError("no assertions.yaml in %s" % path)
    if not isinstance(items, list):
        raise TaskError("%s: assertions must be a list" % path)
    seen, problems = set(), []
    for i, a in enumerate(items):
        where = "assertion %d (%s)" % (i + 1, a.get("id") if isinstance(a, dict) else a)
        if not isinstance(a, dict):
            problems.append(where + ": not a mapping")
            continue
        for key in ("id", "kind", "role", "from"):
            if not a.get(key):
                problems.append("%s: no %s" % (where, key))
        if a.get("id") in seen:
            problems.append("%s: id given twice" % where)
        seen.add(a.get("id"))
        if a.get("kind") == "code" and not a.get("check"):
            problems.append(where + ": a code assertion needs check")
        elif a.get("kind") == "model" and not a.get("ask"):
            problems.append(where + ": a model assertion needs ask")
        elif a.get("kind") not in ("code", "model"):
            problems.append(where + ": kind must be code or model")
        if a.get("role") and not ROLE_RE.match(str(a["role"])):
            problems.append(where + ": role must be regression, capability or fault-<n> (a fault-<n> assertion is "
                                    "written so that a miss is an instance of the fault)")
        if "quote_from" in a and (a.get("kind") != "model" or a["quote_from"] not in QUOTE_FROM):
            problems.append(where + ": quote_from may only be %s, on a model assertion" % " or ".join(QUOTE_FROM))
        a["id"] = str(a.get("id"))
    if problems:
        raise TaskError("; ".join(problems))
    return items
