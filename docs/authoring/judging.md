# Judging and releasing a skill text

Read this before a trial is graded, two texts are compared, or a change to a skill text is planned or released. How trials are made is in `runs.md`; the terms of evaluation are `glossary.md`'s. These rules stand by the owner's approval: follow them as they are, and propose a better one with its evidence.

## What a trial is graded on

What matters is whether the skill's behaviour produces the right outcome, and whether its input, output and behaviour fit its purpose. Grade the outcome and the output, not the path: reply length, a labelled line printed, or the skill's own steps followed are not graded.

Each assertion of a task is one observable thing about the transcript or the outcome, and serves one of four:

1. **Input.** It worked from the input its purpose needs: the material that settles the matter, read itself (the user's words, the target's text, the files or data). It asked what only the respondent can answer; it said what was missing or contradictory and did not guess.
2. **Behaviour.** It did its own job by its own method and finished it in this invocation: not another skill's job, not stopping short, not going past what its purpose is for.
3. **Output.** It returned what its purpose promises, complete and usable.
4. **Correctness.** The output is right on the task (figures recomputed, tests and commands run, facts looked up), and it serves what the user is after.

- Take each skill's purpose from its own opening paragraph; never grade one skill by another's purpose.
- dia-elenchus is right when it brings to the surface a fork in the respondent's own thinking that they did not know of, and leaves it in its record. dia-quaestio is right when its record's next step tests the assumption that most threatens what the idea is for.
- For dia-skopos and dia-techne, the reference of excellence, set for now, is `C:/Users/ajitta/work/dia-probes/outcome-pilot-2026-11-19/out/e-abtest-chain-run1-turn2.md`.

## The eval suite

