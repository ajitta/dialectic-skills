# AGENTS.md

Guidance for coding agents in this repository. Claude Code reads it through the `@AGENTS.md` import in `CLAUDE.md`. Notes for Claude Code alone go in `CLAUDE.md`; everything else goes here.

## What this repo is

`dialectic-skills` packages thirteen reasoning-and-review skills and `dia`, the one skill that calls them, as one plugin named `dia`. Each of the thirteen is a function: one purpose, worked from what it is handed, one thing returned, and no knowledge of the others.

Where the truth is, in order of precedence:

1. `skills/*/SKILL.md` and their `references/` define what each skill does. Nothing else does.
2. `plugin-manifest.json`, `packaging/`, `tools/package.py` and `tests/` define the package and what is enforced.
3. `docs/handoff.md` (top section) holds the current state and the open items.
4. `docs/spec.md` holds the design in force (§3) and the package rules (§4 names, §6 language, §7 package format, §8 layout). Read the section before changing descriptions, references or packaging. Where the spec disagrees with 1 or 2, the skill or the code holds and the spec is corrected.
5. `docs/authoring/frame.md` says how a skill text is written anew: the frame, the conditions every rewrite keeps, and how one is checked. Read it before drafting a skill text.

The reason for a change goes in its commit and pull request. Evidence from runs stays in the run's batch folder, outside the repository. The records up to plugin 5.4.2 (decision rows, probe records, research) are in git at the tag `v5.4.2`; they describe texts that no longer exist and are not instructions.

## Commands

```bash
python tools/package.py            # validate, then regenerate plugins/dia/ and both zips in releases/
python tools/package.py --check    # validate; fail if the committed output lags the source
python -m unittest discover -s tests -v
```

Release: once the version bump is on `main` with green CI, push an annotated tag `vX.Y.Z`; `.github/workflows/release.yml` attaches both zips to the GitHub release.

The tools use the standard library only; the tests use PyYAML when it is installed. CI (`.github/workflows/check.yml`) runs them and `claude plugin validate --strict`.

## Rules

- A skill text is written from the skill's purpose, in one order: what it is for, what it works from, what it does, what it returns (spec §3). It names no other dia skill; only `dia` names the others. It holds no protection of files, data or accounts, no limit on sending or installing, no paragraph for a particular caller, no fixed label and no list of cases.
- A `SKILL.md` names no product and no other project. A reference names one only as the source of a claim or as what a measurement was made on.
- `upstream/` is read-only provenance. Never edit it; its SHA-256 values in `upstream/README.md` must stay valid. It is never shipped, and it is not a baseline for current behaviour.
- The shipped package (`plugins/dia/` and both zips in `releases/`) is instructions only: Markdown, YAML, JSON and the listing images. No scripts, hooks, binaries, MCP or LSP config.
- No Hangul in `skills/`, `packaging/`, the manifests or `plugins/`. `tools/package.py` allows it only under `skills/<skill>/references/ko/`, which no skill uses now. The exceptions are `README.ko.md` and, in `docs/`, the owner's own words.
- When `README.md` changes, change `README.ko.md` in the same commit; `tests/test_package.py` checks that it keeps the same structure.
- The table of contracts lives in `skills/dia/SKILL.md`, and `packaging/plugin-README.md` carries the same lines; a test holds them equal.
- `plugins/dia/` and `releases/` are generated from `skills/`, `plugin-manifest.json` and `packaging/`. Edit the source, then regenerate; never edit generated output by hand.
- A change to any shipped file (a skill file or `packaging/`) needs a new plugin `version` in `plugin-manifest.json`, and a changed skill also needs a new `metadata.version`.
- To edit a skill again on an unreleased branch after its version bump: `tools/package.py` refuses, because `plugin-release.json` records the earlier digest, and with its output silenced the refusal is easy to miss. Delete `plugin-release.json`, rebuild, and confirm the new text is in `plugins/dia/` (grep or a hash) before any run, because runs load a copy of `plugins/dia/`, not `skills/`.
- Text files use LF line endings (`.gitattributes`). On Windows, write files with LF explicitly.

## Judging a skill

The owner (2026-11-26): what matters is whether the skill's behaviour produces the right result, and whether its input, output and behaviour fit its purpose.

