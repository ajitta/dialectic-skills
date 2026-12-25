# Handoff

Where things stand and what is open. It holds only what is true now: when a fact changes, replace its line; when an item closes, delete it. What happened in a batch goes in that batch's `REPORT.md`, and why a text changed in its commit. A test fails when this file passes its size limit: shorten it, never raise the limit.

Batch paths are under `C:/Users/ajitta/work/dia-probes/`.

## Now

- Plugin 8.2.0 is released (tag of 2026-12-25), without the regression gate, on the owner's word. The release attaches the OpenAI zip only: every Claude surface installs from the repository (the owner, 2026-12-20). Work can also stand outside this file: before saying what is open, look at remote branches with no pull request, open issues, batch folders newer than this file, and Codex or cloud sessions.
- **Plugin 9.0.0 is the branch `opus-5-6-earn`, not merged.** Twelve of the fourteen texts are written anew by the rule of `docs/authoring/frame.md`: a sentence stays only where a run shows the engine does not do the thing without it, or where the purpose needs it. dia-elenchus and dia-emend keep 8.2.0 (`docs/spec.md` §3 item 11). Names, gates and what each skill is handed are as before; what a reply holds is `docs/spec.md` §3 item 8. Two readers of different families, not told which reply was which, chose the new texts of the eleven over 8.2.0 in 161 of 192 readings and over the plain request in 123 of 192; the points found were level (599, 601 and 577 of 697). Plan and rule: `/home/ubuntu/work/opus56/runs/round4/dia-earn/PLAN.md`, on the ARM machine. No record there of the regression gate, of a blind reading, or of the batch records behind the dropped behaviours having been read; that machine holds no batch later than 2026-11-21.
- **The engine is claude-opus-5-6 at effort high since 2026-12-25**, the owner's word on both. Not run on it: the eval suite, its graders and their calibration, which was on claude-opus-5-5. **Next, the owner's to approve:** the baseline made again on this engine, 8.2.0 twice per task and no skill once; then the grader read against about ten of those trials; then the gate on 9.0.0, dia-skopos first. Before that, read each assertion against the new texts: one that asks for a part they no longer give is rewritten or dropped.
- The eval suite is in `C:/Users/ajitta/work/dia-probes/evals/`: six tasks (dia-skopos, dia-techne), audited ready; 13 assertions still lack a reference solution. Bash trials run as the local account `dia-eval` (password in Credential Manager, `dia-evals-runas`); it needs (X,RA,REA,RC,S) on `C:/dia-w` itself, or the CLI's safetyCheck refuses every Edit. The probe passed on CLI 2.1.353; a trial on another CLI version is void until the probe is rerun. The stored baseline (`restructure-2026-12-20/REPORT-baseline.md`: 8.1.0 twice per task and no skill once, 19 trials) is of claude-opus-5-5, so its trials are leads and no side of a comparison: `report.py` leaves out trials of another model or effort. `PLAN-two-tasks-to-five.md` in that folder no longer answers its question. `claude plugin eval` was weighed and not adopted: on Windows it grants no Bash, and it has no simulated user and no graded reasons (`restructure-2026-12-20/inv/pe-fit.md`).
- **Installs:** his Claude Code and his Codex are on 8.1.0 (read on disk, 2026-12-22); an install stays behind until it is updated (README.md, "Install", says how on each surface). chatgpt.com (probably 7.2.0, from a copy on disk; a zip upload, which also reaches ChatGPT mobile) and claude.ai (last known 5.1.1; by Add marketplace, no zip, after removing any earlier upload) are his to update; how each surface updates is in `docs/spec.md` §7.6.

## How dia is used

From the session records on his computer; count again before choosing a batch's skill and mode. He types dia-skopos most and goes on to dia-techne, and sometimes dia-regula or `dia` alone. The judging skills run inside agents told that nobody will answer, mostly as `dia`'s panel on a plan or a text. dia-elenchus and dia-quaestio have no record of use. He logs in the private repository `dia-lab` only when he wishes.

## The owner's to decide

