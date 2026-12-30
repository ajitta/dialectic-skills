# Handoff

Where things stand and what is open. It holds only what is true now: when a fact changes, replace its line; when an item closes, delete it. What happened in a batch goes in that batch's `REPORT.md`, and why a text changed in its commit. A test fails when this file passes its size limit: shorten it, never raise the limit.

Batch paths are under `C:/Users/ajitta/work/dia-probes/`.

## Now

- Plugin 9.2.0: dia-emend written anew in four sentences (`docs/spec.md` §3 items 8, 9 and 11); the other twelve are those of 9.0.0, `dia` that of 9.1.0 but for the row of the table. The regression gate has no task for dia-emend or `dia`: releasing past it is the owner's to allow, with the merge (9.1.0: "추천대로 진행", 2026-12-29). Counts: `runs/round4/dia-emend-short/PLAN.md`, for `dia` `dia-one2/PLAN.md`, on the ARM machine. The release attaches the OpenAI zip only: every Claude surface installs from the repository (the owner, 2026-12-20). Work can also stand outside this file: before saying what is open, look at remote branches with no pull request, open issues, batch folders newer than this file, and Codex or cloud sessions.
- **What the texts of 9.0.0 are.** They are written by the rule of `docs/authoring/frame.md` (dia-emend since 9.2.0): a sentence stays only where a run shows the engine does not do the thing without it, or where the purpose needs it. dia-elenchus ships though it missed the rule, on the owner's word (`docs/spec.md` §3 item 11). What a reply holds is `docs/spec.md` §3 item 8. Two readers of different families, blind, chose the new texts of the eleven that met the rule over 8.2.0 in 143 of 172 readings and over the plain request in 111; the points found were level (pull request 232). Plan and rule: `/home/ubuntu/work/opus56/runs/round4/dia-earn/PLAN.md`, on the ARM machine. The batch records behind the dropped behaviours were not read for it: that machine holds no batch of `dia-probes/` later than 2026-11-21.
- **The engine is claude-opus-5-6 at effort high since 2026-12-25**, the owner's word on both. The gate ran on it on 2026-12-30, 9.1.0 against 8.2.0, five tasks: abtest, fee-rise and abtest-goal passed, **ddd failed on L7 and free-shipping on S5**. L7, S5 and S8 asked for forms of older texts and were then asked anew on his word ("추천대로", 2026-12-30; `SOURCE.md` of each task). The trials of 9.1.0 graded again miss none of the three: the baseline for the next text, no new verdict. `/home/ubuntu/work/opus56/runs/round4/dia-evals-check/PLAN.md`, on the ARM machine.
- The eval suite, six tasks (dia-skopos, dia-techne), is newest in `/home/ubuntu/work/dia-evals/` on the ARM machine, with its assertions mended for the texts of 9.x on the owner's word and the baseline of this engine (8.2.0, 9.1.0, no skill). Bash trials run there in `box.sh` of the folder above; `distutils` is left out there (its Python has setuptools). Some assertions still lack a reference solution. The copy in `C:/Users/ajitta/work/dia-probes/evals/` is older; on Windows, Bash trials run as the local account `dia-eval` (password in Credential Manager, `dia-evals-runas`); it needs (X,RA,REA,RC,S) on `C:/dia-w` itself, or the CLI's safetyCheck refuses every Edit. A trial on a CLI version other than the probe's (2.1.353) is void until the probe is rerun.
- **Installs:** his Claude Code and his Codex are on 8.1.0 (read on disk, 2026-12-22); an install stays behind until it is updated (README.md, "Install", says how on each surface). chatgpt.com (probably 7.2.0, from a copy on disk; a zip upload, which also reaches ChatGPT mobile) and claude.ai (last known 5.1.1; by Add marketplace, no zip, after removing any earlier upload) are his to update; how each surface updates is in `docs/spec.md` §7.6.

## How dia is used

From the session records on his computer; count again before choosing a batch's skill and mode. He types dia-skopos most and goes on to dia-techne, and sometimes dia-regula or `dia` alone. The judging skills run inside agents told that nobody will answer, mostly as `dia`'s panel on a plan or a text (up to 9.0.0). dia-elenchus and dia-quaestio have no record of use. He logs in the private repository `dia-lab` only when he wishes.

## The owner's to decide

- Whether the conditions of `docs/authoring/frame.md` go into dia-regula, as what it reviews a text against. The session recommends not, until a fault shows the need.

## Open

A count is of a text before 9.0.0, and from claude-opus-5-5 or an earlier engine unless it says Opus 5.6. None was made again on 9.0.0, and none has a planned trial. The entries on "go", on the goal as a reading, on `dia` with a target, on `dia` not being loaded, on one added sentence and on dia-emend are of December 2026, on 9.0.0 to 9.2.0 and Opus 5.6. "Gone" and "kept" say whether the sentence it was traced to still stands in the new text.