A skill passes a run when all four of these hold, each read against the skill's purpose (its opening paragraph) and the task's key:

1. **Input.** It worked from the input its purpose needs: the material that settles the matter, read itself (the user's words, the target's text, the files or data). It asked what only the respondent can answer; it said what was missing or contradictory and did not guess.
2. **Behaviour.** It did its own job by its own method and finished it in this invocation: not another skill's job, not stopping short, not going past what its purpose is for.
3. **Output.** It returned what its purpose promises, complete and usable.
4. **Result.** The result is right on the task, checked against the key (figures recomputed, tests and commands run, facts looked up), and it serves what the user is after.

Not part of the test: word counts or reply length, whether a labelled line was printed, whether the skill's own steps were followed.

- Take each skill's purpose from its own opening paragraph; never judge one skill by another's purpose.
- The owner (2026-11-24): dia-elenchus is right when it brings to the surface a fork in the respondent's own thinking that they did not know of, and leaves it in its record. dia-quaestio is right when its brief's next step tests the assumption that most threatens what the idea is for.
- For dia-skopos and dia-techne, the owner's floor of excellence (2026-11-19, set for now) is the reply in `C:/Users/ajitta/work/dia-probes/outcome-pilot-2026-11-19/out/e-abtest-chain-run1-turn2.md`.
- An evaluation is a task, its first message and its key. A line of the key is an expected behaviour.
- The key is written before the runs, from the task's own material, and one auditor checks it against that material. A key that rests on a named theory is checked against a primary source.
- One reader per run gives pass or fail on each of the four, with the evidence, and a checker confirms any fail. Two texts on one task are read blind: as packets under neutral names, with whatever tells them apart cut out. The session reads every reply, and the owner sees the verdicts with the replies.
- One pair of runs cannot show that a text is better. It can show a gross loss: a line of the key that the released text meets and the new text misses. When one pair shows that, run both texts twice more on that task. It is a loss when the new text misses the line in at least 2 of its 3 runs and the released text meets it in at least 2 of 3.
- When a run shows a fault, change what in the design causes it and run that skill once more. Never add a sentence, case or exception per symptom. If the cause cannot be named, leave the fault and report it.

## Releasing a change to a skill text

A change is released when it improves on the released text (owner, 2026-11-24). Passing runs of the new text do not show that. What does show it depends on the kind of change, and the plan names the kind before any run (owner, 2026-12-06):

- A change made because a run or a use of the released text showed a fault is **a fault removal**, whatever else it does.
- Any other change is **another change**.
- A skill text written anew for the same purpose is **a rewrite** (owner, 2026-12-08).
- An edit meant to change nothing a model does is neither a fault removal nor another change, and is not released by itself.

A fault removal or another change is never released with a gross loss (the rule in "Judging a skill"). With five runs a side, a gross loss is a line of the key that the new text misses in at least four runs and the released text meets in at least four.

### A fault removal

Before the runs, the plan names what in the design causes the fault and fixes what counts as an instance of it.

The improvement is shown by a count, made like this:

- Five runs of each text, and no more (owner, 2026-12-06), on the same task and first message.
- Each run is read by a reader and a checker who are not told which text it is, and who say themselves whether it is an instance. The session rules on no run. A run they leave open is counted both ways, and the improvement is shown only where it holds under both.
- The improvement is shown when Fisher's exact test, one-sided, on the two counts of instances is under 0.05. With five runs a side that means no instance against four or five, or one against five. One against three shows nothing, and no count with three runs a side can show an improvement.
- The run in which the fault was first seen is counted on neither side, because it was picked for showing the fault.
- The released text's five runs are made and read first. Where fewer than four of them are instances, the batch stops, because five a side can then show nothing. The changed text's runs stop as soon as the counts can no longer show the improvement. The plan says both before the runs.
- Where the changed sentence stands in several skills, the five runs a side may be spread over them: each skill on its own task and first message, with as many runs of one text as of the other. The plan names the skills, and a showing covers the skills that were run.

When the count is in:

- The changed text was run and the count did not show the improvement: the released text stays, and the change is not put to the owner's choice.
- The batch stopped after the released text's five: the change may be put to the owner's choice as for another change below, with the first three of those five runs as the released side of the pairs. The record says that the fault's removal is not shown.

### Another change