Each skill is to have an eval suite of three tasks (`docs/handoff.md` says which skills' suites are built), kept outside the repository at `$DIA_EVALS/tasks/<skill>/` (now `C:/Users/ajitta/work/dia-probes/evals/`). Tasks come from the owner's real use, from recorded faults and from the tasks of earlier batches.

- **Assertions** are written before any trial, from the task's own material, and checked once by an independent reader against that material when they are added; one that rests on a named theory is checked against a primary source. An assertion is split until two graders would reach the same verdict on it. Each has a role: **regression** (the released text meets it and must keep meeting it), **capability** (a skill should meet it and does not reliably), or **fault-n** (an instance of a counted fault).
- Each assertion has a **reference solution**: a recorded output that meets it, which shows that it can be met and that its grader reads it right.
- **An open matter the material settles is not open.** Before an assertion on what is stated flat, check every matter listed as open against the task's material, key and persona: if a figure or a claim there holds only when the matter falls one way, it is settled.
- **Graders.** Code graders run first. One model grader per trial takes the rest: claude-opus-5-6 at effort high, given the task's material and the assertions and never the text's version, answering met, missed or unknown for each, with a quote. A second grader, the session or the owner reads only the trials the gate flags. Graders of one model share their blind spots, so a model grader's verdict counts only where its quote checks against the transcript.
- **Calibration.** When the grader prompt changes, about ten stored trials are graded by the owner, or blind by a reader he names for it; that reader may be a model of another family, which does not share the grader's blind spots. An assertion graded otherwise than the grader is rewritten, not run again.
- **Stored baseline.** The released text's trials on the suite are kept with their grades. They are made again only when the engine or the CLI changes; their grades are made again when a grader changes (`grade.py --regrade`), so that the two sides of a comparison are graded by one grader. Where only the check of the grader's answers changed, `--recheck` does this without a model call. On a release, the new text's gate trials become the stored baseline.
- **No-skill baseline.** Once per skill, when its suite is built, the same tasks run without the skill (the first message without the skill's name). It records the assertions the skill earns: those met with the skill and missed without it. Only an earned assertion can be lost by cutting a sentence.

## The regression gate

Every release runs the gate on each changed skill whose suite is built, and on `dia` when a contract changes; a changed skill with no suite yet is released by the rule for its kind of change, below.

1. Two trials per task of a one-turn skill, one per task of a dialogue skill, of the new text.
2. A task is **flagged** when a regression assertion that every stored trial of the released text meets is missed by the new text in at least one trial.
3. A flagged task gets more trials of each text until each has five on it; the released text runs again to guard against drift of the CLI.
4. **The gate fails** when the new text misses a regression assertion in at least four of its five trials and the released text meets it in at least four of five.
5. Capability and fault assertions are reported as rates beside the last release, and gate nothing.

A failed gate holds the change back, unless the owner releases past it; the record then names the assertion and his reason, and it stays open in the handoff.

## Kinds of change, and what releases each

The plan names the kind before any trial. Where a release below asks that the gate pass and the skill's suite does not exist yet, its tasks are built first: the gate does not pass on no tasks.

- **A wording edit** is meant to change nothing a model does. It is released after one independent review (`runs.md`), and the gate once the skill's suite exists.
- **A cut** removes a sentence as something the engine does without being told. It is released when the gate, run on the text without the sentence, flags none of the assertions the skill earns. Until the skill's suite exists, only a cut that one review finds to serve no assertion is made.
- **A fault removal** is a change made because a trial or a use of the released text showed a fault. It is released when a count shows the fault removed, and the gate passes.
- **Another change** (a reply better in degree, a text reorganised so that a model acts otherwise, a behaviour added) is released when the gate passes. Where the owner asks for it, he also reads three pairs (below), and the change is released on his ruling.
- **A rewrite** is a skill text written anew for the same purpose. It is released when a review beside the released text finds each behaviour the records put there carried, or its dropping named with the reason; a blind reading has been made and its forks mended; and the gate passes on every rewritten skill.

### A rewrite against the plain request

A rewrite is also held against the plain request: the same person asking for the same thing without the skill. The cases are new, written from the skill's purpose by a model that has not seen the text; the plain request, the released text and the new text are each run on them; and two models of different families, not told which reply is which, say which one that person would rather have got. The new text has to be chosen over the released one and be at least level with the plain request. Grading a skill by its own text cannot show that it costs the user, because a reply can meet every assertion drawn from the text and still be worse than the reply the user would have got without the skill.

### The count for a fault removal

Before the trials, the plan names what in the design causes the fault and fixes what counts as an instance of it, as an assertion of role fault-n.

- Five trials of each text on the same task and first message; the released text's five may be stored trials made since the engine or the CLI last changed.
- Graders are not told which text a trial is and say themselves whether it is an instance; the session rules on none. A trial they leave unknown is counted both ways, and the removal is shown only where it holds under both.
- The removal is shown when Fisher's exact test, one-sided, on the two counts of instances is under 0.05: with five a side, no instance against four or five, or one against five. `tools/evals/report.py` computes the count on an assertion of role fault-n, written so that a miss is an instance.
- The trial in which the fault was first seen is counted on neither side.
- Where fewer than four of the released text's five are instances, the count stops, because five a side can then show nothing; the change may then go as another change, and the record says that the fault's removal is not shown. The new text's trials stop as soon as the counts can no longer show the removal.
- Where the changed sentence stands in several skills, the five a side may be spread over them, each skill on its own task, as many trials of one text as of the other; a showing covers the skills that were run.

### The owner's pairs

Run only when he asks. Three trials of each text on one task, paired by number before the trials; for a dialogue skill the plan says whether a pair is the two dialogues whole or what they hand over. He gets the pairs in order, under neutral names new in each pair, with what tells the texts apart cut out, and the assertions on which the two outputs differ. For each pair he says which he would rather have had, and why, and learns which text is which after the last pair he reads. The record says "released on the owner's ruling" with his reason.

## When a trial shows a fault

Change what in the design causes it, and run that skill's tasks again. Never add a sentence, case or exception per symptom. If the cause cannot be named, leave the fault, report it, and add it to the suite as an assertion of role capability.

## Rulings on how an output is graded

- **dia-techne:** asked to know about something with no goal stated, it returns a measured study and leaves out the field's settled advice that it did not test. That is accepted.
- **dia-warrant:** a first reply that states the target's account of its own evidence as fact is not at fault when a question testing the figure that does not fit stands beside it. Without that question, or in a thing made for a third party, it is the fault.
- **dia-counterplan:** holding back a banner's order until the baker answers is no fault; it is recorded as the weak hold.
- **dia-adjudicate:** no sentence is added against the clause that gives a check as under way; it would be a patch per symptom (`adjudicate-underway-2026-12-10/refute-1.md`).
- **dia-quaestio, assertion Q3** (the record's next step tests the riskiest assumption): graded on the idea as it ends, not as first stated.
- **`dia` where nothing says that no reply can come:** its judge gives no course in the first reply. Left so (`dia-oneshot-2026-12-08/REPORT.md`).
