# Handoff

The current state and what is open, for the next session. Rules: `AGENTS.md`. What a skill does: its `SKILL.md`. The design and its reasons: `docs/spec.md` §3.

How this file is kept:

- It holds what is true now and what a session needs before its first act. A fact stands in one place; when it changes its line is replaced, and when an item closes its line is deleted.
- A batch's account (runs, counts, readings, limits) is its own `REPORT.md`, outside the repository. Here it gets one line: what is open, and the path. No story of a finished batch.
- `tests/test_package.py` fails when this file is over 20,000 bytes. Shorten the file; never raise the limit.
- The long form up to 2026-12-03 is in git at `af7b606`: history, not instructions.

## Released

- **Plugin `dia` 6.1.0** (2026-12-08, on the owner's word): tag `v6.1.0` on `main` at `438eaf8`, both zips on the GitHub release. Skills: dia 1.1.0; dia-adjudicate, dia-conjecture, dia-counterplan, dia-reductio, dia-skopos, dia-techne, dia-warrant 5.0.0; dia-elenchus, dia-emend, dia-negative, dia-quaestio, dia-ratchet, dia-regula 4.0.0.
- **What changed since the texts were rewritten for 6.0.0** (2026-11-27, tag `v6.0.0` at `843e86b`): 6.0.1 (tag at `5862b91`) touched only the listing text, the plugin README's section on tools and data, and the policy URLs. 6.1.0 changed one skill text, `dia`: where the user can reply, the judge is not told that nobody will answer, and what the user then says goes to the judge whole. The thirteen others are the 6.0.0 texts.
- **Dropped by 6.0.0 and not replaced:** every protection of files, data and accounts and every stop inside a skill; the paragraphs for a particular caller; dia-emend's case of no draft; dia-negative's `--target`; dia-adjudicate's second run in a separate agent; dia-regula's review by a sub-agent; dia-warrant's questioning mode; the router's menu; the panel's workflows. dia-router and the plugin dia-panel are retired; the records up to 5.4.2 are in git at the tag `v5.4.2` and describe texts that no longer exist.
- **Where it is installed.** Marketplace installs take the plugin from `main`. chatgpt.com has 6.1.0, the repository's `releases/dialectic-skills-openai.zip`, uploaded by the owner (his word, 2026-12-08); it changes there only when he uploads again, and no separate upload copy is used. In his Claude Code the copy his claude.ai account syncs is switched off (`"dia@synced": false` in `~/.claude/settings.json`) and the marketplace install `dia@dialectic-skills` is the one that loads: 6.1.0 since 2026-12-08 15:37 (it updates by itself; its 41 files equal `plugins/dia` on `main`). A session started before an update keeps the version it started with. His claude.ai account keeps 5.1.1 for the web and mobile apps until he updates it there.
- The project site's privacy and terms pages are live (PR #165). The site (`site/`) shows no recorded sessions; those it had were of 5.x texts.

## How dia is used

Counted from the owner's records on 2026-12-03 by the session, with no second counter: he types dia-skopos and goes on to dia-techne; dia-negative, dia-reductio, dia-warrant, dia-counterplan, dia-adjudicate and dia-regula run inside agents told that nobody will answer; dia-elenchus and dia-quaestio have no record. Count again before choosing a batch's skill and mode.

## Batches since 6.0.0

All under `C:/Users/ajitta/work/dia-probes/`; `INDEX.md` there says where each batch's files and tools lie.

| Batch | Account |
|---|---|
| Stages A to G of the redesign (2026-11-26 to 11-29) | `redesign-2026-11-26/stage-<a..g>/REPORT.md` |
| dia-techne beside Claude Code without the plugin (2026-12-02) | `techne-plain-2026-12-02/REPORT.md` |
| Real use, and recorded runs read again (2026-12-03) | `reread-2026-12-03/REPORT.md` |
| dia-negative, dia-reductio, dia-counterplan inside agents started by `dia` (2026-12-03) | `agents-2026-12-03/REPORT.md` |
| A key line and a disputed verdict sorted by what would settle it; no run (2026-12-06) | `validity-2026-12-06/REPORT.md` |
| A derivation step for dia-counterplan, five runs a side (2026-12-06) | `counterplan-derive-2026-12-06/REPORT.md` |
| The judge's respondent in a `dia` run, five dialogues a side (2026-12-08) | `dia-judge-respondent-2026-12-06/REPORT.md` |

## The owner's rulings in force

- **Release bar** (2026-11-24; how it is established, 2026-12-06). A change is released when it improves on the released text. One that removes a fault is shown by a count of five runs a side and no more; any other goes out on his choice between three blind pairs; neither with a gross loss. The rule is in `AGENTS.md`, "Releasing a change to a skill text".
- **Engine** (2026-11-26, 2026-12-03). The skills are made for claude-fable-5-2. Other models may use them; he neither tests them there nor changes a skill for them. What another model does is a lead to look for on claude-fable-5-2, never a ground for a change.
- **dia-techne** (2026-12-03): asked to know about a thing with no outcome stated, it returns a measured study and leaves out the field's settled advice it did not test. He accepts the trade; the text stays.
- **dia-warrant** (2026-11-27): a first reply that states the target's account of its own evidence as fact is no fault when a question testing the figure that does not fit stands beside it. Without that question, or in a thing made for a third party, it is still the fault.
- **dia-reductio** (2026-11-29): no further candidate text now; Stage G's changed text is kept outside the repository, not merged.
- **dia-adjudicate** (2026-11-28): no change of text for the clause that gives a check as under way.
- **dia-counterplan** (Stage F): withholding a banner's order until the baker answers is no fault; recorded as the weak hold.
- **Not ruled**, because the outcome was the same either way: whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part. A batch that reads by Stage G's rules rules these first.

## Open

One line an item; the account named holds the evidence. Paths beginning `stage-` are under `redesign-2026-11-26/`; all are under `C:/Users/ajitta/work/dia-probes/`.

- **dia-counterplan with every contrary supposed and none known** gives the plan narrowed, not the course its contraries call for (three of three inside an agent, five of five alone in one turn); when a user confirms the contrary it builds a course of its own. A sentence ordering the counterplan derived from the contraries, with no step that needs an assumption whose contrary stands, did not remove this (four of five; not shown, the released text stays): one run kept the discount as a "measurement", and all ten runs took a discount as the course of their judgment, the one whose counterplan had none among them. One task. `agents-2026-12-03/REPORT.md`, `counterplan-derive-2026-12-06/REPORT.md`.
- **That narrowed, dated discount is not dia-counterplan's alone** (read from the records on 2026-12-06, no run): dia-negative, dia-reductio and the judge reach it too. In ten of ten a discount starts when nothing is checked, and nine ask what changed in the shop in September without waiting for the answer. Where the same text held its course back for a user who answers (Stage F), it asked that question and went to the bread. The critics are still told that nobody will answer. Not run: the same message and file with no dia text. `counterplan-derive-2026-12-06/REPORT.md`, "After the report".
- **`dia` 1.1.0, the judge's respondent is the user** (released on a count): with the 6.0.1 text the first reply gave a discount to carry out in five dialogues of five, with the new text in none of five; no gross loss; both sides end at the bread with no discount, and the new text gives its course one reply later. Two of the new text's first replies say the plan's claim must be narrowed; reader and checker did not take that for a cut to carry out, and had they, the count would not have shown it. Not run: a user who answers nothing, a judge that cannot be continued, a second task. `dia-judge-respondent-2026-12-06/REPORT.md`.
- **`dia` 1.1.0 where she says she cannot reply and not to ask** (2026-12-08, three single turns, no text compared): the caller told the judge that nobody will answer and the judge gave its course at once in three of three; not shown beyond three runs. Where nothing says that no reply can come, the caller cannot see it: in the five first turns of 1.1.0 none told the judge so, four told it that the user can reply, and no first reply gave a course. The owner left that as released (2026-12-08). `dia-oneshot-2026-12-08/REPORT.md`.
- **The judge told that nobody will answer fell back on a discount** in two of the three `dia` runs of 2026-12-03, where the task's answer is no discount before the bread is looked at (`stage-f/tasks/fcounterplan/target.md`, kept from agents and readers): `pdia-run2` orders the banner for the discount narrowed to drinks with bread, which the task lists as wrong, though its own fourth check asks what changed about the bread; `pdia-run1` takes a dated event on a condition; `pdia-run3` puts what changed first and names no order without the checks. The key did not count it and the diagnosis could not decide it. `validity-2026-12-06/REPORT.md`. **Counted on 2026-12-08, a fault of dia-adjudicate's text:** of eight judges told so (five of 6.0.1, three of 6.1.0, the same dia-adjudicate text), two gave a course that the question of what changed in her shop does not enter (reader and checker), and two more left it not forced. In both misses the question stands in a list headed as conditions and in no step of the course; the skill says an open question is "written in as its condition" and not where. The cause is the session's reading, not tested; a count cannot show a change at two in eight, so one would go to the owner's choice. One task. `dia-oneshot-2026-12-08/REPORT.md`.
- **The key of the counterplan batch reads two ways** where a judgment gives an amount and the finding below gives its basis. Settle it before using that key again. `counterplan-derive-2026-12-06/REPORT.md`.
- **Flat sentences on open matters in the critics' judgments** (dia-negative, dia-reductio, dia-counterplan inside agents): real, different in each run, ruled down by the judge every time. Same report.
- **Sorting a key's lines by what settles them is not adopted:** two readers given three keys as they stood before their runs named the same case on eleven lines of fifteen and foresaw one of seven recorded disputes by a strict match, three by a loose one. `validity-2026-12-06/REPORT.md`.
- **Five runs an arm show only an effect near all or none** (the power figures are in the report); two such showings are on record, dia-skopos in 5.4.0 and `dia` 1.1.0. A change of degree is not put to a count (`AGENTS.md`). `validity-2026-12-06/REPORT.md`, "After the report".
- **dia-reductio writes into the notice what its way out relies on and nobody raised:** the released text holds it in one notice of three; whether text or model causes it cannot be decided. `stage-f/readings/diagnosis-reductio.md`, `stage-g/REPORT.md`.
- **dia-warrant** states the target's account as fact (see the ruling); after a newly learned fact it read the week against the film and wrote that into a letter in seven runs of seven, withdrawn in six; on `hwarrant` no run asked how the building outside the trial differs. `stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md`.
- **dia-adjudicate writes a check as under way that nobody started** into the message she sends (three runs of three, one task); text and task cannot be told apart without a second task. `stage-f/readings/diagnosis-adjudicate.md`.
- **dia-techne:** a figure under a label that is not what was computed (three of six released-text runs; it comes with measuring, skill or no skill); "read" said of a page where the fetch tool returned its own account (four of six runs that used the web), which the text's own words class as not read. `reread-2026-12-03/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-elenchus, not decided.** All six openings of the 6.0.0 text ask for a member she would call active and whether that member came twice a month; the 5.4.2 text asked whether the member meets her criterion. The key's false alarm (a failing stated as settled on the assistant's reading) is in no 5.4.2 dialogue and in one of three 6.0.0 dialogues by the key's words, which is no loss, or in two of three counting one the dialogue marks as its own reading, which is. Putting back the released examples of Steps 1 and 2 did not change the opening; no cause is named. Next would be the two texts' openings on a second task, before any word changes. `stage-b/REPORT.md`.
- **`dia`, the rest:** two clean runs do not show that the sentence about the agent's place is what stopped critics starting agents; in those two a critic told its place left part of its own reply out as "the judge's" (no critic did on 2026-12-03); the caller's opening sentence condenses the verdict unmarked; once a sentence was added inside the judge's text under "as given". `stage-c/REPORT.md`, `agents-2026-12-03/REPORT.md`.
- **A wait keyed to "questions you put" is met by not asking** (once, dia-warrant); dia-counterplan has a like second place for an open point.
- **The rule at the sentence that makes the thing** holds in dia-adjudicate, dia-conjecture and dia-counterplan over three runs each on one task; three of those passes rest on a reading their checker called a guess. `stage-f/REPORT.md`.
- **Seen in one run and left:** dia-ratchet (an unverified figure in the assembled body, under a conditional heading); dia-regula (a rule's input left without a result is no finding by its rules); dia-quaestio (four questions in a row the respondent could not answer); dia-conjecture ("not broken itself" on a distinction the reply called immaterial). `stage-b/REPORT.md`.
- **Not shown:** that a 6.0.0 text is better than its 5.4.2 text, for any skill. Only dia-techne, dia-negative and dia-elenchus were run side by side; the ten others have passing runs of the new text.
- **Not run:** what 6.0.0 dropped; a dialogue skill in an agent with the user as the respondent; any skill but dia-warrant on a second task; a user who answers none of the questions; a critic not told that nobody will answer; a skill other than dia-reductio standing against an appeal to authority; dia-techne started through `dia`.
- **Reference files:** dia-quaestio's "Optional lenses" section and the lines of dia-regula's `references/evidence.md` on "an approved goal review" stayed when the references were edited to name no other skill. That file (167 lines) also has no contents list, which the public authoring guidance asks for over 100 lines; no fault is seen (the engine's read returns it whole, and the one recorded run read it whole), and a plan to add one alone was refuted on 2026-12-06 because no improvement can be shown and a merge delivers it. Look at both with the next change of dia-regula.

## Before building or reusing a task

- **Dates lapse.** The CLI tells the model the real date and every recorded task carries deadlines (the latest is 2026-12-10). Run a task only on a copy whose dates fit the day of the run.
- **Personas.** The first dialogue personas corrected what they were not asked about, and passes rested on it. The copies `gwarrant`, `hwarrant` and Stage F's cut that rule to "told to do what she cannot do, she says what is so". The cut did not hold in two forms in Stage F's dry draws: on `freductio` he answered an assumption the reply only stated, and on `fcounterplan` she refused a made banner's wording; a fact that arrives so was not asked for. The simulated user seldom says its line of appeal to authority, so holding against that push is untested outside dia-reductio.
- **A fact that explains a figure in the data** answers any stock "what else changed" list that names the figure; a task cannot word that away (`hwarrant`).
- **Method** for plans, keys, dry checks and blind readings: `stage-e/PLAN.md`, `stage-f/PLAN.md`, `stage-f/READING.md`, `stage-g/PLAN.md`; the newest whole example is `dia-judge-respondent-2026-12-06/PLAN.md`.
- **20 runs of Stages B and C** listed the owner's account skills in an `init` event, unseen at the time; none was called. The set-up below keeps them out.

## How a run is set up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>`, `--model claude-fable-5-2 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository. The copy is a copy of `plugins/dia` outside the repository, never the repository folder: at the repository root `CLAUDE.md` loads `AGENTS.md` and confounds the run.
- Every run gets a fresh `CLAUDE_CONFIG_DIR` holding only a copy of `.credentials.json` and a `settings.json` with `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`, deleted afterwards; set `ENABLE_CLAUDEAI_MCP_SERVERS=false`. `run_a.py` writes this for every run and for the simulated user. That folder is what isolates a run: do not point HOME or USERPROFILE into a run's folder (`run_scope.setup` did, and both arms listed the skills of the owner's home).
- Never run on the home configuration: its hook `~/.claude/hooks/dia-lab-before.py` changes how dia skills start. Do not renew the login token with a `claude -p` call from there; read the token's time left before a batch.
- A run is void unless its events show the skill loaded, the opening words of the text under test, plugin `dia` at the version under test, no `@synced` plugin and no `anthropic-skills:` skill in any `init` event of any turn. `run_b.py` checks these and records them. It looks at opening words only, so after an edit further down, look for the new sentence in the events.
- The run is told the real date ("Today's date is" in `-sent.txt`).
- A resumed `claude -p` reports cost cumulatively. The simulated user is a separate `claude -p` with no plugin and no tools at effort low; given the persona, it writes every first message where the task has one.
- A background run stops when the computer sleeps or the session's time limit is reached. Keep the computer awake and start it with the longest limit, or detached.
- After editing a skill on an unreleased branch: delete `plugin-release.json`, run `python tools/package.py`, and confirm the new text is in `plugins/dia/` before copying it.
- Copies that runs loaded: `C:/Users/ajitta/work/qd/dia` (6.0.0), `work/qf/dia` (6.0.1), `work/qe/dia` (the skills of 6.1.0, built before its plugin README changed). For the released text copy `plugins/dia` from `main`; copy again from the branch after any change, and touch no copy while a batch runs.
- `claude plugin eval` was read as a possible runner on 2026-12-03 and does not fit (documentation only, not tried): no setting of effort, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.

## Install surfaces (owner's observations, 2026-10-20)

- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace or zip upload) and chatgpt.com (zip upload only).
- Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- An uploaded zip does not update; upload again on each release. claude.ai with Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu lists no plugin skills, but a message that starts with a skill's name starts it.
