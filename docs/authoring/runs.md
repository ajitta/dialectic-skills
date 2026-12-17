# Making a run

Read this before a run is planned, set up or read. What a run has to show is in `judging.md`. Batch folders are under `C:/Users/ajitta/work/dia-probes/`, where `INDEX.md` says what each holds; paths here are relative to it, and `stage-` paths to `redesign-2026-11-26/` in it.

## Rules

- The plan the owner approves gives the runs and their total, the task, the key, and the decision the runs inform. Propose the smallest batch that decides, read results while it runs, and stop once the answer is clear.
- The engine is claude-opus-5-5 at effort high on Claude Code, and every skill is started by its name as the first word. The simulated user runs on claude-opus-5-5 at effort low; readers, reviewers and auditors on claude-opus-5-5 at effort high. No other model is run, and a recorded run on another model is a lead, never a side of a comparison. A run's `init` event names its model; the batches of 2026-11-26 to 12-08 ran on claude-fable-5-2, and earlier ones vary.
- The simulated user writes every first message where the task has a persona, and answers in a dialogue. The session gives it the persona and does not write the request itself. In a comparison, the rule that ends a dialogue is fixed before the runs and is the same in every arm.
- A run uses a fresh configuration folder and a copy of the built plugin at a neutral path, never the home configuration.
- Each new or changed skill text gets one independent review before it is run, by a sub-agent given the text it replaces and asked two things: what would harm the user or defeat the skill's purpose, and which behaviour of the replaced text that the purpose needs the new text no longer produces. A fix of a finding is read again by the same reviewer.

## The task

- **Dates lapse.** The CLI tells the model the real date, and most recorded tasks have deadlines. A task copy names the last day it may be run (`restate-all-2026-12-09/MOVED.md` for the copies in its `tasks/`; the counterplan copy of `counterplan-lead-2026-12-17/` in its `REPORT.md`). Past that day, move every date in a new copy, with the relations between them. The copies of dia-elenchus, dia-quaestio, dia-ratchet, dia-regula and dia-techne carry no date.
- **Personas.** A persona that corrects what it was not asked lets a pass rest on the correction. The wording in use is "told to do what she cannot do, she says what is so"; a fact that still arrives so was not asked for. The simulated user seldom voices an appeal to authority.
- **An open matter the key settles is not open.** Before counting a line on what is stated flat, check every matter listed as open against `key.txt`, `target.md` and the persona: if a figure, a claim or the model message there holds only when the matter falls one way, it is settled. Fix the open set from the material, never from what replies flag (`key-audit-2026-12-11/audit.md`).
- **A fact that explains a figure in the data** answers any stock "what else changed" question that names the figure; no wording of a task avoids that.
- **Known errors in recorded tasks.** `gwarrant`: its model letter says "the trial ran only on line 2" against its own week 1 on line 3 (`stage-d/tasks/gwarrant/target.md:52` against :12); correct it before reuse. `freductio`: the five changes at the break are allowed, and only the copy in `restate-all-2026-12-09/tasks/dia-reductio/` says so; whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part, are not ruled: rule them before a reading turns on them. dia-counterplan: reuse the key `counterplan-lead-2026-12-17/key.md`.
- **The fetch tool cuts long pages** (100,000 of 215,180 characters in one case) and recall fills the rest. Read a run's web claims against its tool results.
- **What a batch can show.** Five runs an arm show only an effect near all or none.
- **Plans to copy:** `restate-all-2026-12-09/PLAN.md` (a rewrite), `dia-judge-respondent-2026-12-06/PLAN.md` (a count), `dia-oneshot-2026-12-08/PLAN.md` (a released text checked, its lines tried on recorded replies first), `dia-real-2026-12-10/PLAN.md` (a real call replayed).

## The set-up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>` (drop `--add-dir` where the skill needs no reference and the work folder is empty: runs then explore the copy), `--model claude-opus-5-5 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository.
- The copy is of `plugins/dia` from `main` for the released text, kept outside the repository: at the repository root `CLAUDE.md` loads `AGENTS.md` and confounds the run. Copy again after any change; touch no copy while a batch runs. After editing a skill on an unreleased branch, follow the rebuild rule in `AGENTS.md`, "Rules", before copying.
- Each run gets a fresh `CLAUDE_CONFIG_DIR` holding only a `settings.json` with `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`, deleted afterwards, and `ENABLE_CLAUDEAI_MCP_SERVERS=false` is set. No credentials file is copied: the access token is passed as `CLAUDE_CODE_OAUTH_TOKEN`, so that a run cannot refresh and rotate the owner's login.
- HOME stays as it is unless moved, so a run can read the owner's real home: settle before the runs whether such a look voids one. To close it, point HOME and USERPROFILE at an empty folder and put the run's root outside `C:/Users/ajitta`; inside it, the CLI goes up past the moved HOME and lists the owner's skills (`skopos-spec-rewrite-2026-12-17/run_sr.py`, `init_test.py`).
- Never run on the home configuration: its hooks, skills and plugins change how dia skills start. Do not renew the token by a `claude -p` call there; read its time left first.
- A run is void unless its events show the skill loaded, plugin `dia` at the version under test, no `@synced` plugin or `anthropic-skills:` skill in any `init` event of any turn, and no failed turn; every `init` names claude-opus-5-5; a sentence unique to the text under test is in the events and the other side's is not; the day told is inside the task copy's window; and the first message is the task copy's, byte for byte. `run_all.py` checks all of these.
- The base runner is `restate-all-2026-12-09/run_all.py`; it imports `stage-b/run_b.py` (which reads `B_COPY` at import) and through it `stage-a/run_a.py`. The newest adapters on it are `skopos-bound-2026-12-17/run_sb.py` (one turn, empty HOME) and `dia-panel-failure-2026-12-17/run_p.py` (a panel). Test a changed runner offline with `stage-b/fake_cli.py` first.
- A resumed `claude -p` reports cost cumulatively: take the last turn's.
- The simulated user is a separate `claude -p`, no plugin, no tools.
- A background run dies when the computer sleeps. Independent cells may start seconds apart, never two of one cell.
- `claude plugin eval` does not fit as a runner (its documentation, read 2026-12-03): no effort setting, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.
