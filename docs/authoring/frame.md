# Writing a skill text

Read this before a skill text is written anew or edited. Every sentence a model reads is written in the wording that the engine (claude-opus-5-6) understands and acts on most surely, in the terms of `vocabulary.md`, and held against Anthropic's guides (`glossary.md`). A text written anew is written whole, not patched, and released by the rule "A rewrite" in `judging.md`. An edit keeps the conditions below and is released by its own kind there. The current texts are written this way; read one beside this file. dia-emend shows how little a text can hold: four sentences, each there for the purpose or for a fault a run showed.

## The rule

**A sentence stays only when a run shows that the engine does not do the thing without it, or when the skill's purpose needs it.** To find out, run the same request without the skill and read what comes. A sentence that says what the engine does anyway can cost the user: taken together, the replies of the texts before 9.0.0 were chosen less often than the replies to the plain request, with about as many points found (`docs/spec.md` §3 item 8). Those runs compared whole texts, so they do not say which sentence did it.

## The frame

| Part | Holds |
|---|---|
| The purpose, in two sentences | Who comes with what ("Someone relies on a claim about every case"), and what the skill does about it |
| Where to look | What the engine does not look at by itself: the step, the case or the statement on which the matter turns, what counts as a finding and what does not. A method the engine knows is named, not explained |
| What the user gets | The answer and the finished thing first, this skill's own finished thing named; what is still open as a condition in the step or the sentence it affects; plain words, and no account of the method unless the user asks |
| How an answer changes the judgment | Where the skill judges or waits for the user's word: what moves it, and what does not |

A dialogue skill has its stance and its record in place of the last two. The terms are in `vocabulary.md`: one word for each concept across the skills, and the terms of art the engine already knows. Use a term where it names the concept the sentence means, saying only what the skill does differently.

## Conditions every rewrite keeps

1. **Drop a behaviour that runs put into the released text only by name**, with the run in which the engine shows it without the sentence, or the reason why the purpose no longer needs it. Read the skill's records first: its batch reports (`C:/Users/ajitta/work/dia-probes/INDEX.md`), spec §3 items 8 and 9, and `git log -S"<its words>"` for where a sentence came from.
2. **A condition is a fact of the conversation, and it stands in the sentence that orders the act** (the user approves; nobody will answer). A sentence that points to "the condition below" does not hold.
3. **State a rule once.** The same rule in other words in a second place is a second rule, and a reader finds the case where the two disagree.
4. **Say where an open point goes:** into the step or the sentence that depends on its answer.
5. **No condition that printing a line can meet.** Not "may pass if marked", and not a closing sentence to "say so".
6. **Key a condition to the matter, not to what the model did.** "Where you found nothing" is met by not looking; "where nothing needs changing" is not.
7. **A list of the parts of a reply makes slots, and a model fills an empty slot and names it.** Say what the user gets and what comes first; leave the rest of the order to the engine. The record of a dialogue is the exception.

## Not to be proposed again without new evidence

Each was refuted from the records or decided on purpose. A run on the engine that shows otherwise is new evidence; reading alone is not.

- Bringing back what the runs behind 9.0.0 took out: a reply in fixed, named parts; the course and the finished thing held until the user has replied; an account of the method in the reply; an explanation of a method the engine knows; a list of checks before return; cases and reasons for what the engine does anyway.
- Bringing back what spec §3 item 3 took out of the texts: dia-skopos's stop before changing what the request does not point to, dia-techne's backup copy of a file, dia-emend's case of no draft, dia-negative's `--target`, dia-adjudicate's second run in a separate agent, dia-regula's review by a subagent, dia-warrant's questioning mode, a menu of skills, and the panel's workflows.
- Taking out the sentence that what is written for the user to send says no more than the material shows: a draft without it lost the behaviour.
- Swapping one word for another where they name different concepts: the words in a text change what a model does. `vocabulary.md` keeps such concepts apart.
- dia-skopos stating success criteria for the work it proposes: review lines that settled the work became limits on it in five runs of five.
- dia-techne choosing the way by what can be checked (it deepens a recorded fault), or stating beforehand what the output must hold (no difference in three runs).
- dia-regula reporting a restriction read too widely as it reports a permission, or a goal that names the output (it would report every dia skill).
- Restating the ban on protections as a scoped rule: it swaps a checkable ban for two judgments.
- Bringing back the named experts and SCAMPER of dia-quaestio's question bank, taken out on purpose.

## Leads, not proposed

Noted from reading, with no fault seen; each waits for a run that shows a fault or a change of the skill it touches.

- dia-techne makes one thing. Where the criteria are known only on seeing, variants that really differ, with the user's reaction setting the criteria, would change what the skill returns.
- Which of the cuts of 9.0.0 made the difference is not known; a cut sentence that a run shows to be missed goes back alone.

## How a rewrite is checked

1. Write the draft outside the repository, in the batch folder.
2. One independent review beside the released text, by a subagent given the records and none of the author's reasons, asked the two questions of `runs.md`, "Rules". Each finding comes with a message on which the text would go wrong. Run it before a sentence is added for it: of the 43 findings on the drafts of 9.0.0, each run twice, four came at all. Mend what comes, and have the same reviewer read the mend again.
3. One blind reading: a fresh reader given only the text reports each sentence it cannot act on with certainty. The result is a list of forks, not a score. Mend a sentence that reads two ways; leave a request for a default that no text can hold.
4. The regression gate of `judging.md` on every rewritten skill, and the runs beside the plain request that `judging.md` asks of a rewrite.
5. A sentence changed after these is reviewed again, and the commit says it was not run.

The briefs for the review and the blind reading: `C:/Users/ajitta/work/dia-probes/restate-all-2026-12-09/`.
