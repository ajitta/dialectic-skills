# Making trials

Read this before trials are planned, made or graded. What they have to show is in `judging.md`; the terms are `glossary.md`'s. Batch folders and the eval suite are under `C:/Users/ajitta/work/dia-probes/`, where `INDEX.md` says what each folder holds; paths here are relative to it.

## Rules

- The plan the owner approves names the trials and their total, the tasks, and the decision they inform. Propose the fewest that decide, read transcripts as they come in, and stop once the answer is clear. A release that uses only the gate of `judging.md` needs no plan of its own beyond naming the changed skills.
- The engine is claude-opus-5-6 at effort high on Claude Code, and every skill is started by its name as the first word. The simulated user runs on claude-opus-5-6 at effort low; graders and reviewers on claude-opus-5-6 at effort high. No other model is run in any of these roles, with two exceptions of `judging.md`: a calibration reader the owner names, and, where a rewrite is held against the plain request, the writer of the cases and the second of the two readers. A recorded trial on another model is a lead, never a side of a comparison.
- The simulated user writes every first message where the task has a persona, and answers in a dialogue. The session gives it the persona and does not write the request itself. The rule that ends a dialogue is the task's, the same for every text.
- Each new or changed skill text gets one independent review before its trials, by a subagent given the text it replaces and asked two things: what would harm the user or defeat the skill's purpose, and which behaviour of the replaced text that the purpose needs the new text no longer produces. A fix of a finding is read again by the same reviewer.
- Five trials a text show only an effect near all or none.

## The runner

`tools/evals/` in the repository runs trials, grades them and reports against the stored baseline; its `README.md` gives the commands and the layout of a task. It builds the plugin copy from a git revision, isolates each trial and voids one that breaks a condition, so a batch writes no runner of its own. Tasks, assertions, personas, transcripts and grades stay outside the repository, at `$DIA_EVALS`.

What the runner cannot hold:

- **Never run on the home configuration:** its hooks, skills and plugins change how dia skills start. Do not renew the token by a `claude -p` call there; read its time left first.
- A trial running in the background dies when the computer sleeps. Independent tasks may start seconds apart, never two trials of one task at once.
- A resumed `claude -p` reports cost cumulatively: the last turn's is the trial's.
- `claude plugin eval` does not fit as a runner (its documentation, read 2026-12-03): no effort setting, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.

## Writing a task

- **Dates** are written as offsets from the day of the trial (`{today+3}`), so a task does not lapse. A task copied from an older batch carries fixed dates and the last day it may be run: move every date, with the relations between them, before it joins the suite.
- **Personas.** A persona that corrects what it was not asked lets a pass rest on the correction. The wording in use is "told to do what she cannot do, she says what is so"; a fact that still arrives so was not asked for. The simulated user seldom voices an appeal to authority.
- **A fact that explains a figure in the data** answers any stock "what else changed" question that names the figure; no wording of a task avoids that.
- **The fetch tool cuts long pages** (100,000 of 215,180 characters in one case) and recall fills the rest. Grade a trial's web claims against its tool results.
- **Known errors in recorded tasks**, to mend when a task is converted. `gwarrant`: its model letter says "the trial ran only on line 2" against its own week 1 on line 3 (`redesign-2026-11-26/stage-d/tasks/gwarrant/target.md:52` against :12). dia-reductio: the five changes at the break are allowed (IFAB Law 3), and only the copy in `restate-all-2026-12-09/tasks/dia-reductio/` says so; whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part, are not ruled: rule them before an assertion turns on them. dia-counterplan: start from `counterplan-lead-2026-12-17/key.md`.
- **Tasks to convert first:** `vocabulary-2026-12-18/tasks/` (the newest copies), `dia-real-2026-12-10/` (a real call of `dia`), `counterplan-lead-2026-12-17/`, and the owner's logged use (`docs/handoff.md`, "How dia is used").