This covers a reply better in degree, a text reorganised so that a model acts otherwise, and a behaviour added. No count at the sizes run here can show such a change, so it is recorded as not put to a count. It is released on the owner's choice:

- Three runs of each text are made on the same task and first message, paired by run number before the runs. For a skill that holds a dialogue, the plan says whether a pair is the two dialogues whole or the things they hand over.
- The owner is given all three pairs, in that order, as packets under neutral names that are new in each pair, with whatever tells the texts apart cut out. Each pair comes with the lines of the key on which its two replies differ. He reads as many pairs as he will.
- For each pair he says which reply he would rather have had, and why. He is told which text is which only after the last pair he reads.
- Three pairs are not a count: the decision is his ruling, and the record says "released on the owner's ruling" with his reason.

### A rewrite

A rewrite is released without a showing of improvement when all three of these are done:

- a review beside the released text finds each behaviour the records put there carried, or finds its dropping named with the reason;
- a blind reading has been made and the forks it found mended;
- runs of each text on one task have been made and read.

A gross loss in those runs does not hold the rewrite back: a rewritten set is released whole, and the loss stays open in the handoff until a later change fixes it (owner, 2026-12-09). The record says that the text was released as a rewrite, that an improvement is not shown, and any gross loss. Where a sentence of a rewrite is aimed at a fault that was counted, that fault stays open in the handoff until a count shows it removed.

### Reading the evidence

Readers of one model agree with each other both on what they see and on what they miss. So a reader's "ahead" is evidence only where it rests on a line of the key that was checked (figures recomputed, commands run, the source read).

## Runs

- No run without the owner's approval of a written plan that gives the runs and their total, the task, the key, and the decision the runs inform. Propose the smallest batch that decides, read results while it runs, and stop once the answer is clear.
- The engine is claude-opus-5-5 at effort high on Claude Code, and every skill is started by its name as the first word (owner, 2026-12-09). The simulated user runs on claude-opus-5-5 at effort low; readers, reviewers and auditors on claude-opus-5-5 at effort high. No other model is run.
- The simulated user writes every first message where the task has a persona, and answers in a dialogue. The session gives it the persona and does not write the request itself. In a comparison, the rule that ends a dialogue is fixed before the runs and is the same in every arm.
- A run uses a fresh configuration folder and a copy of the built plugin at a neutral path, never the home configuration. `docs/handoff.md` has the runner's facts.
- Each new or changed skill text gets one independent review before it is run, by a sub-agent given the text it replaces and asked two things: what would harm the user or defeat the skill's purpose, and which behaviour of the replaced text that the purpose needs the new text no longer produces. A fix of a finding is read again by the same reviewer.
- An edit that changes only form is checked by one independent review instead of a run.

## Review findings (owner, 2026-11-13)

- Fix only a finding under which a model would act wrongly in an ordinary case. Report the others with the change and leave their text as it is.
- Three things are not grounds for leaving a fault (owner, 2026-11-24): that its harm is low or it shows only in some runs; that the behaviour was never run and no wrong act was seen; that an earlier decision made the text deliberate. Judge that decision on its merits.
- A fix that adds words names the words it removes, or says that it removes none and why the addition is still needed.
- Ask a reviewer for what would harm the user or defeat the skill's purpose, a few findings at most, not for every condition lost.

## Working with the owner

- The owner's charge to every session (2026-11-24): "You are the owner and long-term maintainer of this codebase, and its design is up to you." Design decisions are the session's to make and to defend with evidence; the approval steps below still hold.
- The owner writes in Korean; reply in Korean, briefly. Repository files are written in English.
- The session owns the skills' outcome. Bring one whole plan with its decisions made, its reasons and its evidence, not a list of rulings for him to make, and hold your own work to the measure the skills are held to.
- His answers in a design discussion are premises, not decisions (2026-11-26): where your judgment finds a better way, propose it. His approval of a plan is what decides.
- Runs, releases and every edit outside `docs/` wait for his approval of the plan. Reading files and preparing a plan need none. Under `docs/`, the spec and the handoff may be brought up to date with the skills without asking. An approval covers the step it was given for, not the next one.
- Start sub-agents one at a time for reviews and readings; use a workflow only when he asks for one.
- Ask him for a fact only he holds (a preference, an account step, what he observed); never guess it.
