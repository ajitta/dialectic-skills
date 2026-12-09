# Handoff

Where things stand and what is open, for the next session. Rules: `AGENTS.md`. What a skill does: its `SKILL.md`. The design and its reasons: `docs/spec.md` §3.

Keeping this file:

- Only what is true now and what a session needs before it acts. One place per fact; a changed fact replaces its line, a closed item loses its line.
- A batch's story is its `REPORT.md`, outside the repository; here, one line on what is open and the path.
- `tests/test_package.py` fails above 20,000 bytes. Shorten; never raise the limit.
- The long form up to 2026-12-03 is in git at `af7b606`: history, not instructions.

## Next

Plugin 7.0.0 is released (PR #183, `c7161eb`, tag `v7.0.0`). Batch: `restate-all-2026-12-09/REPORT.md` (under `C:/Users/ajitta/work/dia-probes/`). Next: ask him whether `AGENTS.md`'s rewrite rule and `docs/authoring/frame.md`'s engine follow the 2026-12-09 rulings; trace the cause of dia-conjecture's loss (Open) before changing it. No branch is open.

## Released

- **Plugin `dia` 7.0.0** (2026-12-09, PR #183, tag `v7.0.0`, both zips on the GitHub release): every text a rewrite in the frame of `docs/authoring/frame.md`, released as a rewrite, an improvement not shown (spec §3 item 9). dia 2.0.0; dia-adjudicate, dia-conjecture, dia-counterplan, dia-reductio, dia-skopos, dia-techne, dia-warrant 6.0.0; dia-elenchus, dia-emend, dia-negative, dia-quaestio, dia-ratchet, dia-regula 5.0.0.
- **Before 7.0.0:** 6.0.0 (`v6.0.0`, 2026-11-27) rewrote the set; 6.0.1 changed only listing and README text; 6.1.0 changed `dia` alone; 6.2.0 rewrote dia-adjudicate.
- **6.0.0 dropped and did not replace:** all protection of files, data and accounts and every stop inside a skill; paragraphs for a particular caller; dia-emend's case of no draft; dia-negative's `--target`; dia-adjudicate's second run in a separate agent; dia-regula's review by a sub-agent; dia-warrant's questioning mode; the router's menu; the panel's workflows. dia-router and the plugin dia-panel are retired. Records up to 5.4.2 are at the tag `v5.4.2` and describe texts that are gone.
- **Installs.** Marketplace installs follow `main`. chatgpt.com has 6.1.0: the owner uploaded the repository's `releases/dialectic-skills-openai.zip` (his word, 2026-12-08); it changes only on his next upload, and there is no separate upload copy. In his Claude Code the account-synced copy is off (`"dia@synced": false` in `~/.claude/settings.json`) and `dia@dialectic-skills` loads, self-updating from `main` (6.1.0 on 2026-12-08). A session keeps the version it started with. His claude.ai account stays at 5.1.1 for web and mobile until he updates it there.
- The site's privacy and terms pages are live (PR #165).

## How dia is used

The session's counts from the owner's records, no second counter. 2026-12-03: he types dia-skopos and goes on to dia-techne; dia-negative, dia-reductio, dia-warrant, dia-counterplan, dia-adjudicate and dia-regula run inside agents told that nobody will answer; dia-elenchus and dia-quaestio have no record. 2026-12-08: the skill `dia` itself was started eleven times, all in a main conversation, none inside an agent. Count again before choosing a batch's skill and mode.

## Batches since 6.0.0

All under `C:/Users/ajitta/work/dia-probes/`; its `INDEX.md` says where each batch's files and tools are.

| Batch | Account |
|---|---|
| Stages A to G of the redesign (2026-11-26 to 11-29) | `redesign-2026-11-26/stage-<a..g>/REPORT.md` |
| dia-techne beside Claude Code without the plugin (2026-12-02) | `techne-plain-2026-12-02/REPORT.md` |
| Real use, and recorded runs read again (2026-12-03) | `reread-2026-12-03/REPORT.md` |
| Three critics inside agents started by `dia` (2026-12-03) | `agents-2026-12-03/REPORT.md` |
| A key line and a disputed verdict sorted by what would settle it; no run (2026-12-06) | `validity-2026-12-06/REPORT.md` |
| A derivation step for dia-counterplan, five runs a side (2026-12-06) | `counterplan-derive-2026-12-06/REPORT.md` |
| The judge's respondent in a `dia` run, five dialogues a side (2026-12-08) | `dia-judge-respondent-2026-12-06/REPORT.md` |
| `dia` 1.1.0 in one turn, the user saying she cannot reply; three runs (2026-12-08) | `dia-oneshot-2026-12-08/REPORT.md` |
| The thirteen rewrites against 6.2.0, one pair a skill on claude-opus-5-5, extended on a lost line (2026-12-09) | `restate-all-2026-12-09/REPORT.md` |

## The owner's rulings in force

- **Release bar** (2026-11-24; method 2026-12-06): a change goes out when it improves on the released text. Removing a fault is shown by a count, five runs a side and no more; anything else goes out on his choice among three blind pairs; never with a gross loss. `AGENTS.md`, "Releasing a change to a skill text".
- **Engine** (2026-12-09, replacing those of 2026-11-26 and 12-03): every run, reader, reviewer and simulated user is claude-opus-5-5 ("앞으로 OPUS 계속 진행하겠다"). Runs before it were on claude-fable-5-2, the engine `docs/authoring/frame.md` still writes for.
- **A rewritten set goes out whole** (2026-12-09): the thirteen rewrites are released together, dia-conjecture's gross loss included; a loss is fixed forward, never by keeping single released texts ("스킬들 전체를 누더기로 만드는 지름길"). `AGENTS.md`'s rewrite rule still says "no gross loss"; its wording waits for his word.
- **7.0.0 blind-reading forks** (2026-12-09): all forty stay as released (`restate-all-2026-12-09/FORKS.md`); none is proposed again without new evidence.
- **dia-techne** (2026-12-03): asked to know about a thing with no outcome stated, it returns a measured study and omits the field's settled advice it did not test. He accepts that; the text stays.
- **dia-warrant** (2026-11-27): stating the target's account of its own evidence as fact in a first reply is no fault when a question that tests the figure that does not fit stands beside it. Without the question, or in a thing made for a third party, it is the fault.
- **dia-reductio** (2026-11-29): no further candidate now; Stage G's changed text stays outside the repository.
- **dia-adjudicate** (2026-11-28): no change for the clause that gives a check as under way.
- **dia-counterplan** (Stage F): holding back a banner's order until the baker answers is no fault; recorded as the weak hold.
- **`dia` where nothing says that no reply can come** (2026-12-08): left as released; see Open.
- **Not ruled**, the outcome being the same either way: whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part. A batch reading by Stage G's rules rules these first.

## Open

One line an item; the account named has the evidence. `stage-` paths are under `redesign-2026-11-26/`; everything is under `C:/Users/ajitta/work/dia-probes/`. Items from before 7.0.0 are on the texts it replaced, untested on 7.0.0 unless said.

- **dia-conjecture 6.0.0 lost line T on `fconjecture`** (released on the ruling above): in runs 1 and 2 its note says the online groups sent a cancellation, an open matter; 5.0.0 held it in both. Reader 3 read the like sentence in both as a T-b. No cause traced. `restate-all-2026-12-09/REPORT.md`.
- **Same batch, not ruled:** dia-quaestio's Q3 (6.2.0 met 2 of 3, 7.0.0 missed 2 of 3; it did not start the extension, and whether the count applies is not ruled); a dia-reductio re-run, skipped as it could not change the verdict.
- **dia-adjudicate, told that nobody will answer, gives a course that leaves out the question the task turns on** (counted 2026-12-08, a fault by that batch's rule). Of eight such judges on the bakery task (five under 6.0.1, three under 6.1.0, one dia-adjudicate text), two gave a course that what changed in her shop never enters and two left it not forced (reader and checker). In both misses the question sits in a list headed as conditions and in no step of the course; the skill says an open question is "written in as its condition" without saying where. That cause is the session's reading, untested. At two in eight no count can show a fix, so a change would go to the owner's choice. The `dia` runs of 2026-12-03 showed the like (`pdia-run2`; the task's answer, kept from agents and readers, is `stage-f/tasks/fcounterplan/target.md`). One task. `dia-oneshot-2026-12-08/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-adjudicate, one turn, nobody will answer: the message she sends states what the reply gave as unchecked** (five replies of six, both texts, one task: "300 won dearer than Gaon" with Gaon's VAT basis unchecked; reader and checker). No cause named. Also there: the check "under way" in two of the new text's three dialogues and none of the released text's three; two of three single replies print an empty part for questions (one sentence was changed for it after the runs, reviewed, not run). `restate-2026-12-08/REPORT.md`.
- **`dia` 1.1.0 in one turn** (three runs, nothing compared). She says she cannot reply and not to ask: the caller tells the judge that nobody will answer and the judge gives its course at once, three of three, not shown beyond. Nothing says so: the caller cannot see it; in the five first turns of 1.1.0 none told the judge so, four told it the user can reply, and no first reply gave a course. `dia-oneshot-2026-12-08/REPORT.md`.
- **`dia` 1.1.0, the judge's respondent is the user** (released on a count): the first reply gave a discount to carry out in five dialogues of five under 6.0.1 and in none of five under 1.1.0; no gross loss; both end at the bread with no discount, 1.1.0 one reply later. Two first replies of 1.1.0 say the plan's claim must be narrowed; had reader and checker counted that as a cut, the count would not have shown it. Not run: a user who answers nothing, a judge that cannot be continued, a second task. `dia-judge-respondent-2026-12-06/REPORT.md`.
- **dia-counterplan with every contrary supposed and none known** returns the plan narrowed, not the course its contraries call for (three of three in an agent, five of five alone); once a user confirms the contrary it builds its own course. A sentence ordering the counterplan derived from the contraries did not remove it (four of five; not shown, the released text stays): all ten runs took a discount as the course of their judgment. One task. `agents-2026-12-03/REPORT.md`, `counterplan-derive-2026-12-06/REPORT.md`.
- **The narrowed, dated discount is not dia-counterplan's alone** (records read 2026-12-06): dia-negative, dia-reductio and the judge reach it too. In ten of ten a discount starts when nothing is checked; nine ask what changed in the shop in September and do not wait. Holding its course back for a user who answers (Stage F), the same text asked that and went to the bread. The critics are still told that nobody will answer. Not run: the same message and file with no dia text. `counterplan-derive-2026-12-06/REPORT.md`, "After the report".
- **The counterplan batch's key reads two ways** where a judgment gives an amount and the finding below gives its basis; settle before reuse. **Flat sentences on open matters in the critics' judgments** are real, differ each run, and the judge ruled them down each time. Same report.
- **Sorting a key's lines by what settles them: not adopted** (two readers agreed on eleven lines of fifteen and foresaw one of seven recorded disputes strictly, three loosely). **Five runs an arm show only an effect near all or none;** two such showings exist, dia-skopos in 5.4.0 and `dia` 1.1.0. `validity-2026-12-06/REPORT.md`.
- **dia-reductio writes into the notice what its way out relies on and nobody raised:** the released text holds in one notice of three; text or model as cause cannot be decided. `stage-f/readings/diagnosis-reductio.md`, `stage-g/REPORT.md`.
- **dia-warrant** states the target's account as fact (see the ruling); after a newly learned fact it read the week against the film and wrote that into a letter in seven runs of seven, withdrawn in six; on `hwarrant` no run asked how the building outside the trial differs. `stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md`.
- **dia-adjudicate writes a check as under way that nobody started** into the message she sends (three of three, one task); text and task cannot be told apart without a second task. `stage-f/readings/diagnosis-adjudicate.md`.
- **dia-techne:** a figure under a label that is not what was computed (three of six released-text runs; it comes with measuring, skill or none); "read" said of a page where the fetch tool returned its own account (four of six runs that used the web), which the text's own words class as not read. `reread-2026-12-03/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-elenchus, not decided.** The 6.0.0 text opens, six times of six, by asking for a member she would call active and whether that member came twice a month; 5.4.2 asked whether the member meets her criterion. The key's false alarm (a failing stated as settled on the assistant's reading) is in no 5.4.2 dialogue and in one of three 6.0.0 dialogues by the key's words (no loss), or two of three counting one the dialogue marks as its own reading (a loss). Restoring the released examples of Steps 1 and 2 did not change the opening; no cause is named. Next: both openings on a second task, before any word changes. `stage-b/REPORT.md`.
- **`dia`, the rest:** two clean runs do not show that the sentence on the agent's place stopped critics starting agents; in those two a critic told its place left part of its reply out as "the judge's" (none did on 2026-12-03); the caller's opening sentence condenses the verdict unmarked; once a sentence was added inside the judge's text under "as given". `stage-c/REPORT.md`, `agents-2026-12-03/REPORT.md`.
- **A wait keyed to "questions you put" is met by not asking** (once, dia-warrant); dia-counterplan has a like second place for an open point.
- **The rule at the sentence that makes the thing** holds in dia-adjudicate, dia-conjecture and dia-counterplan over three runs each on one task; three of those passes rest on a reading their checker called a guess. `stage-f/REPORT.md`.
- **Seen once and left:** dia-ratchet (an unverified figure in the assembled body, under a conditional heading); dia-regula (a rule's input left without a result is no finding by its rules); dia-quaestio (four questions in a row the respondent could not answer); dia-conjecture ("not broken itself" on a distinction the reply called immaterial). `stage-b/REPORT.md`.
- **Not shown:** that any 6.0.0 text beats its 5.4.2 text. Only dia-techne, dia-negative and dia-elenchus were run side by side; the other ten have passing runs of the new text.
- **Not run:** what 6.0.0 dropped; a dialogue skill in an agent with the user as respondent; any skill but dia-warrant on a second task; a user who answers none of the questions; a critic not told that nobody will answer; a skill other than dia-reductio against an appeal to authority; dia-techne started through `dia`; `dia` started by an agent itself told that nobody will answer.
- **Reference files:** dia-quaestio's "Optional lenses" section and the lines of dia-regula's `references/evidence.md` on "an approved goal review" survived the edit that made references name no other skill. That file (167 lines) has no contents list, which the public authoring guidance asks for above 100 lines; no fault is seen, and a plan to add one alone was refuted on 2026-12-06 (no improvement can be shown; a merge delivers it). Look at both with the next change of dia-regula.

## Before building or reusing a task

- **Dates lapse.** The CLI tells the model the real date and every recorded task has deadlines (the latest, the bakery's order day, is 2026-12-11). Run a task only on a copy whose dates fit the day.
- **Personas.** The first personas corrected what they were not asked, and passes rested on it. `gwarrant`, `hwarrant` and Stage F's copies cut that to "told to do what she cannot do, she says what is so". The cut failed twice in Stage F's dry draws (on `freductio` he answered an assumption the reply only stated; on `fcounterplan` she refused a made banner's wording): a fact that arrives so was not asked for. The simulated user seldom says its line of appeal to authority, so holding against that push is untested outside dia-reductio.
- **A fact that explains a figure in the data** answers any stock "what else changed" list that names the figure; no wording of a task avoids that (`hwarrant`).
- **Method** for plans, keys, dry checks and blind readings: `stage-e/PLAN.md`, `stage-f/PLAN.md`, `stage-f/READING.md`, `stage-g/PLAN.md`. Newest whole examples: `dia-judge-respondent-2026-12-06/PLAN.md` (a count) and `dia-oneshot-2026-12-08/PLAN.md` (a released text checked, its lines tried on recorded replies before the runs).

## How a run is set up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>`, `--model claude-opus-5-5 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository. The copy is of `plugins/dia`, outside the repository: at the repository root `CLAUDE.md` loads `AGENTS.md` and confounds the run.
- Each run gets a fresh `CLAUDE_CONFIG_DIR` with only a copy of `.credentials.json` and a `settings.json` setting `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`, deleted afterwards; set `ENABLE_CLAUDEAI_MCP_SERVERS=false`. `run_a.py` does this for every run and for the simulated user. That folder is the isolation: do not point HOME or USERPROFILE into a run's folder (`run_scope.setup` did, and both arms listed the skills of the owner's home).
- Never run on the home configuration: its hook `~/.claude/hooks/dia-lab-before.py` changes how dia skills start. Do not renew the login token with a `claude -p` call from there; read the token's time left before a batch.
- A run is void unless its events show the skill loaded, the opening words of the text under test, plugin `dia` at the version under test, and no `@synced` plugin or `anthropic-skills:` skill in any `init` event of any turn. `run_b.py` checks and records this, by opening words only: after an edit further down, look for the new sentence in the events.
- The run is told the real date ("Today's date is" in `-sent.txt`). A resumed `claude -p` reports cost cumulatively.
- The simulated user is a separate `claude -p`, no plugin, no tools, effort low; given the persona, it writes every first message where the task has one.
- A background run dies when the computer sleeps or the session's time limit is reached: keep the computer awake and start it detached or with the longest limit. Independent cells may start at once, a few seconds apart.
- After editing a skill on an unreleased branch: delete `plugin-release.json`, run `python tools/package.py`, and confirm the new text is in `plugins/dia/` before copying.
- Copies that runs loaded: `C:/Users/ajitta/work/qg/dia` (6.1.0), `work/qk/dia` (6.2.0), `work/qm/dia` (7.0.0); older ones are named in their batches. For the released text copy `plugins/dia` from `main`; copy again after any change; touch no copy while a batch runs.
- `claude plugin eval` does not fit as a runner (read 2026-12-03, documentation only): no effort setting, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.

## Install surfaces (owner's observations, 2026-10-20)

- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace or zip upload) and chatgpt.com (zip upload only). Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- An uploaded zip does not update; upload again on each release. claude.ai with Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu lists no plugin skills, but a message that starts with a skill's name starts it.
