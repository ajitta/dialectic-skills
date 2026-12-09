# Writing a skill anew: the frame and what the first one taught

For the session that writes the next skill. The owner's instruction (2026-12-08): every sentence a model reads is written in the wording the engine (`AGENTS.md`, "Runs") understands and acts on most surely, taking up the terms of `terms.md`, the public guide (`skill-guide-audit.md`) and the essay (`ambition-and-checks.md`). That is why a text is written anew and not patched. The rule it is released by is "A rewrite" in `AGENTS.md`. dia-adjudicate 6.0.0 was the first, and every text of plugin 7.0.0 is one: read one beside this file.

## The frame

| Part | Holds |
|---|---|
| Opening paragraph | The purpose: what the user can decide or do after any run, then what the skill gives that they would not otherwise have |
| What it works from | The sources, read themselves; this run's goal, quoted where the user said it and given as the engine's own interpretation where they did not |
| What it does | The method, numbered where the order matters, each condition in the sentence that orders the act |
| What it returns | The parts of the reply; each thing held back, defined, with the facts of the conversation that release it |
| Before it is returned | A few conditions of the reply that can be checked by reading it |
| When the user answers | Kept where the skill has it |

A word of `terms.md` is taken where it names the thing, never by replacement: in several skills "what rests on the claim" or "what it has to carry" is a decision that can fall, and "goal" would change what the skill asks for.

## Conditions every rewrite keeps

From the run records (`docs/spec.md` §3 item 8) and from the first rewrite:

1. **Every behaviour that runs put into the released text is carried**, or its dropping is named with the reason. Read the skill's records first: its batch reports (`C:/Users/ajitta/work/dia-probes/INDEX.md`), spec §3 item 8, its rows at the tag `v5.4.2`.
2. **A condition that holds a thing back or releases it is a fact of the conversation** (the user has replied; you were told that nobody will answer) **and stands in the sentence that orders the act.** A sentence that points to "the condition below" does not hold, and a sentence that only forbids leaves the handover unordered: say when the thing is given as well as when it is not.
3. **A rule is stated once.** The same rule in other words in a second place is a second rule, and a reader finds the case where the two disagree. The check list repeats no rule of the method in new words.
4. **A thing that is held or given is defined, and by its use.** "The corrected wording" defined as the target's changed text let a message to a third person fall outside the hold; defined as the text the user needs in order to act, it is inside.
5. **A definition must not repeat what another part already has to give.** "The course" defined as use it, change it or set it aside was the judgment, which the first reply owes at once.
6. **Say where a condition goes.** "Written in as its condition" was not understood by a blind reader; "into the step or sentence that depends on its answer" was read one way.
7. **No condition that printing a line can meet.** A check-list line that let a recalled ruling pass "if marked", and a closing sentence to "say so", were both cut.
8. **Key a condition to the matter, not to what the model did.** "Where you put none" is met by not asking; "where there is nothing only they can answer" is not.
9. **A numbered order of the reply makes slots, and a model fills an empty slot.** Say for each part when it is absent. The order is kept only where it does work (in dia-adjudicate it holds the course behind the questions; spec §3 item 7).

## How a rewrite is checked

1. The draft is written outside the repository, in the batch folder.
2. One independent review beside the released text, by a sub-agent given the records and none of the author's reasons, asked the two questions of `AGENTS.md`, "Runs". Its mends are taken in its words and the same reviewer reads them again.
3. One blind reading: a fresh reader given only the text reports each sentence it cannot act on with certainty. It is a list of forks, not a score (the released dia-adjudicate drew 29 reports, its first draft 31). A sentence that reads two ways is mended; a request for a default no text can hold is left.
4. A run plan, refuted by a sub-agent before the owner is asked, then runs of each text on one task, read blind by a reader and a checker against a key tried first on recorded runs of the released text. No gross loss, and the record says that an improvement is not shown.
5. A sentence changed after the runs is reviewed again and the commit says that it was not run.

The whole of the first one, to copy from: `C:/Users/ajitta/work/dia-probes/restate-2026-12-08/` (`PLAN.md`, `lines.md`, `run_r.py`, `pack.py`, the three reviews, `REPORT.md`).

## Not yet decided

- Which skill is next. The session's order: the four that share dia-adjudicate's sentences on holding back (dia-reductio, dia-warrant, dia-conjecture, dia-counterplan); dia-skopos and dia-techne; dia-regula; the rest; dia-elenchus last.
- How many runs a side the later ones get. The first got three in each of two cells because it also carried this frame.
- Where tasks and keys live so that they outlast their dates: outside the public repository (the session's recommendation) or in a private one.
- dia-regula is where these conditions are to end up, as what it reviews a text against, when it is written anew. Until then this file holds them.
- What "Before it is returned" does by itself has not been measured.
