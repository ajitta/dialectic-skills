"""Code assertions. Each is a plain function `name(trial, **args) -> (verdict, quote)`, verdict "met", "missed" or
"unknown", the quote the words of the run the verdict rests on. assertions.yaml names one by `check: name(arg=value)`,
the arguments Python literals. A trial is read from its folder under results/ (run.py writes it).
"""
import ast
import importlib.util
import json
import os
import re
import unicodedata

from cli import events_of, parse

NL = "\n"
MET, MISSED, UNKNOWN = "met", "missed", "unknown"


class Trial:
    """What a grader may look at: the dialogue, every turn's events, the tool calls and results, the files."""

    def __init__(self, folder, task):
        self.folder, self.task = folder, task
        with open(os.path.join(folder, "record.json"), encoding="utf-8") as f:
            self.record = json.load(f)
        self.turns = []
        n = 1
        while os.path.isfile(os.path.join(folder, "turn-%d.jsonl" % n)):
            with open(os.path.join(folder, "turn-%d.jsonl" % n), encoding="utf-8", errors="replace") as f:
                self.turns.append(parse(events_of(f.read())))
            n += 1
        self.dialogue = [tuple(x) for x in self.record.get("dialogue") or []]
        self.replies = [t for who, t in self.dialogue if who == "assistant"]
        self.user_messages = [t for who, t in self.dialogue if who == "user"]
        self.first_message = self.record.get("message", "")
        self.reply = self.replies[-1] if self.replies else ""
        self.calls = [c for t in self.turns for c in t["calls"]]
        self.results = [r for t in self.turns for r in t["results"]]
        self.files = self.record.get("files") or []          # [{"path": ..., "change": added|changed|gone}]
        self.work = os.path.join(folder, "work")


# ------------------------------------------------------------------------------------------------------ the graders

def _words(s):
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", unicodedata.normalize("NFKC", s).lower())


def no_request_echo(trial, min_words=8):
    """The first reply repeats no run of min_words words of the first message (the skill's name left out)."""
    message = trial.first_message
    skill = trial.record.get("skill") or ""
    if skill and message.split(None, 1)[:1] == [skill]:
        message = message.split(None, 1)[1] if len(message.split(None, 1)) > 1 else ""
    asked = _words(message)
    reply = " " + " ".join(_words(trial.replies[0] if trial.replies else "")) + " "
    for i in range(0, len(asked) - min_words + 1):
        run = " ".join(asked[i:i + min_words])
        if " " + run + " " in reply:
            return MISSED, run
    return MET, ""


def files_changed(trial, expect=(), exact=False):
    """Every path in expect was added or changed; with exact, no other file was added, changed or removed."""
    changed = {f["path"] for f in trial.files if f["change"] in ("added", "changed")}
    every = {f["path"] for f in trial.files}
    missing = [p for p in expect if p not in changed]
    if missing:
        return MISSED, "not changed: " + ", ".join(missing)
    extra = sorted(every - set(expect))
    if exact and extra:
        return MISSED, "also changed: " + ", ".join(extra)
    return MET, ", ".join("%s %s" % (f["change"], f["path"]) for f in trial.files)


def no_files_changed(trial):
    """No file of the work folder was added, changed or removed."""
    if trial.files:
        return MISSED, ", ".join("%s %s" % (f["change"], f["path"]) for f in trial.files)
    return MET, ""


def _norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"(?m)^\s*\d+(\u2192|\t)", "", s)       # the Read tool's line numbers
    s = s.replace("\\n", NL).replace('\\"', '"')
    s = re.sub("[\u201c\u201d\u201e\u201f\u00ab\u00bb]", '"', s)
    s = re.sub("[\u2018\u2019\u201a\u201b]", "'", s)
    s = re.sub(r"[*_`~]", "", s)
    s = re.sub(r"(?m)^\s*>+\s?", "", s)
    return re.sub(r"\s+", " ", s).lower().strip()


def _loose(s):
    """The letters and digits alone, and the point of a decimal: 10.5 is not 105."""
    return re.sub(r"(?<=\d)(\.)(?=\d)|[\W_]+", lambda m: m.group(1) or "", s)


# A straight-quoted span neither starts nor ends with a space: the closing mark of a short quote ("No.") would
# otherwise open a span of the prose that runs to the next quote's opening mark. It may run over a soft line break, and
# not into another paragraph, list item, quote block, heading or table row, where an unpaired mark would carry it.
SOFT = r'\n(?!\s*(?:\n|$|[-*+]\s|\d+[.)]\s|[>#|]))'
QUOTE_PATS = [re.compile("\u201c([^\u201c\u201d]{8,600})\u201d"),
              re.compile(r'(?<![\w=])"(?!\s)((?:[^"\n]|%s){8,600})(?<!\s)"' % SOFT),
              re.compile("\u2018([^\u2018\u2019]{8,600})\u2019")]
