# Handoff

Where things stand and what is open. It holds only what is true now: when a fact changes, replace its line; when an item closes, delete it. What happened in a batch goes in that batch's `REPORT.md`, and why a text changed in its commit. A test fails when this file passes its size limit: shorten it, never raise the limit.

Batch paths are under `C:/Users/ajitta/work/dia-probes/`.

## Now

- Plugin 8.1.1 is released (tag of 2026-12-25). The release attaches the OpenAI zip only: every Claude surface installs from the repository (the owner, 2026-12-20). Work can also stand outside this file: before saying what is open, look at remote branches with no pull request, open issues, batch folders newer than this file, and Codex or cloud sessions.
- Plugin 8.2.0 is 8.1.1 with four mends, each run on Opus 5.6 at high before and after: `dia` asks for the target where critics are named and nothing gives one; dia-skopos does not number its parts; dia-negative says "the claim", not "C", in its judgment; dia-quaestio has a fourth verdict, untested. Five reference files were brought to their skill's words. Counts and what was taken back: the pull request of branch `opus-5-6-round-2`. **Released without the regression gate, on the owner's word** (2026-12-25, "추천대로", to the choice of releasing so or waiting): the suite is on his computer and its baseline is of claude-opus-5-5. Open: when the baseline is made again, make it with 8.1.1 and run the gate on 8.2.0, dia-skopos first.
- The eval suite is in `C:/Users/ajitta/work/dia-probes/evals/`: six tasks (dia-skopos, dia-techne), audited ready; 13 assertions still lack a reference solution. Bash trials run as the local account `dia-eval` (password in Credential Manager, `dia-evals-runas`); it needs (X,RA,REA,RC,S) on `C:/dia-w` itself, or the CLI's safetyCheck refuses every Edit. The probe passed on CLI 2.1.353; a trial on another CLI version is void until the probe is rerun. The stored baseline (`restructure-2026-12-20/REPORT-baseline.md`: 8.1.0 twice per task and no skill once, 19 trials) is of claude-opus-5-5, so its trials are leads and no side of a comparison: `report.py` leaves out trials of another model or effort. `PLAN-two-tasks-to-five.md` in that folder no longer answers its question. `claude plugin eval` was weighed and not adopted: on Windows it grants no Bash, and it has no simulated user and no graded reasons (`restructure-2026-12-20/inv/pe-fit.md`).
- **The engine is claude-opus-5-6 at effort high since 2026-12-25**, the owner's word on both. Every skill was run on it at high in nine rounds of new cases, by a runner outside this repository, on a machine that cannot read the batch folders: no stored task, assertion or baseline was used. No fault left open here passed at xhigh either. Not run on it: the eval suite, its graders and their calibration. **Next, the owner's to approve:** the baseline made again on the new engine, the released text twice per task and no skill once, then the grader read against about ten of those trials, since its calibration was on claude-opus-5-5.
- **Installs:** his Claude Code and his Codex are on 8.1.0 (read on disk, 2026-12-22); an install stays behind until it is updated (README.md, "Install", says how on each surface). chatgpt.com (probably 7.2.0, from a copy on disk; a zip upload, which also reaches ChatGPT mobile) and claude.ai (last known 5.1.1; by Add marketplace, no zip, after removing any earlier upload) are his to update; how each surface updates is in `docs/spec.md` §7.6.

## How dia is used

From the session records on his computer; count again before choosing a batch's skill and mode. He types dia-skopos most and goes on to dia-techne, and sometimes dia-regula or `dia` alone. The judging skills run inside agents told that nobody will answer, mostly as `dia`'s panel on a plan or a text. dia-elenchus and dia-quaestio have no record of use. He logs in the private repository `dia-lab` only when he wishes.

## The owner's to decide

- What line L4 should ask of dia-skopos (below), before it is counted again.
- Whether the conditions of `docs/authoring/frame.md` go into dia-regula, as what it reviews a text against. The session recommends not, until a fault shows the need.

## Open

A count is from claude-opus-5-5 or an earlier engine unless it says Opus 5.6. None of these has a planned trial. Each becomes an assertion of the eval suite when its skill's tasks are built.

