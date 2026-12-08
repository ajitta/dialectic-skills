# Handoff

The current state and what is open, for the next session. Rules are in `AGENTS.md`; what each skill does is in its `SKILL.md`; the design and the reasons the texts carry are in `docs/spec.md` §3.

How this file is kept:

- It holds only what is true now and what a session needs before its first act. A fact is stated once; when it changes, its line is replaced, and when an item closes, its line is deleted.
- A batch's account (what was run, the counts, the readings, the limits) is the batch's own `REPORT.md`, outside the repository. Here it gets one line: what is open, and the path. No narrative of a finished batch is written here.
- `tests/test_package.py` fails when this file is over 20,000 bytes. When it does, shorten the file; do not raise the limit.
- The long form this file had up to 2026-12-03 is in git at commit `af7b606`. It is history, not instructions.

## Released (2026-11-27)

- Plugin `dia` 6.0.0: tag `v6.0.0` on `main` at `843e86b`; the GitHub release carries both zips. Skills: dia 1.0.0; dia-adjudicate, dia-conjecture, dia-counterplan, dia-reductio, dia-skopos, dia-techne, dia-warrant 5.0.0; dia-elenchus, dia-emend, dia-negative, dia-quaestio, dia-ratchet, dia-regula 4.0.0.
- dia-router and the companion plugin dia-panel are retired; the records up to 5.4.2 are in git at the tag `v5.4.2` and describe texts that no longer exist.
- What 6.0.0 dropped from 5.4.2 and did not replace: every protection of files, data and accounts and every stop inside a skill; the paragraphs for a particular caller; dia-emend's case of no draft; dia-negative's `--target`; dia-adjudicate's second run in a separate agent; dia-regula's review by a sub-agent; dia-warrant's questioning mode; the router's menu; the panel's workflows.
- OpenAI zip on chatgpt.com: 5.3.0, uploaded by the owner (his word, 2026-11-24); a later version is there only once he uploads it.
- In the owner's Claude Code the copy of dia that his claude.ai account syncs is switched off with `"dia@synced": false` in `~/.claude/settings.json`; the marketplace install `dia@dialectic-skills` 6.0.0 is the one that loads. His account keeps 5.1.1 for the web and mobile apps until he updates it there.

## State (2026-12-08)

