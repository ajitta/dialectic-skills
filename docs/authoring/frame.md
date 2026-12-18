# Writing a skill text

Read this before a skill text is written anew or edited. Every sentence a model reads is written in the wording that the engine (claude-opus-5-5) understands and acts on most surely, in the terms of `vocabulary.md`, and held against the public guide (`skill-guide.md`). A text written anew is written whole, not patched, and released by the rule "A rewrite" in `judging.md`. An edit keeps the conditions below and is released by its own kind there. The current texts are written this way; read one beside this file.

## The frame

| Part | Holds |
|---|---|
| Opening paragraph | The purpose: what the user can decide or do after any run, then what the skill gives them that they would not otherwise have |
| What it works from | The sources, read themselves; this run's goal, quoted where the user said it and given as the engine's own interpretation where they did not |
| What it does | The method, numbered where the order matters, each condition in the sentence that orders the act |
| What it returns | The parts of the reply; each thing held back, defined, with the facts of the conversation that release it |
| Before it is returned | A few conditions of the reply that can be checked by reading it |
| When the user answers | Kept where the skill has it |

The terms are in `vocabulary.md`: one word for each concept across the skills, and the terms of art the engine already knows. Use a term where it names the concept the sentence means, and a term of art in place of a paraphrase of it, saying only what the skill does differently.

## Conditions every rewrite keeps

They come from runs (`docs/spec.md` §3 item 8).

1. **Carry every behaviour that runs put into the released text**, or name its dropping with the reason. Read the skill's records first: its batch reports (`C:/Users/ajitta/work/dia-probes/INDEX.md`), spec §3 item 8, and `git log -S"<its words>"` for where a sentence came from.
2. **A condition that holds a thing back or releases it is a fact of the conversation** (the user has replied; you were told that nobody will answer), **and it stands in the sentence that orders the act.** A sentence that points to "the condition below" does not hold. A sentence that only forbids leaves the handover unordered: say when the thing is given as well as when it is not.
3. **State a rule once.** The same rule in other words in a second place is a second rule, and a reader finds the case where the two disagree. The check before return repeats no rule of the method in new words.
4. **Define a thing that is held or given, and define it by its use.** The text to act on (then "the corrected wording"), defined as the target's changed text, let a message to a third person fall outside the hold; defined as the text the user needs in order to act, it falls inside.
5. **A definition does not repeat what another part already has to give.** "The course" defined as use it, change it or set it aside was the judgment, which the first reply owes at once.
6. **Say where a condition goes.** A blind reader did not understand "written in as its condition"; "into the step or sentence that depends on its answer" was read one way.
7. **No condition that printing a line can meet.** Not "may pass if marked", and not a closing sentence to "say so".
8. **Key a condition to the matter, not to what the model did.** "Where you put none" is met by not asking; "where there is nothing only they can answer" is not.
9. **A numbered order of the reply makes slots, and a model fills an empty slot.** Say for each part when it is absent. Keep an order only where it does work (in the five skills that judge and then ask, it holds the course behind the questions; spec §3 item 7).

## Not to be proposed again without new evidence

Each was refuted from the records or decided on purpose. A run on the engine that shows otherwise is new evidence; reading alone is not.

- Swapping one word for another where they name different concepts: the words in a text change what a model does (one word, "decides" for "settles", changed what a reply held back). `vocabulary.md` keeps such concepts apart.
- Releasing an edit that changes no behaviour on one review: readers of one model miss the same things, and a loss would seldom be seen in use.
- dia-skopos stating success criteria for the work it proposes: review lines that settled the work became limits on it in five runs of five.
- dia-techne dropping "how soon" (it is when the gain arrives, part of the goal's measure), choosing the way by what can be checked (it deepens a recorded fault), or stating beforehand what the output must hold (no difference in three runs).
- dia-regula widening Rule 2 to restrictions, or making a goal that names the output a new kind of breach (it would report every dia skill).
- Restating the ban on protections as a scoped rule: it swaps a checkable ban for two judgments.
- A ban on fixed labels or lists of cases as such: no run has shown a label doing harm or good. A form is judged by conditions 7 and 9, and a case added for a symptom by `judging.md`.
- Closing the forty sentences that read two ways and were left so on purpose (`C:/Users/ajitta/work/dia-probes/restate-all-2026-12-09/FORKS.md`).
- Bringing back the named experts and SCAMPER of dia-quaestio's question bank, taken out on purpose.

## Leads, not proposed

Noted from the essay and the review, with no fault seen; each waits for a run that shows a fault or a change of the skill it touches.

- dia-techne tells a prompt for another model to carry "the goal, the method of steps 2 to 4 and the check of step 5". Handing over the method scripts the steps, which the essay and dia-regula's own Lead advise against: such a prompt carries the goal, the boundaries, what done is and the check.
- dia-techne returns "how and when the user will see whether the goal was reached" but no threshold: what observation, by what measure, would show the work failed and should be dropped.
- dia-techne makes one thing. Where the criteria are known only on seeing, variants that really differ, with the user's reaction setting the criteria, would change what the skill returns.
- What "Before it is returned" does by itself has not been measured.

## How a rewrite is checked

1. Write the draft outside the repository, in the batch folder.
2. One independent review beside the released text, by a sub-agent given the records and none of the author's reasons, asked the two questions of `runs.md`, "Rules". Take its mends in its words, and have the same reviewer read them again.
3. One blind reading: a fresh reader given only the text reports each sentence it cannot act on with certainty. The result is a list of forks, not a score. Mend a sentence that reads two ways; leave a request for a default that no text can hold.
4. A run plan, refuted by a sub-agent before the owner is asked; then runs of each text on one task, read blind by a reader and a checker against a key first tried on recorded runs of the released text. The record says that an improvement is not shown, and names any gross loss; a loss does not hold back a rewritten set (`judging.md`, "A rewrite").
5. A sentence changed after the runs is reviewed again, and the commit says it was not run.

Whole batches to copy from: `C:/Users/ajitta/work/dia-probes/restate-all-2026-12-09/` (thirteen texts: `PLAN.md`, `lines.md`, `notes/<skill>.md`, `run_all.py`, `pack.py`, the reader and checker briefs, `REPORT.md`) and `restate-2026-12-08/` (one text, three runs a side).
