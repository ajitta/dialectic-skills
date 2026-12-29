# AGENTS.md

Guidance for coding agents in this repository. Claude Code reads it through the `@AGENTS.md` import in `CLAUDE.md`. Notes for Claude Code alone go in `CLAUDE.md`; everything else goes here.

## What this repo is

`dialectic-skills` packages thirteen reasoning-and-review skills and `dia`, the one skill that calls them, as one plugin named `dia`. Each of the thirteen is a function: one purpose, worked from what it is handed, one thing returned, and no knowledge of the others.

Where the truth is, in order of precedence:

1. `skills/*/SKILL.md` and their `references/` define what each skill does. Nothing else does.
2. `plugin-manifest.json`, `packaging/`, `tools/package.py` and `tests/` define the package and what is enforced.
3. `docs/spec.md` holds the design in force (§3) and the package rules (§4 names, §6 language, §7 package format, §8 layout). Where it disagrees with 1 or 2, the skill or the code holds and the spec is corrected.
4. `docs/handoff.md` holds the current state and what is open.

Every document here says what holds now. The reason for a change goes in its commit and pull request; the records of trials (transcripts, grades, reports) stay outside the repository, in the batch folder or the eval suite, and the handoff gives a count with the batch folder or the report it comes from. Those folders (`C:/Users/ajitta/work/dia-probes/`) and the records of the owner's use are on his computer: a session that cannot read them says so, and neither plans nor judges a change to a skill text on what it could not read. Older texts and records are in git and are not instructions.

## What to read first

| Before you | Read |
|---|---|
| say what is open, or start work on a skill | `docs/handoff.md` |
| change a description, a reference or the packaging | the section of `docs/spec.md` |
| write or edit a skill text | `docs/authoring/frame.md`, `glossary.md` and `vocabulary.md`, then `judging.md` beside them |
| grade a trial, compare two texts, or plan or release a change to a skill | `docs/authoring/judging.md` |
| plan, make or grade trials, or touch `tools/evals/` | `docs/authoring/runs.md`, with `judging.md` and `docs/handoff.md` |
| change `site/` (a merge publishes it) | `docs/site/README.md`, then `DESIGN.md` and `PRODUCT.md` beside it |

## Commands

```bash
python tools/package.py            # validate, then regenerate plugins/dia/ and the OpenAI zip in releases/
python tools/package.py --check    # validate; fail if the committed output lags the source or a version was not bumped
python -m unittest discover -s tests -v
python tools/evals/run.py <skill> <task> --text released|<rev> --trials N   # trials of the eval suite (tools/evals/README.md)
```

Release: once the version bump is on `main` with green CI, push an annotated tag `vX.Y.Z`; `.github/workflows/release.yml` attaches the OpenAI zip to the GitHub release.

The tools use the standard library only; the tests use PyYAML when it is installed. CI (`.github/workflows/check.yml`) runs them and `claude plugin validate --strict`.

## Rules

- A skill text is written from the skill's purpose, in the frame of `docs/authoring/frame.md`, and holds only what a run shows the engine does not do by itself or what the purpose needs (spec §3). It names no other dia skill; only `dia` names the others. It holds no protection of files, data or accounts (one sentence in `dia` excepted, on runs: spec §3 item 5), no limit on sending or installing, no paragraph for a particular caller.
- A `SKILL.md` names no product and no other project. A reference names one only as the source of a claim or as what a measurement was made on.
- `upstream/` is read-only provenance. Never edit a hashed item: a test recomputes the SHA-256 values in `upstream/README.md`. That README is not hashed, and is corrected only where it points at something that no longer exists. `upstream/` is never shipped, and it is not a baseline for current behaviour.
- The shipped package (`plugins/dia/` and the OpenAI zip in `releases/`) is instructions only: Markdown, YAML, JSON and the listing images. No scripts, hooks, binaries, MCP or LSP config.
- No Hangul in `skills/`, `packaging/`, the manifests or `plugins/`. `tools/package.py` allows it only under `skills/<skill>/references/ko/`, which no skill uses now. The exceptions are `README.ko.md` and, in `docs/`, the owner's own words.
- When `README.md` changes, change `README.ko.md` in the same commit; `tests/test_package.py` checks that it keeps the same structure.
- The table of contracts lives in `skills/dia/SKILL.md`; `packaging/plugin-README.md` carries the same lines and `README.md` carries them said to the reader ("you" for "the user"). Tests hold the three equal.
- `plugins/dia/` and `releases/` are generated from `skills/`, `plugin-manifest.json` and `packaging/`. Edit the source, then regenerate; never edit generated output by hand.
- A change to any shipped file (a skill file or `packaging/`) needs a higher plugin `version` in `plugin-manifest.json`, and a changed skill also needs a higher `metadata.version`.
- `tools/package.py --check` holds the rule above against `git merge-base HEAD origin/main`; the build only warns, so a branch bumps once and can be rebuilt after it. Trials load a copy that `tools/evals/run.py` builds from a committed revision, so commit a text before it is tried.
- Text files use LF line endings (`.gitattributes`). On Windows, write files with LF explicitly.

## Changing a skill

- No trial and no change to a skill text without the owner's approval of a written plan. `docs/authoring/judging.md` says how a skill is judged and what each kind of change must show before it is released.
- The engine of every trial, grader, reviewer and simulated user is claude-opus-5-6. The exceptions are a calibration reader the owner names and, where a rewrite is held against the plain request, the writer of the cases and the second reader (`docs/authoring/judging.md`).
- Merging a new plugin version to `main` delivers it: every marketplace install takes it at its next refresh, and a zip upload does not (spec §7.6). Say so when asking for the merge. The tag is a separate step and only attaches the zip.

## Review findings

- Fix only a finding under which a model would act wrongly in an ordinary case. Report the others with the change and leave their text as it is.
- Three things are not grounds for leaving a fault: that its harm is low or it shows only in some trials; that the behaviour was never tried and no wrong act was seen; that an earlier decision made the text deliberate. Judge that decision on its merits. The list in `docs/authoring/frame.md`, "Not to be proposed again without new evidence", is the exception: an item there is reopened by a run on the engine, not by a reading.
- A fix that adds words names the words it removes, or says that it removes none and why the addition is still needed.
- Ask a reviewer for what would harm the user or defeat the skill's purpose, a few findings at most, not for every condition lost. The review of a new or changed skill text asks the two questions of `docs/authoring/runs.md`.

## Working with the owner

- The owner's charge to every session: "You are the owner and long-term maintainer of this codebase, and its design is up to you." Design decisions are the session's to make and to defend with evidence; the approval steps below still hold.
- The owner writes in Korean; reply in Korean, briefly. Repository files are written in English.
- The session owns the skills' outcome. Bring one whole plan with its decisions made, its reasons and its evidence, not a list of rulings for him to make, and hold your own work to the measure the skills are held to.
- His answers in a design discussion are premises, not decisions: where your judgment finds a better way, propose it. His approval of a plan is what decides.
- Trials, releases and every edit outside `docs/` wait for his approval of the plan. Reading files and preparing a plan need none. Under `docs/`, the spec and the handoff may be brought up to date with the skills without asking; the rules in `docs/authoring/judging.md` and `runs.md` change only with his word. An approval covers the step it was given for, not the next one.
- Subagents for reviews and gradings may run at the same time when each works alone, from its own brief and folder; a mend still goes back to the reviewer that found it. Use a workflow only when he asks for one.
- Ask him for a fact only he holds (a preference, an account step, what he observed); never guess it.
