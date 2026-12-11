# The public skill-authoring guide: checklist and audit

Source: Anthropic, "Skill authoring best practices", https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, read whole on 2026-12-08 and again on 2026-12-09. Audited: plugin `dia` 7.0.0 (`skills/`, fourteen skills, eleven reference files). Restated, not quoted.

**Where it is used.** A session writing a skill anew holds the draft against the checklist of §2 and the conditions of §3. What waits for which change is in §4; the owner approved that order on 2026-12-09. The audit of 6.1.0 that this replaces is in git at `3144d9f`.

## 1. The core

1. **The context window is shared.** Only the name and description of every skill are always loaded; the body loads when the skill starts and other files when read. Write only what the model does not already know, and make each paragraph earn its place.
2. **Match freedom to fragility.** Prose guidance where several approaches work; a pattern with parameters where one is preferred; an exact script where a step is fragile or its order fixed.
3. **The description is how a skill is found.** It says what the skill does and when to use it, in the third person, with the words a request would contain. At most 1,024 characters, no XML tags; the name at most 64, lowercase letters, digits and hyphens, without `anthropic` or `claude`.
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
| 1 | `name` at most 64 characters, lowercase letters, digits, hyphens, no reserved word | Meets | Checked by `tools/package.py`; the longest is `dia-counterplan`, 15 characters |
| 2 | `description` non-empty, at most 1,024 characters, no XML | Meets | 237 to 446 characters |
| 3 | Description says what the skill does | Meets | First sentence of each |
| 4 | Description says when to use it, with the terms a request would contain | Differs by decision | Each says "Use only when the message starts with <name>, or when the skill is invoked by name". The guide wants a description that lets the model pick the skill from a request's content; these forbid exactly that. Reason on record: a dialogue skill that starts on a request that merely sounds like it takes the conversation over, and a shorter gate did let such a request load a skill (`docs/spec.md` §3) |
| 5 | Third person, no "I" or "you" | Meets | None in any description |
| 6 | Names follow one pattern and say what the skill does (gerund preferred) | Differs by decision | One pattern (`dia-` and a term of art). A name must not be a word of ordinary requests, because a first word starts a skill |

### Structure

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 7 | Body under 500 lines | Meets | 51 to 127 lines (about 1,100 to 2,700 words) |
| 8 | Detail that only some paths need is in separate files | Meets | Theory, patterns, question bank, verification methods, evidence |
| 9 | File references one level deep | Meets | Every reference is named from its `SKILL.md`; no reference points to another |
| 10 | A pointer says when to open the file | Meets | "for when the user asks about the method", "before your first premise question", "open that file before you call any change measured" |
| 11 | Reference files over 100 lines open with a contents list | Meets (plugin 7.1.1) | `skills/dia-regula/references/evidence.md`, 167 lines, has none; the other ten are under 100. The 6.1.0 audit set it for when dia-regula was written anew; dia-regula 5.0.0 (plugin 7.0.0) was, and the list was not added |
| 12 | Files named for their content, forward slashes | Meets | No backslash path in `skills/` |
| 13 | Scripts, packages, qualified tool names | Not applicable | The package is instructions only |

### Content

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 14 | Only what the model does not already know | Meets in the main | Bodies hold method and conditions; theory sits in references. Not audited sentence by sentence |
| 15 | Freedom matched to fragility | Meets | High freedom throughout; numbered steps where the order is fixed |
| 16 | No time-sensitive information | Meets in bodies | `evidence.md` names models beside its measurements. That is a record of what was measured and does not steer the model |
| 17 | One term per thing, within a skill | Meets (plugin 7.1.1); was a miss in one skill | dia-techne: its description says "for the outcome it serves" (the goal), its body names the goal "goal" and uses "outcome" (line 46) for what does happen. The `dia` table, `packaging/plugin-README.md` and `README.md` use "outcome" for the goal as well. Across skills (not a guide item): "result" is the goal in dia-skopos and the output in dia-techne (`terms.md` §5) |
| 18 | Examples concrete | Meets | Where one stands it is a worked one (dia-counterplan's contrary, dia-warrant's trial, dia-elenchus's retrospective). Most rules carry none by design: one example narrows a rule whose method the model should work out (dia-regula's Lead) |
| 19 | A default with a way out, not a list of options | Meets | |
| 20 | Workflows have clear steps | Meets | Numbered where order matters, prose where it does not |
| 21 | A check-and-fix loop where quality matters | Meets | All fourteen end with a check of the reply ("Before it is returned"; in `dia`, before a brief is sent as well). Under 6.1.0 five had one. What the check does by itself is not measured (`frame.md`) |

