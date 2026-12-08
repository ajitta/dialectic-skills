# Proposal, 2026-12-08, as it stands after review

For the owner's ruling. It rests on three readings in this folder (`terms.md`, `skill-guide-audit.md`, `ambition-and-checks.md`). The first version proposed rule changes R1 to R7, a terms-only edit of eleven skills with no run, and changes to dia-regula, dia-skopos and dia-techne. The owner approved R1 to R5 and R7 and asked for a review. One independent reviewer (claude-fable-5-2, effort high, given the proposal, the sources and the run records, told to refute it) reported eight findings. The session checked the three heaviest against the records and they hold. Most of the first version is withdrawn. Once ruled on, this file is deleted.

## 1. What the review found, and what becomes of each part

| Part of the first version | Finding | Checked by the session | Now |
|---|---|---|---|
| Stage 1: replace "purpose", "result", "outcome" by "goal" in eleven skills, no run | The replacements are not neutral. In dia-conjecture "what rests on the claim" is a decision or a thing built that can fall, and "the decision that rested on 'every' is judged again" stands next to a sentence runs shaped; a goal cannot fall. In dia-warrant "what it has to carry" is a decision or action. In dia-quaestio the text takes "a reason in any form" as what the idea is for; "goal" would make the skill ask for a goal. dia-negative already uses "the goal is G" as an example of the claim under examination. On this engine a change of one word ("decides" to "settles") changed what a reply held back | The four skill sentences, read. The one-word result: `redesign-2026-11-26/stage-c/REPORT.md`, read | **Withdrawn.** The vocabulary is used in `AGENTS.md`, the spec and new text. A shipped skill takes a term only with its next tested change |
| R1: release an edit that changes no behaviour on one review | A single review of this kind has been recorded as not reliable here, and readers of one model miss the same things (`AGENTS.md`). A loss would seldom be seen in use: the critics run inside agents and two skills have no record of use. The contents list is not neutral by the guide's own reason (a model previewing part of a file). The handoff already says to add it with the next change of dia-regula | `docs/handoff.md`, `AGENTS.md`, read | **Withdrawn.** The owner approved R1; the session recommends he take the approval back. The rule stays as written |
| R2: narrow the ban on fixed labels and lists of cases | "22 of 22" and "2 of 2" were measured on claude-sonnet-5-5 with plugin 2.17 to 2.19, "6 of 8" on claude-opus-5-5. By the owner's ruling another model's result is no ground for a change. On claude-fable-5-2 the records point the other way: a labelled line in dia-skopos's review became a limit on the work (decision row D115 at tag `v5.4.2`), and the open fault of dia-adjudicate has its question in a labelled list and in no step of the course | `git show v5.4.2:docs/probes.md` (Parts AO to AQ), row D115, read | **Withdrawn**, and the session recommends the approval be taken back. `docs/spec.md` §3.3 stays |
| R5: restate the ban on protections as a scoped rule | The restatement swaps a ban that can be checked for two judgments ("its own purpose creates", "the host already applies") and adds a duty | Agreed on reading | **Withdrawn.** The present wording stays |
| R7: `AGENTS.md` in the same vocabulary | Calling reader, checker and auditor each "an independent reviewer" contradicts the file's own sentence that readers of one model agree on what they miss. The reworded fourth test collides with the third | `AGENTS.md`, read | **Reduced** to one definition (§2) |
| dia-skopos: success criteria in the review | The released text forbids it for a recorded reason: "Do not design that work or say what form it will take: it is planned when it is approved." Row D115: with review lines that settled the work, the work kept them as limits in five runs of five on claude-fable-5-2 | Row D115, read | **Withdrawn** |
| dia-techne: drop "how soon", choose the way by what can be checked | The session misread the sentence. "How soon" is part of the outcome's own measure (when the gain arrives), not an estimate of effort, and the owner's floor reply turns on it. Choosing by what can be checked would deepen a recorded fault: with the skill, a limit or a companion is in the reply only where the run read or computed it | `skills/dia-techne/SKILL.md`, read; `techne-plain-2026-12-02/REPORT.md`, read | **Withdrawn** |
| dia-techne: state before the work what will be held true of the output | Already tried: a candidate that put a statement of what the output must hold at the item of the result "made no difference that the reading can see" (three runs) | The same report, read | **Withdrawn** |
| dia-regula: widen Rule 2 to restrictions | The evidence file records the fault as absent: a review under the skill reported such a rule under Rules 1 and 2 in 2 of 2 runs on claude-fable-5-2 | `references/evidence.md`, read | **Withdrawn** |
| dia-regula: a new kind of breach (a goal that names the output, a criterion nobody can settle) | It makes an unmeasured principle a breach, against the skill's own split between a breach and a lead, and it would report every dia skill for lacking success criteria | Agreed on reading | **Reduced** to a lead (§3) |
| dia-regula: `skill-format.md`, "a miss is a finding" | Items 4 and 6 of the audit would make this repository's own gates and names findings | Agreed on reading | **Reduced** (§3) |
| R3: evaluations in the repository | Sound and true to the guide. The repository is public, so tasks, personas and hidden answers would be published and visible to any reviewer started in it | Not checked by the session beyond the reviewer's word that it is public | **Changed** (§2) |
| R4: a reference may name the source of a claim | Approve: the rule and the shipped file disagree, and no test enforces the rule | Read | **Done** (§2) |

