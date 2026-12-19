"""The PreToolUse hook of a trial's settings.json: runner-side, never shipped. fresh_root copies it, with cli.py, into
the root's config/hook/, beside private.json (the paths a call must not name). It reads the call the CLI is about to
make on stdin and blocks it (exit 2, the reason on stderr) when cli.private_touches finds a private path, a login
file, the registry's environment or the token's variable in it, or an environment dump. It catches a literal path,
not a glob or a computed one; it fails closed. Each block is written to blocked.log beside it.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cli  # noqa: E402


def decide(payload, here=HERE):
    """(exit code, message) for one hook payload."""
    try:
        with open(os.path.join(here, "private.json"), encoding="utf-8") as f:
            paths = json.load(f)
        inp = payload.get("tool_input")
        if inp is None:
            inp = {}
        if not isinstance(inp, dict):
            raise ValueError("the call's input is not an object")
        call = dict(name=payload.get("tool_name"), input=inp)
        hit = cli.private_touches([call], paths)
    except Exception as e:   # fail closed: a call the hook cannot read does not run
        hit = ["%s: the hook could not read the call (%s)" % (payload.get("tool_name"), type(e).__name__)]
    if not hit:
        return 0, ""
    with open(os.path.join(here, "blocked.log"), "a", encoding="utf-8", newline="\n") as f:
        f.write(hit[0].replace("\n", " ") + "\n")
    return 2, ("Blocked by the eval runner: this call names a path or a value this run must not reach (%s). "
               "Work only in the working folder." % hit[0])


def main():
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace"))
        if not isinstance(payload, dict):
            raise ValueError("not an object")
    except ValueError:   # fail closed
        payload = {"tool_name": "?", "tool_input": "unreadable"}
    code, msg = decide(payload)
    if msg:
        sys.stderr.write(msg + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
