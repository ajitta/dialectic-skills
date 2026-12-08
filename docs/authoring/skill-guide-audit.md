# The public skill-authoring guide: checklist and audit

Source: Anthropic, "Skill authoring best practices", https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, read whole on 2026-12-08. Audited: plugin `dia` 6.1.0 (`skills/`, fourteen skills, eleven reference files). Restated, not quoted.

**Where it is used (2026-12-09).** The audit is of plugin 6.1.0 and was not made again for 6.2.0. Nothing in it has changed a shipped file yet. Its two misses stand: the contents list of `skills/dia-regula/references/evidence.md`, to be added when dia-regula is written anew, and evaluations with a baseline, which wait on where tasks and keys are kept (`frame.md`, "Not yet decided"). A session writing a skill anew holds the draft against the checklist of §2.

## 1. The core

1. **The context window is shared.** Only the name and description of every skill are always loaded; the body loads when the skill starts and other files when read. Write only what the model does not already know, and make each paragraph earn its place.
2. **Match freedom to fragility.** Prose guidance where several approaches work; a pattern with parameters where one is preferred; an exact script where a step is fragile or its order fixed.
3. **The description is how a skill is found.** It says what the skill does and when to use it, in the third person, with the words a request would contain. At most 1,024 characters; the name at most 64, lowercase letters, digits and hyphens.
4. **Progressive disclosure.** The body is an overview under 500 lines that points to files. Pointers go one level deep, because a file reached through another file may be read only in part. A reference file over 100 lines opens with a contents list.
5. **Feedback loops.** For work where quality matters: do, check against something, fix, repeat. Complex work gets clear steps.
6. **Content.** No information that goes out of date. One term per thing. Examples that are concrete. A default with one way out, not a menu of options. Forward slashes in paths.
7. **Evaluations first.** Find what the model gets wrong without the skill, write at least three cases with their expected behaviours, measure the baseline, write the least text that passes, iterate. Evaluations are the source of truth. Test on every model the skill is meant for, and in real use.
8. **Develop with two instances.** One helps write the skill; a fresh one uses it on real tasks; what the second gets wrong goes back to the first. Watch how the model moves through the files: what it never opens, what it opens repeatedly.

## 2. Checklist and result

Verdicts: **meets**, **differs by decision** (a recorded choice of this repository, with its reason), **misses**.

### Discovery and metadata

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 1 | `name` at most 64 characters, lowercase letters, digits, hyphens, no reserved word | Meets | Checked by `tools/package.py`; longest is `dia-counterplan` |
| 2 | `description` non-empty, at most 1,024 characters | Meets | 237 to 446 characters |
| 3 | Description says what the skill does | Meets | First sentence of each |
| 4 | Description says when to use it, with the terms a request would contain | Differs by decision | Each says "Use only when the message starts with <name>, or when the skill is invoked by name". The guide wants a description that lets the model pick the skill from a request's content; these forbid exactly that. Reason on record: the owner's concern is a skill starting by itself, a dialogue skill that starts on a request that merely sounds like it takes the conversation over, and a shorter gate did let such a request load a skill (`docs/spec.md` §3) |
| 5 | Third person, no "I" or "you" | Meets | All begin with a verb and name no person, as the guide's own examples do |
| 6 | Names follow one pattern and say what the skill does | Differs by decision | One pattern (`dia-` and a term of art). The names do not describe the activity in plain words, by a ruling: a name must not be a word of ordinary requests, because a first word starts a skill |

### Structure

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 7 | Body under 500 lines | Meets | 33 to 94 lines; the spec's own limit is 200 |
| 8 | Detail that only some paths need is in separate files | Meets | Theory, patterns, question bank, verification methods, evidence |
| 9 | File references one level deep | Meets | Every reference is named from its `SKILL.md`; no reference points to another |
| 10 | A pointer says when to open the file | Meets | "for when the user asks about the method", "before your first premise question", "open that file before calling a change measured" |
| 11 | Reference files over 100 lines open with a contents list | Misses | `skills/dia-regula/references/evidence.md` is 167 lines with none. The other ten are under 100. Known since 2026-12-06; a plan to add the list alone was refused under the release rule (`docs/handoff.md`) |
| 12 | Files named for their content, forward slashes | Meets | No backslash in `skills/` |
| 13 | No scripts that defer errors, no unlisted dependencies, qualified tool names | Not applicable | The package is instructions only |