### Evaluation

| # | Item | Verdict | Evidence |
|---|---|---|---|
| 22 | At least three evaluations per skill, written before the text | Misses | None in the repository. Tasks and keys live in batch folders outside it, mostly one task a skill (dia-warrant has two) |
| 23 | A baseline without the skill | Misses for thirteen | Measured for dia-techne only (2026-12-02). The 7.0.0 runs compared the new text with the released one, not with no skill |
| 24 | Tested on every model the skill is meant for | Differs by decision | The engine is claude-opus-5-5 alone (owner, 2026-12-09), and 7.0.0 was run on it. The marketplace is public and an OpenAI zip is shipped; no run has been made on any other model |
| 25 | Tested in real use | Meets in part | The handoff counts the owner's use; dia-elenchus and dia-quaestio have no record of use |
| 26 | Iterate against the baseline and the evaluations | Meets in part | Iteration is against the released text (`AGENTS.md`), not a baseline without the skill |
| 27 | Navigation observed | Meets in part | Runs record which files were opened |

## 3. Restated in the engine's own words

The owner's instruction (2026-12-08; `frame.md`): every sentence is written in the wording the engine understands and acts on most surely, so a text is written anew and not patched. Audit of 7.0.0:

- **Written anew.** Sentences carried word for word from 6.2.0: 0 to 7 % in twelve skills. dia-adjudicate 100 %, because it was written anew in 6.2.0 and not touched in 7.0.0. `dia` 12 % of sentences (36 % of words), mostly the table that has to equal `packaging/plugin-README.md`.
- **By the engine.** The 7.0.0 commit is co-authored by Claude Opus 5.5 and its runs were on claude-opus-5-5, the engine that reads it.
- **The frame.** All fourteen open with the purpose and follow the order of `frame.md`.
- **Forks.** The blind readings found 78 sentences that read two ways; 38 were closed, and 40 stay by the owner's ruling of 2026-12-09 (`C:/Users/ajitta/work/dia-probes/restate-all-2026-12-09/FORKS.md`). They are not proposed again without new evidence.
- **Not in that list**, found on 2026-12-09 by a reading of the session (one reader of the engine's model, not blind). No wrong act has been seen from any of them:
  1. `skills/dia/SKILL.md` lines 35 and 43 state the same rule (the judge is not told that nobody will answer where the user can reply) in two wordings; `frame.md` condition 3. The two agree today.
  2. dia-techne's "outcome" in two senses (item 17).
  3. dia-adjudicate's reply part 3 ("Where your ruling may be wrong") does not say when it is absent; `frame.md` condition 9.
  4. Sentences heavy to parse: dia-quaestio line 35 (three nested clauses: "The parts that a reply which only answers or adds does not dispute stand as the working thesis"); dia-emend line 24 (three cases in one paragraph, against dia-regula's own Structure item on rules with more than two cases).

## 4. What follows

Made on 2026-12-11 at the owner's request ("지금 했으면 좋겠어"), in plugin 7.1.1, as edits of form checked by one independent review instead of a run: item 11 (the contents list), item 17 and §3 item 2 (dia-techne's "goal", with the `dia` table, `packaging/plugin-README.md`, both READMEs, the manifest and the OpenAI interface), §3 item 1 (`dia`'s second wording now points to step 4), §3 item 4 (dia-quaestio's sentence, dia-emend's three cases as sub-items). §3 item 3 (dia-adjudicate's part 3 with no absence clause) is not form; the part stood in all five recorded replies of 2026-12-10, so it waits for the skill's next rewrite (handoff). Released in 7.1.1 on the owner's ruling ("지금 병합"), against the rule that a form-only edit is not released by itself (`AGENTS.md`).

Evaluations with a baseline (items 22, 23) wait on where tasks and keys are kept (`frame.md`, "Not yet decided"), which is the owner's to decide.

One statement in the guide bears on dia-regula: models write the skill format without help, so a skill is not needed to teach the format. dia-regula's worth is in what the format does not give (where a condition sits, how wide a scope word reads, a reason per instruction, one name per thing). A list of format limits belongs in a short reference, opened when the text under review is a skill, and not in its rules.