Also corrected in the readings: a claim that no text since 6.0.0 has been shown better (`dia` 1.1.0 was, on a count); the audit's items 17 and 26, which are this repository's and not the guide's; the description lengths; the terms document's rule that a goal nobody wrote is asked for and not assumed, which `terms.md` had left out.

## 2. What stands, already inside the owner's approval

- **R4, done in `AGENTS.md`:** "A `SKILL.md` names no product and no other project. A reference names one only as the source of a claim or as what a measurement was made on."
- **R7, reduced, done in `AGENTS.md`:** one sentence under "Judging a skill" that an evaluation is a task, its first message and its key, and that a line of the key is an expected behaviour.
- **R3, changed, for the owner to decide:** the evaluations stay outside the public repository, as durable cases under `C:/Users/ajitta/work/dia-probes/evals/<skill>/<case>/` with dates written relative to the day of the run, and each item under "Open" in the handoff names the case that shows it. The alternative is a private repository. Which of the two, and whether to do it at all before the next change of a skill, is his.

## 3. The task as the owner set it, and the plan

The owner corrected the session twice more (2026-12-08). The task was never wrongly set: the skills are to take up the terms document, the public guide and the essay. "Restate in your words" says how each sentence is to be written: in the wording the engine itself understands and interprets best. That is why a rewrite is allowed, and mending sentences and filling holes is not what was asked. The rule that made a rewrite 84 runs and 42 pairs may go.

So each skill is written anew. The review of §1 does not stop that. It gives the rewrite its conditions: what the records show has to be carried, and a word is taken where it names the thing and not by replacement.

### The frame of a rewritten skill

| Part | Holds | From |
|---|---|---|
| Opening paragraph | The purpose: what the user can decide or do after any run, then what the skill gives that they would not otherwise have | Terms: purpose as a goal, not as the thing made |
| What it works from | The sources, read themselves; this run's goal, quoted where the user said it and given as the engine's interpretation where they did not | Terms: start step, goal, interpretation |
| What it does | The method, numbered where the order matters, each condition in the sentence that orders the act | The guide: freedom matched to fragility; the records |
| What it returns | The parts of the reply in order; each thing held back, defined, with the facts of the conversation that release it | Terms: output, open question, user's call; the records |
| Before it is returned | A few conditions of the reply that can be checked by reading it, and what is the user's to judge | Terms: success criteria, pre-return check; the guide: a check-and-fix loop; the essay: a definition of done and a check |
| When the user answers | Kept where the skill has it | |

Three conditions from the records hold in every rewrite: a condition that releases or holds a thing is a fact of the conversation and stands once, at the sentence that orders the act; no line is printed only under a condition; and every behaviour that runs put into the released text is carried, or its dropping is named and reasoned.

### One skill written, and read

`C:/Users/ajitta/work/dia-probes/restate-2026-12-08/drafts/dia-adjudicate.SKILL.md` is dia-adjudicate written anew in this frame (66 lines against 47). It defines the course, which the released text names once and never defines, and says where an open question goes: into the step of the course that depends on it. Those are the two places the open fault points at.