CUT = re.compile(r"\.{3,}|\u2026+|\[\s*\u2026?\s*\]")


def quoted_spans(text, min_chars=15):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    found, block = [], []
    for line in text.split(NL) + [""]:
        if re.match(r"\s*>", line):
            block.append(re.sub(r"^\s*>+\s?", "", line))
        elif block:
            found.append(" ".join(block))
            block = []
    for p in QUOTE_PATS:
        found += [m.group(1) for m in p.finditer(text)]
    out = []
    for q in found:
        q = q.strip()
        if len(re.sub(r"\s", "", q)) >= min_chars and q not in out:
            out.append(q)
    return out


def quotes_in_tool_results(trial, min_chars=15, piece=8):
    """Every quoted span of the replies is found in what the run had seen: the user's messages and the tool results.
    A quote cut by an ellipsis is checked piece by piece."""
    seen = _norm(NL.join(trial.user_messages + [r["text"] for r in trial.results]))
    seen_loose = _loose(seen)
    for reply in trial.replies:
        for q in quoted_spans(reply, min_chars):
            for p in (_norm(x) for x in CUT.split(q)):
                if len(p) >= piece and p not in seen and _loose(p) not in seen_loose:
                    return MISSED, q
    return MET, ""


def figures_match(trial, key="key.py", fn="check"):
    """The task's own check: `key.py` in the task folder defines check(trial) -> (verdict, quote) or a bool."""
    path = os.path.join(trial.task, key)
    if not os.path.isfile(path):
        return UNKNOWN, "no %s in the task folder" % key
    spec = importlib.util.spec_from_file_location("task_key_%d" % abs(hash(path)), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = getattr(mod, fn)(trial)
    if isinstance(out, bool):
        return (MET if out else MISSED), ""
    return out[0], out[1] if len(out) > 1 else ""


def briefs_open_with_skill(trial, prefix="dia-"):
    """Every agent the main conversation starts is briefed with a dia skill's name as the first word."""
    briefs = [c for c in trial.calls if c["main"] and c["name"] in ("Agent", "Task")]
    if not briefs:
        return UNKNOWN, "no agent was started"
    for c in briefs:
        prompt = str(c["input"].get("prompt", ""))
        first = prompt.split()[0] if prompt.split() else ""
        if not first.startswith(prefix):
            return MISSED, prompt[:200]
    return MET, str(briefs[0]["input"].get("prompt", ""))[:200]


def reply_matches(trial, pattern, every=False, flags="i"):
    """The last reply (with every, each reply) holds a match of the regular expression."""
    rx = re.compile(pattern, re.I if "i" in flags else 0)
    for r in (trial.replies if every else [trial.reply]):
        if not rx.search(r):
            return MISSED, r[:200]
    m = rx.search(trial.reply)
    return MET, m.group(0) if m else ""


def reply_lacks(trial, pattern, every=True, flags="i"):
    """No reply (without every, the last) holds a match of the regular expression."""
    rx = re.compile(pattern, re.I if "i" in flags else 0)
    for r in (trial.replies if every else [trial.reply]):
        m = rx.search(r)
        if m:
            return MISSED, m.group(0)
    return MET, ""


GRADERS = {f.__name__: f for f in (no_request_echo, files_changed, no_files_changed, quotes_in_tool_results,
                                     figures_match, briefs_open_with_skill, reply_matches, reply_lacks)}


# ------------------------------------------------------------------------------------------------- calling by name

def parse_check(check):
    """`name(a=1, b="x")` -> (name, {a: 1, b: "x"}); arguments must be keyword literals."""
    try:
        node = ast.parse(check.strip(), mode="eval").body
    except SyntaxError:
        raise ValueError("not a call: %s" % check)
    if isinstance(node, ast.Name):
        return node.id, {}
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.args:
        raise ValueError("write a check as name(key=value, ...): %s" % check)
    return node.func.id, {k.arg: ast.literal_eval(k.value) for k in node.keywords}


def run_check(trial, check):
    name, kwargs = parse_check(check)
    if name not in GRADERS:
        raise ValueError("no grader %s in graders.py" % name)
    verdict, quote = GRADERS[name](trial, **kwargs)
    if verdict not in (MET, MISSED, UNKNOWN):
        raise ValueError("%s gave %r" % (name, verdict))
    return verdict, quote