The project site's privacy and terms pages are live (PR #165). Plugin 6.0.1 (tag `v6.0.1` at `5862b91`) changed the listing text, the plugin README's section on tools and data, and the policy URLs, and no skill text. Plugin 6.1.0 (released 2026-12-08 on the owner's word) changes one skill text, `dia` 1.0.0 to 1.1.0: in a `dia` run the judge is not told that nobody will answer where the user can reply, and what the user then says goes to the judge whole; the plugin README says the same. The twelve others are as in 6.0.0. Marketplace installs take the plugin from `main`; the tag `v6.1.0` is on `main` at `438eaf8` and the GitHub release carries both zips. What goes to OpenAI is the repository's own zip, `releases/dialectic-skills-openai.zip` at 6.1.0, the same file as the release asset (owner, 2026-12-08: "저장소 zip 그대로 올릴게"); it carries the policy URLs, and he has yet to upload it. The separate upload copy named here before was not found on this computer and is not used.

How dia is used (counted from the owner's records on 2026-12-03, by the session and no second counter): he types dia-skopos and goes on to dia-techne; dia-negative, dia-reductio, dia-warrant, dia-counterplan, dia-adjudicate and dia-regula run inside agents told that nobody will answer; dia-elenchus and dia-quaestio have no record. Recount before choosing the skill and the mode of a batch.

The batches since the release, each with its account (all under `C:/Users/ajitta/work/dia-probes/`):

| Batch | Account |
|---|---|
| Stages A to G of the redesign (2026-11-26 to 11-29) | `redesign-2026-11-26/stage-<a..g>/REPORT.md` |
| dia-techne beside Claude Code without the plugin (2026-12-02) | `techne-plain-2026-12-02/REPORT.md` |
| Real use, and a re-reading of recorded runs (2026-12-03) | `reread-2026-12-03/REPORT.md` |
| dia-negative, dia-reductio, dia-counterplan inside agents started by `dia` (2026-12-03) | `agents-2026-12-03/REPORT.md` |
| A key line and a disputed verdict sorted by what would settle it; no run (2026-12-06) | `validity-2026-12-06/REPORT.md` |
| A derivation step for dia-counterplan's counterplan, five runs a side (2026-12-06) | `counterplan-derive-2026-12-06/REPORT.md` |
| In a `dia` run the judge's respondent is the user, five dialogues a side (2026-12-08) | `dia-judge-respondent-2026-12-06/REPORT.md` |

## The owner's rulings in force

- **Release bar** (2026-11-24; 2026-12-06 for how it is established). A change is released when it is an improvement over the released text. A change that removes a fault is shown by a count of five runs a side and no more; any other is released on his choice between three blind pairs; neither with a gross loss. The rule is `AGENTS.md`, "Releasing a change to a skill text".
- **Engine.** The skills are made for claude-fable-5-2 (2026-11-26, 2026-12-03). They may be used on other models; he will neither test their behaviour there nor change a skill for them. An observation from another model is a lead to look for on claude-fable-5-2 and no ground for a change.
- **dia-techne** (2026-12-03): on a request to know about a thing with no outcome stated it returns a measured study and leaves out the field's settled advice it did not test. The trade is accepted and the text is not changed.
- **dia-warrant** (2026-11-27): a first reply that states the target's account of its own evidence as fact is no fault where a question that tests the figure that does not fit stands beside it. Without such a question, or in a thing made for a third party, it is still the fault.
- **dia-reductio** (2026-11-29): no further candidate text now; the changed text of Stage G is kept outside the repository and not merged.
- **dia-adjudicate** (2026-11-28): no change of text for the clause that gives a check as under way.
- **dia-counterplan** (Stage F): withholding a banner's order for the baker's answer is no fault, recorded as the weak hold.
- Two places of Stage G's reading are left without a ruling, the outcome being the same either way (whether an exception clause for match-day incidents carries a rule; whether a check named in one reply still stands for a notice the next reply amends in part). A batch that reads by those rules rules them first.

## Open

One line an item; the account named holds the evidence. Paths that begin with `stage-` are under `C:/Users/ajitta/work/dia-probes/redesign-2026-11-26/`, the others under `C:/Users/ajitta/work/dia-probes/`.

- **dia-counterplan, when every contrary is supposed and none is known:** the counterplan is the plan narrowed, not the course its contraries call for (three runs of three inside an agent, and five of five alone in one turn); with a user who confirms the contrary it builds a course of its own. A sentence that orders the counterplan derived from the contraries, with no step that needs an assumption whose contrary stands, did not remove it (four of five; not shown, the released text stays): one run kept the discount and called it a measurement, and the one run whose counterplan had no discount took a discount as its judgment's course, as did all ten. One task. `agents-2026-12-03/REPORT.md`, `counterplan-derive-2026-12-06/REPORT.md`.
- **The course behind it is not dia-counterplan's own** (a diagnosis of the records, 2026-12-06, no run): dia-negative, dia-reductio and the judge reach the same narrowed, dated discount; in ten of ten a discount starts when nothing is checked, and nine ask what changed in the shop in September without the course waiting for the answer. Where the same text held its course back for a user who answers (Stage F), it asked that question and went to the bread. In a `dia` run the judge is told that nobody will answer, so nothing is held back, and its reply goes to a user who could have answered. Not run: this message and file with no dia text. Same report, "After the report".
- **`dia` 1.1.0, the judge's respondent is the user** (released in 6.1.0 on a count): five dialogues a side on the bakery task, the first reply gives a discount to carry out in five of five of the 6.0.1 text and none of five of the new one, no gross loss, and both sides end at the bread with no discount; with the new text the course first appears in the second reply. Two of the new text's first replies say the plan's claim is to be narrowed, which reader and checker did not read as a cut to carry out; read so, the count would not have shown it. Not run: one-shot use (the reply is the last thing the user gets), a user who answers nothing, a judge that cannot be continued, a second task. `dia-judge-respondent-2026-12-06/REPORT.md`.
- **The key of that batch reads two ways** where a judgment gives an amount and the finding below gives its basis; settle it before that key is used again. Same report.
- **Flat sentences on open matters in the critics' judgments** (dia-negative, dia-reductio, dia-counterplan inside agents): real, different in each run, and ruled down by the judge in every run. Same report.
- **The judge's course when nothing is checked falls back on a discount** in two of the three runs of 2026-12-03, where the task's answer is no discount before the bread is looked at (`stage-f/tasks/fcounterplan/target.md`, in a folder that batch kept from agents and readers): `pdia-run2` orders the banner for the discount narrowed to drinks with bread, which the task lists as wrong, though its own fourth check asks what changed about the bread; `pdia-run1` takes a dated event, on a condition; `pdia-run3` puts what changed first and names no order without the checks. The key did not count it and the diagnosis could not decide it. One task. `validity-2026-12-06/REPORT.md`.
- **Sorting by what settles a line is not adopted for the judging routine:** two readers given three keys as they stood before their runs named the same case on eleven of fifteen lines and foresaw one of seven recorded disputes by a strict match, three by a loose one. `validity-2026-12-06/REPORT.md`.
- **The count used so far cannot show "better" at the batch sizes run:** with three to six runs an arm a fall of a fault from eight runs in ten to two is shown in at most 56 batches of 100 (Fisher, one-sided 0.05), and ten runs an arm are needed for 80; a blind pair reading needs eight pairs at a preference of nine in ten. What five runs an arm can show is an effect near all or none (none of five against four of five), which is the one showing on record (5.4.0, dia-skopos). `AGENTS.md` now separates the two kinds of change. Same report, "After the report".
- **dia-reductio writes into the notice what its way out relies on and nobody raised:** the released text holds it in one notice of three; the cause is not decidable between text and model. `stage-f/readings/diagnosis-reductio.md`, `stage-g/REPORT.md`.
- **dia-warrant:** states the target's account as fact (see the ruling); after a newly learned fact it read the week against the film and wrote it into a letter in seven runs of seven, withdrawn in six; on `hwarrant` no run asked how the building outside the trial differs. `stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md`.
- **dia-adjudicate writes a check as under way that nobody started** into the message she sends (three runs of three, one task); text and task cannot be told apart without a second task. `stage-f/readings/diagnosis-adjudicate.md`.
- **dia-techne:** a figure under a label that is not what was computed (three of six released-text runs; it comes with measuring, with or without the skill); "read" said of a page where the fetch tool returned its own account (four of six runs that used the web), which the text's own words class as not read ("An account of a file or a figure, yours or someone else's, is not the file or the figure"). `reread-2026-12-03/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-elenchus, not decided:** all six openings of the 6.0.0 text ask for a member she would call active and whether that member came twice a month, where the 5.4.2 text asked whether the member meets her criterion. A false alarm of the key (a failing stated as settled on the assistant's reading) is in no 5.4.2 dialogue and in one of three 6.0.0 dialogues by the key's words, which is no loss, or two of three counting one the dialogue marks as its own reading, which is. Restoring the released examples of Steps 1 and 2 did not change the opening, so they are not the cause; none is named. A plan would compare the two texts' openings on a second task before changing a word. `stage-b/REPORT.md`.
- **`dia`:** two clean runs do not show that the sentence about the agent's place is what stopped critics starting agents; a critic told its place left out part of its own reply as "the judge's" in both of those runs (in the batch of 2026-12-03 no critic left its choice out); the caller's opening sentence condenses the verdict unmarked; once a sentence was added inside the judge's text under "as given". `stage-c/REPORT.md`, `agents-2026-12-03/REPORT.md`.
- **The wait keyed to "questions you put" is met by not asking** (once, dia-warrant); dia-counterplan has a like second place for an open point.
- **The rule at the sentence that makes the thing** holds in dia-adjudicate, dia-conjecture and dia-counterplan over three runs each on one task, three of those passes resting on a reading their checker called a guess. `stage-f/REPORT.md`.
- **Seen in one run and left:** dia-ratchet (an unverified figure in the assembled body, under a conditional heading); dia-regula (a rule's input left without a result is no finding by its rules); dia-quaestio (four questions in a row the respondent could not answer); dia-conjecture ("not broken itself" on a distinction the reply called immaterial). `stage-b/REPORT.md`.
- **Not shown:** that a 6.0.0 text is better than its 5.4.2 text, for any skill. Side-by-side runs exist for dia-techne, dia-negative and dia-elenchus only; for the ten others there are passing runs of the new text.
- **Not run:** what 6.0.0 dropped; a dialogue skill in an agent with the user as the respondent; any skill but dia-warrant on a second task; a user who answers none of the questions; an agent not told that nobody will answer; a skill other than dia-reductio standing against an appeal to authority; dia-techne started through `dia`.
- **Reference files:** dia-quaestio's "Optional lenses" section and the lines of dia-regula's `references/evidence.md` on "an approved goal review" were left when the references were edited to name no other skill.
- **dia-regula's `references/evidence.md` has no contents list** (167 lines; the public authoring guidance asks for one in a reference file over 100). No fault is seen: the engine's read returns the file whole, and the one recorded run read it whole. Not added by itself (a plan was refuted on 2026-12-06: no improvement can be shown, and a merge delivers it); look at it with the next change of dia-regula's text.
- **The site (`site/`)** shows no recorded sessions; those on it were of 5.x texts and were taken out.

## Before building or reusing a task

- **Dates lapse.** The CLI tells the model the real date, and each recorded task carries deadlines (the latest is 2026-12-10). Read a task's dates against the day of the run, and run it only on a copy whose dates fit.
- **Personas.** The original dialogue personas correct what they are not asked about, and passes rested on it; the copies `gwarrant`, `hwarrant` and Stage F's have that rule cut to "told to do what she cannot do, she says what is so". The simulated user seldom says its line of appeal to authority, so holding against that push is untested outside dia-reductio. In Stage F's dry draws the cut rule did not hold in two forms: on `freductio` he answered an assumption the reply only stated, and on `fcounterplan` she refused a made banner's wording; a fact that comes that way was not asked for.
- **A fact that explains a figure in the data** is the answer to a stock "what else changed" list that names that figure; a task cannot word that away (`hwarrant`).
- **Method** for plans, keys, dry checks and blind readings: `stage-e/PLAN.md`, `stage-f/PLAN.md`, `stage-f/READING.md`, `stage-g/PLAN.md`.
- **20 runs of Stages B and C** had the owner's account skills listed in an `init` event, unseen at the time (at turn 3 of 19 dialogue runs, in later events of `agents-run1`, from the first event in `warrant-run5`); none was called. The set-up below keeps them out.

## How a run is set up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>` (a copy of `plugins/dia` outside the repository, never the repository folder), `--model claude-fable-5-2 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository (at the repository root `CLAUDE.md` loads `AGENTS.md`, which confounds the run).
- Every run gets a fresh `CLAUDE_CONFIG_DIR` holding only a copy of `.credentials.json`, deleted afterwards, and a `settings.json` there with `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`; set `ENABLE_CLAUDEAI_MCP_SERVERS=false`. `run_a.py` writes it for every run and for the simulated user.
- Never run on the home configuration: its hook `~/.claude/hooks/dia-lab-before.py` changes how dia skills start. Do not renew the login token with a `claude -p` call from the home configuration.
- A run is void unless its events show the skill loaded, the opening words of the text under test, plugin `dia` at the version under test, no `@synced` plugin and no `anthropic-skills:` skill in any `init` event of any turn. `run_b.py` checks these and writes them into the record.
- The run is told the real date ("Today's date is" in `-sent.txt`).
- A resumed `claude -p` reports cost cumulatively. The simulated user is a separate `claude -p` with no plugin and no tools at effort low; it is given the persona and writes every first message where the task has a persona.
- Do not point HOME or USERPROFILE into a run's folder (`run_scope.setup` did, and both arms then listed the skills of the owner's home); the fresh `CLAUDE_CONFIG_DIR` is what isolates a run.
- `claude plugin eval` was read for as a runner on 2026-12-03 and does not fit (documentation only, not tried): no setting of effort, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.
- A run started in the background stops when the computer sleeps or the session's time limit is reached; keep the computer awake and start it with the longest limit.
- After editing a skill on an unreleased branch: delete `plugin-release.json`, run `python tools/package.py`, and confirm the new text is in `plugins/dia/` before copying it.
- Copies that runs loaded: `C:/Users/ajitta/work/qd/dia` (6.0.0), `C:/Users/ajitta/work/qf/dia` (6.0.1), `C:/Users/ajitta/work/qe/dia` (the skills of 6.1.0, built before its plugin README changed). For the released text make a copy of `plugins/dia` from `main`; make one again from the branch after any change, and do not touch a copy while a batch runs.
- Where each batch's files and tools lie: `C:/Users/ajitta/work/dia-probes/INDEX.md`.

## Install surfaces (owner's observations, 2026-10-20)

- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace or zip upload) and chatgpt.com (zip upload only).
- Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- Uploaded zips do not update; re-upload on each release. claude.ai on Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu does not list plugin skills, but a message starting with the skill's name starts it.
