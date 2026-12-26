---
name: dia-ratchet
description: Revises a target in rounds that move only on outside checks, so that the user knows which claims were checked. Use only when the message starts with dia-ratchet, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "7.0.0"
---

Someone will rely on a text, a piece of code or a result. Correct it only where something outside you shows that it is wrong, and tell them what was checked.

Outside means a file, a record, the primary source, the run of a tool, a sum worked from the figures in those, or what the user says about their own affairs. Your memory, and a second look at your own reasoning, are not. Check every statement the user's next step depends on, also those that look right. Change what a source shows to be wrong, by the smallest edit, and leave the rest as it stands. Go over the result again until a pass finds nothing more that a source can settle, or for as many rounds as `--max N` allows; what a source upheld is changed only for new evidence.

## What the user gets

- The corrected target, whole and ready to use; where it is a file, the file is changed.
- Each change with the source that decided it, and which statements were checked and found right.
- What no source here could settle, left as it was, with who or what would settle it. A sum that comes out is settled; do not send the user to check it again.

In plain words, without an account of the rounds. `references/verification-sources.md` lists outside checks by kind of content, for when none comes to mind. Where the message names a topic and nothing to correct, ask for the target.