- The merge of 9.0.0, which delivers it, before the gate has run on it or after.
- Whether dia-elenchus and dia-emend take their new texts all the same: readers chose them over 8.2.0 (23 of 32; 12 of 16) and less often than the plain request (10 of 32; 6 of 16). The session recommends it for dia-elenchus and not for dia-emend, whose new text had more statements marked false (19 to 9).
- Whether `dia` with a target always runs critics and a judge, or one fitting skill unless he asks for them: in six cases read by one reader the panel was behind one skill (1 to 5) and the plain request (2 to 4), at about seven times the cost.
- The rules that come with it: "A rewrite against the plain request" in `docs/authoring/judging.md`, and in `runs.md` and AGENTS.md the exception that lets another model family write its cases and read beside the engine.
- What line L4 should ask of dia-skopos (below), before it is counted again.
- Whether the conditions of `docs/authoring/frame.md` go into dia-regula, as what it reviews a text against. The session recommends not, until a fault shows the need.

## Open

A count is of a text before 9.0.0, and from claude-opus-5-5 or an earlier engine unless it says Opus 5.6. None was made again on 9.0.0, and none has a planned trial. "Gone" and "kept" say whether the sentence it was traced to still stands in the new text.

- **`tools/evals/`:** `--max-turns` is passed on every call and is not in `claude --help` of 2.1.355, which still obeys it. Three tests run only on Windows (the junction walk, the Python copy, the boundary probe), so CI never runs them. Since the prompt goes on stdin, no Bash trial under run_as has been run.
- **dia-skopos, looks outside the work folder:** two runs of five; cause not known. Kept: "Read the files and the project the request points to first". `skopos-bound-2026-12-17/REPORT.md`.
- **dia-skopos, L4, the result read high:** met in none of five runs, later by 8.0.0 in none and by 8.1.0 in one of two. `skopos-bound-2026-12-17/REPORT.md`, `vocabulary-2026-12-18/REPORT.md`. Gone: the ladder to the last rung before one that would fit any request; the goal now stands "one step beyond the thing itself", so it may come out lower.
- **dia-skopos after the user's reply:** a correction alone now counts as an approval. That case and "for the goal" ran twice each on Opus 5.6 without the harm a reviewer predicted. Not tested: an unconfirmed answer used as provisional, a step that cannot be undone.
- **dia-negative calls a finding firm that a word from the owner would undo:** 2 runs of 12 on Opus 5.6. Gone: the grading into firm and conditional. Whether a reply still overstates a finding is not known.
- **`dia`, its failure paths:** not tested. The text gives an agent that stops one more try and names a critic still missing; it says nothing of a judge that fails twice. `dia-panel-failure-2026-12-17/REPORT-step2.md`.
- **A fact given as sourced that no tool result holds** (issue 51, the one issue open): 7 of 20 recorded runs; on Opus 5.6, a true fact from memory given without saying so in 4 runs of 6. Gone: the marking of every fact by how it is known. In its place: "A fact from your memory is said to be from memory", in the six that judge and in dia-techne. `techne-read-2026-12-10/`, `restructure-2026-12-20/REPORT-baseline.md`.
- **dia-warrant, A's contract kept for the head office (K1 part 3):** a possible loss of 8.0.0 against 7.5.0. Gone: the questions first and the second place for an open point. `vocabulary-2026-12-18/REPORT.md`.
- **dia-adjudicate states an open matter flat in the message to a third party** (T-a, line N3): two runs of three; on Opus 5.6 none in 5 runs of two other cases. Its rule is kept in shorter words ("no more than the material shows"). Same report.
- **dia-reductio's task:** its lines hold the break rule open, its key settles it (IFAB Law 3). Settle which before the task is counted again. Same report.
- **dia-counterplan, a watch:** the plan handed back narrowed, in one recorded reply inside `dia`'s panel and in none of three runs since. Gone: the words against it ("not the plan with a part removed"). `counterplan-lead-2026-12-17/REPORT.md`.
- **dia-reductio passes a word limit where it has no tool to count:** 6 runs of 6 on Opus 5.6, and 3 of 5 with no skill. No sentence was found to cause it.
- **Not covered by any trial of the suite:** a critic not told that nobody will answer; a second task for any skill but dia-warrant, dia-adjudicate and `dia`.

## Leads

Seen on earlier texts and earlier engines. Each is a lead until a run of the current text shows it; which sentence caused it is not recorded here.

- **dia-warrant** states the target's own account of its evidence as fact (0 of 2 on Opus 5.6), and reads a newly learned fact into a letter before it is settled. `redesign-2026-11-26/stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md` beside it.
- **dia-techne** puts a figure under a label that is not what was computed. `reread-2026-12-03/REPORT.md`.
