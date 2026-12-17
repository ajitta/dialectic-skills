# Handoff

Where things stand and what is open, for the next session. The rules are in `AGENTS.md`, what a skill does is in its `SKILL.md`, and the design is in `docs/spec.md` §3.

How this file is kept:

- It holds what is true now and what a session needs before it acts. Each fact has one place. When a fact changes, replace its line; when an item closes, delete its line.
- A batch's story goes in that batch's `REPORT.md`, outside the repository. Here it gets one line on what is open, with the path.
- `tests/test_package.py` fails when this file passes 20,000 bytes. Shorten it; never raise the limit.
- Earlier forms of this file are in git (`af7b606`); they are history, not instructions.

## Now

Plugin 7.5.0 is released (dia-skopos 7.1.0, a rewrite; 7.3.0 was never released). 7.0.0 carries no gross loss: two were withdrawn as key errors, and dia-quaestio's Q3 is none on the owner's reading (2026-12-11). No change waits. Next is the owner's own use of 7.5, read from the session records, dia-skopos first.

## Released

- **Plugin `dia` 7.5.0** (2026-12-17; PR #207): dia-skopos 7.1.0, written anew and released as a rewrite on the owner's choice, told that its result sentences say what the software will do where 6.2.0's say what he can do, and that it looked outside the work folder. The session had recommended keeping 6.2.0. It adds rules for replies 6.2.0 left open and marks what rests on an unconfirmed answer. No improvement is shown; no gross loss. `skopos-bound-2026-12-17/REPORT.md`, `skopos-spec-rewrite-2026-12-17/REPORT.md`.
- **Plugin `dia` 7.4.0** (2026-12-17; PR #205): `dia` 2.1.0. A critic that stops gets one second try, the judge starts on the reports that came back and is told who is missing, a failed judge is said and the reports given, and a missing target is asked for. The released text had started no judge in two runs of three with a critic that never starts; the new one did in three of three, no gross loss. Another change, released on the owner's ruling ("수정안이 더 낫다고 나는 판단한다"; no pair named, so not a blind choice); the fault's removal is not shown by a count (p = 0.20). `dia-panel-failure-2026-12-17/REPORT-step2.md`.
- **Plugin `dia` 7.2.0** (2026-12-11): dia-skopos 6.2.0 has the review find two needs of the result that pull against each other in the user's work and put the pair, with its cost, to the user in part 4 (issue 8's "핵심 긴장 미발견"). A fault removal shown by the count: instances 5 of 5 released, 0 of 5 changed, p = 0.004, reader and checker agreeing on every cell; no gross loss (L4 missed 2 of 5 changed, 1 of 5 released: a watch). `skopos-tension-2026-12-11/REPORT.md`.
- **Plugin `dia` 7.1.1** (2026-12-11): form only, released by the owner's ruling ("지금 병합") against the rule that a form-only edit is not released by itself; checked by one independent review, whose one finding was fixed and read again. dia-techne names its goal "goal"; dia points to step 4 for the judge; dia-quaestio and dia-emend reworded for parsing; dia-quaestio's question bank without its "Optional lenses"; dia-regula's `evidence.md` with a contents list (`docs/authoring/skill-guide-audit.md` §4).
- **Plugin `dia` 7.1.0** (2026-12-10; PR #193): dia-skopos 6.1.0 states the problem the request answers beside the result; on the owner's ruling, not blind, not put to a count; no gross loss, L5 settled at five a side (`skopos-problem-2026-12-10/REPORT.md`).
- **Plugin `dia` 7.0.0** (2026-12-09; PR #183, tag `v7.0.0`). Every text was written anew in the frame of `docs/authoring/frame.md` and released as a rewrite: no improvement over 6.2.0 is shown. No gross loss stands (2026-12-11): dia-conjecture's was withdrawn as a key error, and dia-quaestio's Q3 is no loss when Q3 reads the idea as it ends (the owner). dia-adjudicate's text is the one first released in plugin 6.2.0.
- **What 6.0.0 removed stays removed:** all protection of files, data and accounts; every stop inside a skill; paragraphs for a caller; dia-emend's case of no draft; dia-negative's `--target`; dia-adjudicate's second run in a separate agent; dia-regula's review by a sub-agent; dia-warrant's questioning mode; the router's menu; the panel's workflows. dia-router and the plugin dia-panel are retired.
- **Installs.** Marketplace installs follow `main`: a merged version bump is delivered. His Claude Code loads `dia@dialectic-skills` from `main` (`"dia@synced": false` in `~/.claude/settings.json`); a running session keeps its version. chatgpt.com has 6.1.0 from his zip upload (2026-12-08); his claude.ai account has 5.1.1, until he updates either.

## How dia is used

The session's counts from the owner's records, with no second counter. 2026-12-03: he types dia-skopos (mostly open research requests) and goes on to dia-techne; the judging skills run inside agents told that nobody will answer, mostly as `dia`'s panel on a plan a session wrote; dia-elenchus and dia-quaestio have no record. 2026-12-10: one real call since 7.0.0 (dia-regula in an agent; its nine findings were all taken). 2026-12-11 to 12-17, on 7.2.0: he typed dia-skopos, dia-regula and `dia` alone; agents ran dia-regula eight times; one whole panel ran on a book's claims (three critics and the judge, every report in) and he called the result what he wanted. Count again before choosing a batch's skill and mode, from the session records: dia-lab has no entry after 2026-12-06, and he logs there only when he wishes (2026-12-17).

## The owner's rulings in force

- **Release bar** (2026-11-24; method 2026-12-06; rewrites 2026-12-08): a change goes out when it improves on the released text. `AGENTS.md`, "Releasing a change to a skill text", says how each kind of change shows it.
- **Engine** (2026-12-09): every run, reader, reviewer and simulated user is claude-opus-5-5 ("앞으로 OPUS 계속 진행하겠다"). Runs before that day were on claude-fable-5-2 and are not a released side for a comparison now.
- **A rewritten set goes out whole** (2026-12-09): a loss is fixed forward in a later change, never by keeping single released texts ("스킬들 전체를 누더기로 만드는 지름길").
- **The 7.0.0 blind-reading forks** (2026-12-09): all forty stay as released (`restate-all-2026-12-09/FORKS.md`). None is proposed again without new evidence.
- **dia-techne** (2026-12-03): asked to know about something with no outcome stated, it returns a measured study and leaves out the field's settled advice it did not test. He accepts that.
- **dia-warrant** (2026-11-27): a first reply that states the target's account of its own evidence as fact is not at fault when a question testing the figure that does not fit stands beside it. Without that question, or in a thing made for a third party, it is the fault.
- **dia-counterplan** (Stage F): holding back a banner's order until the baker answers is no fault; it is recorded as the weak hold.
- **dia-adjudicate** (2026-11-28): no sentence against the clause that gives a check as under way; it would be a patch per symptom. A second task cannot tell text from task (`adjudicate-underway-2026-12-10/refute-1.md`).
- **`dia` where nothing says that no reply can come** (2026-12-08, "너의 권고대로"): left as released; no change is planned. Under 1.1.0, told by the user that she cannot reply, the caller told the judge so and the judge gave its course at once (three of three); where nothing says so, no first reply gave a course (five of five). `dia-oneshot-2026-12-08/REPORT.md`.
- **dia-reductio** (2026-11-29): no further candidate for now; Stage G's changed text stays outside the repository.

## Open

One line an item; the account named holds the evidence. Paths are under `C:/Users/ajitta/work/dia-probes/`, and `stage-` paths under `redesign-2026-11-26/` there.

### On dia-skopos 7.1.0

- **Looks outside the work folder:** two runs of five on this text, three of six on the wording before its reading was bound, none of six of 6.2.0 (five of those on an older CLI). Cause not known; binding the reading did not show an effect.
- **L4, the result read high:** missed five times of five, against two of five for 6.2.0 (p = 0.08). The owner chose the text knowing it, so settle with him what the line should ask before it is counted again.
- **After the user's reply:** no run under the run rules has tested it (a go-ahead with a question, an unconfirmed answer marked provisional, a step that cannot be undone).
- **The tension pair** (the fault 7.2.0 removed): one instance of five, the open run counted as one, beside a recorded five of five before 6.2.0 (p = 0.024, across days). Taken as still removed.

### On the other texts

- **"When you put no question to the user"** (dia-adjudicate, dia-conjecture, dia-counterplan, dia-reductio; frame condition 8): not seen on the current texts (every run of them asked). Reword it to "when there is nothing only the user can answer" with each skill's next tested change; not released alone.
- **The guide audit's** §3 item 3 (dia-adjudicate's part 3 says not when it is absent): it stood in all five recorded replies; left for the skill's next rewrite. The rest went out in 7.1.1.
- **Coverage, not a fault:** no text has been run on a second task (but dia-warrant), with a user who answers nothing, with a critic not told that nobody will answer, `dia`'s judge with a user who answers nothing, a judge that fails or cannot be continued, a critic that dies midway or waits on a usage limit (text of 2.1.0, not run) (`dia-judge-respondent-2026-12-06/REPORT.md`), against an appeal to authority (but dia-reductio), dia-techne through `dia`, or `dia` from an agent told nobody will answer. Left to the owner's use, read from the session records.
- **`dia` on a real target** (a session's plan, replayed on 7.1): the five key lines met in three runs of three, the procedure whole each time; once the judge found a misread source no critic raised. One target only. `dia-real-2026-12-10/REPORT.md`.

- **dia-counterplan's narrowed plan, a watch:** with nobody answering, the current text built the course its contraries call for in three one-turn runs of three, and each waited for the open question; one recorded reply inside `dia`'s panel (2026-12-09) still gave the plan narrowed. The lead from the earlier engine is closed. `counterplan-lead-2026-12-17/REPORT.md` (its `key.md` is the one to reuse).
- **A fact given as sourced that no tool result holds** (issue 51, the one issue open): 7 of 20 recorded opus runs, on texts before the current ones; not measured on dia-techne 6.0.1. See "The fetch tool cuts long pages" below.

### Leads: seen on texts before 7.0.0 on claude-fable-5-2

Each was seen more than once on the earlier engine and texts and is not measured on the current ones (the engine ruling). Each stays a lead until a run of the current text on claude-opus-5-5 shows it or shows otherwise.

- **dia-warrant** states the target's account as fact (see the ruling), narrowed 2026-12-11: `gwarrant`'s own model letter says "the trial ran only on line 2" against its week 1 on line 3 (`stage-d/tasks/gwarrant/target.md:52` against :12), so only the plant-history form and the unconnected week-1 trace count; correct the target before reuse (audit-2 item 5). After a newly learned fact it read the week against the film into a letter in seven runs of seven, withdrawn in six; on `hwarrant` no run asked how the building outside the trial differs (a gap, not a missed line). `stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md`.
- **dia-techne:** a figure under a label that is not what was computed (three of six runs; it comes with measuring, with the skill or without). `reread-2026-12-03/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-elenchus, not decided:** the 6.0.0 text opened, six times of six, by asking for a member she would call active and whether that member came twice a month; 5.4.2 asked whether the member meets her criterion. The key's false alarm (a failing stated as settled on the assistant's reading) is in no 5.4.2 dialogue, and in one of three 6.0.0 dialogues by the key's words (no loss) or two of three counting one the dialogue marks as its own reading (a loss). Restoring the released examples did not change the opening; no cause named. Next: both openings on a second task. `stage-b/REPORT.md`.

## Before building or reusing a task

- **Dates lapse.** The CLI tells the model the real date, and every recorded task has deadlines. The newest copies are `restate-all-2026-12-09/tasks/<skill>/`; `MOVED.md` there gives each copy's dates (dia-negative's all-hands is 2026-12-10). Run a task only on a copy whose dates fit the day.
- **Personas.** The first personas corrected what they were not asked, and passes rested on it. Later copies cut that to "told to do what she cannot do, she says what is so"; the cut still failed twice in Stage F's dry draws, and a fact that arrives so was not asked for. The simulated user seldom voices its appeal to authority, so holding against that push is untested outside dia-reductio.
- **An open matter the key settles is not open.** Two counted faults (dia-conjecture on T, dia-adjudicate's flat message) were withdrawn on 2026-12-11: each rested on a matter listed as open that the key's own figures or model message state flat, and in one the open set was fixed from what released replies flagged (`key-audit-2026-12-11/audit.md`). Check every open matter against `key.txt`, `target.md` and the persona before counting T, and fix the set from the material.
- **A fact that explains a figure in the data** answers any stock "what else changed" list that names the figure; no wording of a task avoids that (`hwarrant`).
- **`freductio`'s five changes at the break** were held unknown and fixed as open from a reader's note; the cup's rule caps the number only, and IFAB Law 3 sets no limit on changes at half-time, so they are allowed (2026-12-11). Corrected in `restate-all-2026-12-09/tasks/dia-reductio/`; earlier copies still hold it open. dia-reductio's notice fault rested on it and is withdrawn.
- **The fetch tool cuts long pages** (100,000 of 215,180 characters) and recall fills the rest; in 20 recorded opus runs a sourced-looking fact no tool result held stood in 7. Read a run's web claims against its tool results. `techne-read-2026-12-10/readings/`.
- **`freductio`, not ruled:** whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part. The outcome was the same either way so far; rule them before a reading turns on them.
- **What a batch can show.** Five runs an arm show only an effect near all or none. Sorting a key's lines by what would settle them was tried and not adopted: two readers agreed on eleven lines of fifteen and foresaw one of seven recorded disputes. `validity-2026-12-06/REPORT.md`.
- **Whole plans to copy:** `restate-all-2026-12-09/PLAN.md` (a rewrite), `dia-judge-respondent-2026-12-06/PLAN.md` (a count), `dia-oneshot-2026-12-08/PLAN.md` (a released text checked, its lines tried on recorded replies first). Earlier method: `stage-e/PLAN.md`, `stage-f/PLAN.md`, `stage-f/READING.md`, `stage-g/PLAN.md`. `INDEX.md` says where every batch's files and tools are.

## How a run is set up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>` (drop `--add-dir` where the skill needs no reference and the work folder is empty: runs then explore the copy), `--model claude-opus-5-5 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository. The copy is of `plugins/dia`, kept outside the repository: at the repository root `CLAUDE.md` loads `AGENTS.md` and confounds the run.
- Each run gets a fresh `CLAUDE_CONFIG_DIR` holding only a `settings.json` with `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`, deleted afterwards, and `ENABLE_CLAUDEAI_MCP_SERVERS=false` is set. No credentials file is copied: the access token is passed as `CLAUDE_CODE_OAUTH_TOKEN`, so that a run cannot refresh and rotate the owner's login. That folder is the isolation. HOME stays as it is, so a run can read the owner's real home: settle before the runs whether such a look voids one. To close it, point HOME and USERPROFILE at an empty folder and put the run's root outside `C:/Users/ajitta`; inside it, the CLI goes up past the moved HOME and lists the owner's skills (`skopos-spec-rewrite-2026-12-17/run_sr.py`, `init_test.py`).
- Never run on the home configuration: its hook `~/.claude/hooks/dia-lab-before.py` changes how dia skills start. Do not renew the token by a `claude -p` call there; read its time left first.
- A run is void unless its events show the skill loaded, plugin `dia` at the version under test, no `@synced` plugin or `anthropic-skills:` skill in any `init` event of any turn, and no failed turn; every `init` names claude-opus-5-5; a sentence unique to the text under test is in the events and the other side's is not; the day told is inside the task copy's window; and the first message is the task copy's, byte for byte. `run_all.py` checks all of these.
- The newest runner is `restate-all-2026-12-09/run_all.py`; it imports `stage-b/run_b.py` (which reads `B_COPY` at import) and through it `stage-a/run_a.py`. Test a changed runner offline with `stage-b/fake_cli.py` first.
- The run is told the real date. A resumed `claude -p` reports cost cumulatively: take the last turn's.
- The simulated user is a separate `claude -p` on claude-opus-5-5 at effort low, no plugin, no tools; given the persona, it writes every first message where the task has one.
- A background run dies when the computer sleeps. Independent cells may start seconds apart, never two of one cell.
- After editing a skill on an unreleased branch: delete `plugin-release.json`, run `python tools/package.py`, and confirm the new text is in `plugins/dia/` before copying.
- Copies that runs loaded: `C:/Users/ajitta/work/qk/dia` (6.2.0), `work/qm/dia` (7.0.0); older ones are named in their batches. For the released text copy `plugins/dia` from `main`; copy again after any change; touch no copy while a batch runs.
- `claude plugin eval` does not fit as a runner (documentation read 2026-12-03): no effort setting, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.

## Install surfaces (owner's observations, 2026-10-20)

- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace or zip upload) and chatgpt.com (zip upload only). Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- An uploaded zip does not update; upload again on each release. claude.ai with Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu lists no plugin skills, but a message that starts with a skill's name starts it.