### Content

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 14 | Only what the model does not already know | Meets in the main | The bodies hold method and conditions, and theory sits in references. Not audited sentence by sentence |
| 15 | Freedom matched to fragility | Meets | High freedom throughout; the fixed sequences are the ones with a fixed order (dia-elenchus's six steps, dia-ratchet's round, the caller's five steps) |
| 16 | No time-sensitive information | Meets in bodies, misses in one reference | `evidence.md` names model versions and a command-line tool's version as the record of what was measured. That is dated evidence and has to say what it was measured on; it does not steer the model |
| 17 | One term per thing, throughout a skill | Meets | Within each skill the terms hold, which is what the guide asks. Across skills they do not (this repository's own concern, not a guide item): "result" is the goal in dia-skopos and the output in dia-techne, and the table in `skills/dia/SKILL.md` uses "what it is for" both for a skill's purpose and for a target's goal. See `docs/authoring/terms.md` §5 |
| 18 | Examples concrete | Meets | Where an example stands it is a worked one (dia-elenchus's numbered contradiction, dia-counterplan's contrary, dia-warrant's one-line argument). Most rules carry none, by design: a single example narrows a rule whose method the model should work out |
| 19 | A default with a way out, not a list of options | Meets | |
| 20 | Workflows have clear steps | Meets | Numbered where order matters, prose where it does not |
| 21 | A check-and-fix loop where quality matters | Meets in five, absent in the rest | dia-techne (the check), dia-ratchet (the rounds), dia-emend (one revision held against what the draft is for), dia-regula (its own check before return), dia-conjecture (a repaired claim is put to the cases again). The other judging skills and the two dialogue skills return without a stated check of the reply. Whether adding one helps is a question for a run, not for this audit (`docs/authoring/terms.md` §6) |

### Evaluation

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 22 | At least three evaluations per skill, written before the text | Misses | No evaluation is in the repository. Tasks, keys and runs live in batch folders outside it; several tasks carry dates that have lapsed; only dia-warrant has a second task (`docs/handoff.md`, "Not run") |
| 23 | A baseline without the skill | Misses for thirteen | Measured for dia-techne only (2026-12-02) |
| 24 | Tested on every model the skill is meant for | Meets | One model is meant, claude-fable-5-2, and it is the one run |
| 25 | Tested in real use | Meets in part | The handoff counts the owner's use of `dia` and eight of the thirteen, and says dia-elenchus and dia-quaestio have no record of use |
| 26 | Iterate against the baseline and the evaluations | Meets in part | The guide asks for iteration against a baseline, not for a showing over the last text; that bar is this repository's own. By it, `dia` 1.1.0 was shown on a count, and no 6.0.0 text is shown to beat its 5.4.2 text (`docs/handoff.md`) |
| 27 | Navigation observed | Meets in part | Runs record which files were opened; that a reference opens only when the body names the occasion came from them |

## 3. What follows

Two misses against the guide remain: the contents list (11) and evaluations with a baseline (22, 23). Two differences are kept on their reasons (4, 6). Item 21 is a candidate change, not a miss. An independent review of the first plan for these (2026-12-08) left little standing: the contents list goes in with the next change of dia-regula, as the handoff already says, and where evaluations are kept is for the owner to decide, since the repository is public (`frame.md`, "Not yet decided"; what was refuted is in `refuted.md`).

One statement in the guide bears on dia-regula: models write the skill format without help, so a skill is not needed to teach the format. dia-regula's worth is in what the format does not give (where a condition sits, how wide a scope word reads, a reason per instruction, one name per thing). A list of format limits belongs in a short reference, opened when the text under review is a skill, and not in its rules.