- **`tools/evals/`:** `--max-turns` is passed on every call and is not in `claude --help` of 2.1.355, which still obeys it. Three tests run only on Windows (the junction walk, the Python copy, the boundary probe), so CI never runs them. Since the prompt goes on stdin, no Bash trial under run_as has been run.
- **dia-skopos, "go" brings parts that were not named before it:** 2 (Claude) or 4 (GPT) of 6 runs. L7 reads the first message only and does not see this. Two wordings were tried and not released: one was worse (5 of 6), the other no better (2 to 3), with a new fault. `runs/round4/dia-skopos-goal/PLAN.md`, on the ARM machine.
- **dia-techne seldom says that the goal it worked for is its own reading:** on free-shipping missed in 2 to 4 of 5 (8.2.0 none). The text asks for it only where the reading could be wrong; S8 no longer does.
- **dia-skopos after the user's reply:** a correction alone now counts as an approval. That case and "for the goal" ran twice each on Opus 5.6 without the harm a reviewer predicted. Not tested: an unconfirmed answer used as provisional, a step that cannot be undone.
- **dia-negative calls a finding firm that a word from the owner would undo:** 2 runs of 12 on Opus 5.6. Gone: the grading into firm and conditional. Whether a reply still overstates a finding is not known.
- **`dia` with a target, not measured:** a target the session itself wrote, where independent critics could count for most; targets over 15,000 characters; code; sources on the web. On six small targets the one skill was level with the plain request (5 to 7 of 12 readings), on six larger ones ahead (11 to 1). `runs/round4/dia-panel/PLAN.md`, on the ARM machine.
- **`dia` read as a person's name:** directly before a Korean title that goes behind a name (teacher, coach, writer) the session may answer without the skill: loaded in 1 of 8 runs on the two worst messages, in 64 of 64 on sixteen ordinary ones. Two wordings of the description were dropped: one started `dia` on Korean messages about the Dia browser and a .dia file (8 of 8, before 0), the other did not mend it. The README names the way round. `runs/round4/dia-load/PLAN.md`, on the ARM machine.
- **`dia`, its failure paths:** not tested. The text gives an agent that stops one more try and names a critic still missing; it says nothing of a judge that fails twice. `dia-panel-failure-2026-12-17/REPORT-step2.md`.
- **A fact given as sourced that no tool result holds** (issue 51, the one issue open): 7 of 20 recorded runs; on Opus 5.6, a true fact from memory given without saying so in 4 runs of 6. Gone: the marking of every fact by how it is known. In its place: "A fact from your memory is said to be from memory", in the six that judge and in dia-techne. `techne-read-2026-12-10/`, `restructure-2026-12-20/REPORT-baseline.md`.
- **dia-warrant, A's contract kept for the head office (K1 part 3):** a possible loss of 8.0.0 against 7.5.0. Gone: the questions first and the second place for an open point. `vocabulary-2026-12-18/REPORT.md`.
- **dia-adjudicate states an open matter flat in the message to a third party** (T-a, line N3): two runs of three; on Opus 5.6 none in 5 runs of two other cases. Its rule is kept in shorter words ("no more than the material shows"). Same report.
- **dia-reductio's task:** its lines hold the break rule open, its key settles it (IFAB Law 3). Settle which before the task is counted again. Same report.
- **dia-counterplan, a watch:** the plan handed back narrowed, in one recorded reply inside `dia`'s panel and in none of three runs since. Gone: the words against it ("not the plan with a part removed"). `counterplan-lead-2026-12-17/REPORT.md`.
- **dia-reductio passes a word limit where it has no tool to count:** 6 runs of 6 on Opus 5.6, and 3 of 5 with no skill. No sentence was found to cause it.
- **Not covered by any trial of the suite:** a critic not told that nobody will answer; a second task for any skill but dia-warrant, dia-adjudicate and `dia`.
- **The texts of 9.1.0 beside one added sentence** naming the job, on new requests: chosen 60 to 28 over ten skills, four requests each, eight for dia-techne. dia-ratchet and dia-regula were level (7:9 each): no difference shown, not worse. `runs/round4/dia-line/PLAN.md`, on the ARM machine.
- **dia-emend:** asked for "the final text, nothing else", it corrects a public fact from memory and does not say so (2 of 2; the text before said it in one line, 2 of 2); told to edit a file in place that lacks what only the user can decide, it writes the gap into the file and says so first (2 of 2; before, 0 of 2).

## Leads

Seen on earlier texts and earlier engines. Each is a lead until a run of the current text shows it; which sentence caused it is not recorded here.

- **dia-warrant** states the target's own account of its evidence as fact (0 of 2 on Opus 5.6), and reads a newly learned fact into a letter before it is settled. `redesign-2026-11-26/stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md` beside it.
- **dia-techne** puts a figure under a label that is not what was computed. `reread-2026-12-03/REPORT.md`.
