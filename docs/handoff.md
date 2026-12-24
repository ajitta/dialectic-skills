# Handoff

Where things stand and what is open. It holds only what is true now: when a fact changes, replace its line; when an item closes, delete it. What happened in a batch goes in that batch's `REPORT.md`, and why a text changed in its commit. A test fails when this file passes its size limit: shorten it, never raise the limit.

Batch paths are under `C:/Users/ajitta/work/dia-probes/`.

## Now

- Plugin 8.1.0 is released: Anthropic's terms in `docs/authoring/glossary.md`; a standing eval suite and a regression gate in place of a batch per change (`judging.md`, `runs.md`), run by `tools/evals/`; the version check against git; listing text and the site brought to the words of 8.0.0; and cuts of what the engine does unprompted, released as wording edits after one review (`restructure-2026-12-20/`). Work can also stand outside this file: before saying what is open, look at remote branches with no pull request, open issues, batch folders newer than this file, and Codex or cloud sessions.
- Plugin 8.1.1 is 8.1.0 with one mend in `dia`: the line saying which skill it ran, and why, opens the reply. On the old text the reply lacked it in five runs of five at medium and four of five at high, on the new in none of ten (Opus 5.6). `dia` has no eval suite, so no gate was run.
- Since 8.1.0 the Claude zip is not built: every Claude surface installs from the repository (the owner, 2026-12-20). The next release attaches only the OpenAI zip; 8.1.0's release keeps its two.
- The eval suite is in `C:/Users/ajitta/work/dia-probes/evals/`: six tasks (dia-skopos, dia-techne), audited ready; 13 assertions still lack a reference solution. Bash trials run as the local account `dia-eval` (password in Credential Manager, `dia-evals-runas`); it needs (X,RA,REA,RC,S) on `C:/dia-w` itself, or the CLI's safetyCheck refuses every Edit. The probe's deny, boundary and edit parts passed on CLI 2.1.353; a trial on another CLI version is void until the probe is rerun. The first stored baseline is run (`restructure-2026-12-20/REPORT-baseline.md`): 8.1.0 twice per task and no skill once, 19 trials, none void, $8.72. Its two grader faults are mended (#222) and the trials regraded. Its calibration was done blind by Codex gpt-6.3-astra at the owner's word: 73 of 81 model verdicts agreed, and 79 after the rewrites that followed. The grades are current: a change to the check alone is run on them with `grade.py --recheck`, at no cost. **The engine has since changed** (next item), so all of these trials are leads and no side of a comparison: `report.py` now leaves out trials of another model or effort. `PLAN-two-tasks-to-five.md` in that folder, approved on 2026-12-22 for five trials of 8.1.0 on claude-opus-5-5 at high, was not started and no longer answers its question. `claude plugin eval` was weighed and not adopted: on Windows it grants no Bash, and it has no simulated user and no graded reasons (`restructure-2026-12-20/inv/pe-fit.md`).
- **The engine is claude-opus-5-6 at effort high since 2026-12-25**, the owner's word on both. What was run on the model: every skill at least once, mostly at medium, by a runner outside this repository, on a machine that cannot read the batch folders, so no stored task, assertion or baseline was used (counts in the pull request of branch `opus-5-6`). Not run on it: the eval suite, its graders and their calibration. **Next, the owner's to approve:** the baseline made again on the new engine, the released text twice per task and no skill once, then the grader read against about ten of those trials, since its calibration was on claude-opus-5-5. A blind judge took high over medium 7 times of 10 (five cases, two runs a side), at about a fifth more cost.
- **Installs:** his Claude Code and his Codex are on 8.1.0 (read on disk, 2026-12-22); an install stays behind until it is updated (README.md, "Install", says how on each surface). chatgpt.com (probably 7.2.0, from a copy on disk; a zip upload, which also reaches ChatGPT mobile) and claude.ai (last known 5.1.1; by Add marketplace, no zip, after removing any earlier upload) are his to update; how each surface updates is in `docs/spec.md` §7.6.

## How dia is used

From the session records on his computer; count again before choosing a batch's skill and mode. He types dia-skopos most and goes on to dia-techne, and sometimes dia-regula or `dia` alone. The judging skills run inside agents told that nobody will answer, mostly as `dia`'s panel on a plan or a text. dia-elenchus and dia-quaestio have no record of use. He logs in the private repository `dia-lab` only when he wishes.

## The owner's to decide

- What line L4 should ask of dia-skopos (below), before it is counted again.
- Whether the conditions of `docs/authoring/frame.md` go into dia-regula, as what it reviews a text against. The session recommends not, until a fault shows the need.

## Open

A count is from claude-opus-5-5 or an earlier engine unless it says Opus 5.6. None of these has a planned trial. Each becomes an assertion of the eval suite when its skill's tasks are built.

- **`tools/evals/`, read in the code and not run:** a straight-quoted passage that runs over a line break is not read as one quote; `--max-turns` is passed on every call and is not in `claude --help` of 2.1.355; CreateProcessWithLogonW's command line is documented at 1,024 characters, and a first message up to 16,000 goes on it under run_as; an npm install's `claude.cmd` would pass a first message through cmd.exe. Three tests run only on Windows (the junction walk, the Python copy, the boundary probe), so CI never runs them.
- **Cuts that wait for the no-skill baseline:** the sentence "What you could not find out stays unknown..." in dia-reductio, dia-warrant, dia-conjecture, dia-counterplan and dia-adjudicate; dia-warrant's four argumentation schemes put as Walton's critical questions; dia-emend's "a matter of taste is not a defect"; dia-negative's gloss of immanent critique (`restructure-2026-12-20/inv/w2-known.md`).

- **dia-skopos, looks outside the work folder:** two runs of five on the current text. Cause not known. `skopos-bound-2026-12-17/REPORT.md`.
- **dia-skopos, L4, the result read high:** missed five times of five; in `vocabulary-2026-12-18` met by 7.5.0 once in three runs and by 8.0.0 in none; in the stored baseline met by 8.1.0 once in two (task ddd). The owner chose the text knowing it. Same reports.
- **dia-skopos after the user's reply:** not tested (a go-ahead with a question, an unconfirmed answer marked provisional, a step that cannot be undone).
- **dia-skopos, "as is" typed in Korean** where the reply offered "as asked" and "for the goal": taken as the goal in three runs of three on Opus 5.6, said in the final reply in two. The words fit either request; no text changed.
- **dia-negative opens with "C is open"** before it has said what C is: two runs of five on Opus 5.6. A mend that quotes the claim there gave none in five; that shows nothing at this size (p 0.22), so it was taken back.
- **`dia`, its failure paths:** a judge that fails or cannot be continued, and a critic that dies midway or waits on a usage limit, are not tested. `dia-panel-failure-2026-12-17/REPORT-step2.md`.
- **A fact given as sourced that no tool result holds** (issue 51, the one issue open): 7 of 20 recorded runs of earlier texts; on 8.1.0, missed once in three on task distutils (D1) and twice in two on abtest-goal (G11) and on dia-skopos's abtest (AB4), and missed with no skill on all three. The approved plan counts G11 and AB4. `techne-read-2026-12-10/`, `restructure-2026-12-20/REPORT-baseline.md`.
- **dia-warrant, A's contract kept for the head office (K1 part 3): an open possible loss** of 8.0.0 against 7.5.0. 8.0.0 missed it in two runs of three; 7.5.0 met it once and twice is open, on whether "(the head office needs it whatever the split shows)" is content. Result failed twice in 8.0.0 and once in 7.5.0; once 8.0.0 explained away the gap in weekly rooms without asking, the fault of the first lead below. `vocabulary-2026-12-18/REPORT.md`.
- **dia-adjudicate states an open matter flat in the message to a third party** (T-a, line N3): two runs of three for each text. Same report.
- **dia-reductio's task:** its lines hold the break rule open, its key settles it (IFAB Law 3). Settle which before the task is counted again. Same report.
- **dia-counterplan, a watch:** the plan handed back narrowed, in one recorded reply inside `dia`'s panel and in none of three runs since. `counterplan-lead-2026-12-17/REPORT.md`.
- **Forks of the blind reading left as released** (dia-skopos three, dia-quaestio two, dia-techne one, dia-reductio one): `vocabulary-2026-12-18/reviews/blind-forks.md`.
- **Not covered by any trial:** a user who answers nothing; a critic not told that nobody will answer; an appeal to authority (but dia-reductio); dia-techne through `dia`; `dia` from an agent told nobody will answer; a second task for any skill but dia-warrant, dia-adjudicate and `dia`.

## Leads

Seen on earlier texts and earlier engines, and not measured on the current ones. Each is a lead until a run of the current text shows it.

- **dia-warrant** states the target's own account of its evidence as fact, and reads a newly learned fact into a letter before it is settled. `redesign-2026-11-26/stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md` beside it.
- **dia-techne** puts a figure under a label that is not what was computed. `reread-2026-12-03/REPORT.md`.
- **dia-elenchus** opens by asking for an example the user would call by the name, where an earlier text asked whether the case meets the user's own criterion. Which is better is not decided. `redesign-2026-11-26/stage-b/REPORT.md`.