Two blind readings, each by one reader given one file and asked for every sentence it could not act on with certainty (`reading-adjudicate-1.md`, `reading-b1-1.md`, same folder):

| | Released 6.1.0 | The draft as first written |
|---|---|---|
| Sentences reported | 29 of 48 | 31 of 67 |
| Of those, the reading changes the act (reader's own count) | 7 | 14 |
| "written in as its condition" | not understood: written into what? | one reading: an "if" inside the step that depends on it |
| "course" | appears once, undefined | defined; no report on its meaning |

What this shows, plainly:

- The count did not fall. A reader asked for trouble reports about thirty sentences of either text, many of them requests for a default no text can hold. The count cannot be a pass mark. The reading is useful as a list of forks.
- The two places of the recorded fault are read one way in the draft.
- The draft's own new section made a fork. "Before it is returned" restated the rule on holding the course in other words than the sentence that orders it, and the reader found a case where the two disagree. A rule stated twice in different words is two rules. The line is out of the draft, and the frame says "once".
- Four forks the reading found are mended in the draft (the order of checking, what is checked, reading the reports before the list, a list beside the course). The mended draft has not been read again.

### How a rewrite is checked and released

1. The records of the skill are read first: its rows at the tag `v5.4.2`, its batch reports, `docs/spec.md` §3.8.
2. The draft, then one independent review beside the released text: which behaviour that the purpose needs is gone.
3. One blind reading, used as a list: a sentence that can be read two ways is mended; a request for a default is weighed and mostly left.
4. One run of each text on one task whose key holds the behaviours the records put into the released text. The gross-loss rule of `AGENTS.md` is unchanged. The owner sees the verdicts with the replies.

Proposed for `AGENTS.md`, "Releasing a change to a skill text", as a third kind: "**A rewrite** writes a skill anew for its purpose in the terms of `docs/authoring/terms.md`. It is released when a review beside the released text finds each behaviour the records put there carried, or its dropping named with the reason; a blind reading has been made and its forks mended; and one run of each text on one task shows no gross loss. The record says that it was released as a rewrite and that an improvement is not shown." The rule of three blind pairs stays for a change that claims a better reply and is not applied to a rewrite. `docs/spec.md` §3 is brought up to the new frame as the texts change.

Size: fourteen skills, each a draft, a review, a reading and two runs: 28 runs, more only where a line of the key is missed. Order: dia-adjudicate; the four that share its sentences; dia-skopos and dia-techne, where the essay's points land (a definition of done handed on, without the review settling the form of the work, which row D115 forbids; the prompt for another model without its method); dia-regula; the rest; dia-elenchus last.

## 4. dia-regula

Its rewrite takes up what the others teach, as measured here: a rule stated twice in different words makes a fork; a thing named once and never defined cannot be given; a condition's place has to be said; a reader's request for a default is not a fault. With them the lead on what a task hand-over says (goal, output, what shows it done), the two references (`terms.md`, `skill-format.md`) and the contents list of its evidence file.

## 5. Recorded as leads, not proposed

- dia-techne tells a prompt for another model to carry "the same outcome, method and check". Handing over the method scripts the steps, which the essay and dia-regula's own lead advise against. No run has looked at it.
- dia-techne returns "how and when the outcome itself will show" and no result that would say to drop the work.
- The open fault of dia-adjudicate has its question in a labelled list and in no step of the course. That is evidence against a layout of labelled sections on this engine, and it is the place where a criterion on where a condition stands could be tried.
- The terms document says a goal nobody wrote is asked for and never assumed. dia-skopos reads one in and shows it for correction, by design and by its 5.4.0 runs. The two differ; nothing is proposed.

## 6. What is asked of the owner

1. The frame of §3, judged on the dia-adjudicate draft: go on in this form, or change it.
2. The third kind of change in `AGENTS.md`, in the words of §3.
3. To write the other thirteen drafts outside the repository, each with its review and reading, and bring them with a run plan (tasks, keys, cost) before any run or any edit under `skills/`.
4. R3, where the tasks and keys for those runs live: outside the public repository (recommended) or in a private one.