- **`tools/evals/`:** `--max-turns` is passed on every call and is not in `claude --help` of 2.1.355, which still obeys it. Three tests run only on Windows (the junction walk, the Python copy, the boundary probe), so CI never runs them. Since the prompt goes on stdin, no Bash trial under run_as has been run.
- **Cuts that wait for the no-skill baseline:** the sentence "What you could not find out stays unknown..." in dia-reductio, dia-warrant, dia-conjecture, dia-counterplan and dia-adjudicate; dia-warrant's four argumentation schemes put as Walton's critical questions; dia-emend's "a matter of taste is not a defect"; dia-negative's gloss of immanent critique (`restructure-2026-12-20/inv/w2-known.md`).

- **dia-skopos, looks outside the work folder:** two runs of five on the current text. Cause not known. `skopos-bound-2026-12-17/REPORT.md`.
- **dia-skopos, L4, the result read high:** missed five times of five; in `vocabulary-2026-12-18` met by 7.5.0 once in three runs and by 8.0.0 in none; in the stored baseline met by 8.1.0 once in two (task ddd). The owner chose the text knowing it. Same reports.
- **dia-skopos after the user's reply:** not tested (a go-ahead with a question, an unconfirmed answer marked provisional, a step that cannot be undone).
- **dia-negative calls a finding firm that, by its own words, a word from the owner would undo:** 2 runs of 12 on Opus 5.6 at high, 3 of 12 at xhigh. One mend gave 0 of 12 (p 0.24) and was taken back.
- **`dia`, its failure paths:** a judge that fails or cannot be continued, and a critic that dies midway or waits on a usage limit, are not tested. `dia-panel-failure-2026-12-17/REPORT-step2.md`.
- **A fact given as sourced that no tool result holds** (issue 51, the one issue open): 7 of 20 recorded runs of earlier texts; on 8.1.0, missed once in three on task distutils (D1) and twice in two on abtest-goal (G11) and on dia-skopos's abtest (AB4), and missed with no skill on all three. On Opus 5.6 the paper of the issue came out right in 2 of 2. What is left is a true fact from memory that the result does not rest on, given without saying so: 4 runs of 6 at high, 3 of 3 at xhigh, and 4 of 6 with a sharper line, taken back. `techne-read-2026-12-10/`, `restructure-2026-12-20/REPORT-baseline.md`.
- **dia-warrant, A's contract kept for the head office (K1 part 3): an open possible loss** of 8.0.0 against 7.5.0. 8.0.0 missed it in two runs of three; 7.5.0 met it once and twice is open, on whether "(the head office needs it whatever the split shows)" is content. Result failed twice in 8.0.0 and once in 7.5.0; once 8.0.0 explained away the gap in weekly rooms without asking, the fault of the first lead below. `vocabulary-2026-12-18/REPORT.md`.
- **dia-adjudicate states an open matter flat in the message to a third party** (T-a, line N3): two runs of three for each text; on Opus 5.6 none in 5 runs of two other cases. Same report.
- **dia-reductio's task:** its lines hold the break rule open, its key settles it (IFAB Law 3). Settle which before the task is counted again. Same report.
- **dia-counterplan, a watch:** the plan handed back narrowed, in one recorded reply inside `dia`'s panel and in none of three runs since. `counterplan-lead-2026-12-17/REPORT.md`.
- **Forks of the blind reading left as released** (dia-skopos three, dia-quaestio two, dia-techne one, dia-reductio one): `vocabulary-2026-12-18/reviews/blind-forks.md`.
- **dia-reductio passes a word limit where it has no tool to count:** "max 200 words" gave 212 to 226 in 6 runs of 6 on Opus 5.6 at high; over in 4 of 6 at xhigh, in 6 of 6 with a line about limits (taken back), and in 3 of 5 with no skill.
- **Not covered by any trial of the suite:** a critic not told that nobody will answer; a second task for any skill but dia-warrant, dia-adjudicate and `dia`. Run outside it on Opus 5.6 with no fault that came twice: a user who answers nothing (8 replies), an appeal to authority (3), dia-techne through `dia` (3), `dia` told nobody will answer (1).

## Leads

Seen on earlier texts and earlier engines, and not measured on the current ones. Each is a lead until a run of the current text shows it.

- **dia-warrant** states the target's own account of its evidence as fact (0 of 2 on Opus 5.6), and reads a newly learned fact into a letter before it is settled. `redesign-2026-11-26/stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md` beside it.
- **dia-techne** puts a figure under a label that is not what was computed. `reread-2026-12-03/REPORT.md`.
- **dia-elenchus** opens by asking for an example the user would call by the name, where an earlier text asked whether the case meets the user's own criterion. Which is better is not decided. `redesign-2026-11-26/stage-b/REPORT.md`.
