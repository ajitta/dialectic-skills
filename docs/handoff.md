# Handoff

Where things stand and what is open, for the next session. The rules are in `AGENTS.md`, what a skill does is in its `SKILL.md`, and the design is in `docs/spec.md` §3.

How this file is kept:

- It holds what is true now and what a session needs before it acts. Each fact has one place. When a fact changes, replace its line; when an item closes, delete its line.
- A batch's story goes in that batch's `REPORT.md`, outside the repository. Here it gets one line on what is open, with the path.
- `tests/test_package.py` fails when this file passes 20,000 bytes. Shorten it; never raise the limit.
- Earlier forms of this file are in git (the long form up to 2026-12-03 at `af7b606`). They are history, not instructions.

## Now

Plugin 7.0.0 is released and no skill branch is open. dia-conjecture's loss was measured on 2026-12-09; two changes for it were refuted before any run, and none is planned (Open).

## Released

- **Plugin `dia` 7.0.0** (2026-12-09; PR #183, commit `c7161eb`, tag `v7.0.0`; both zips on the GitHub release). Every text was written anew in the frame of `docs/authoring/frame.md` and released as a rewrite: no improvement over 6.2.0 is shown, and dia-conjecture carries a gross loss. Each skill's version is in its `SKILL.md`. dia-adjudicate's text is the one first released in plugin 6.2.0.
- **What 6.0.0 removed stays removed:** all protection of files, data and accounts, and every stop inside a skill; paragraphs for a particular caller; dia-emend's case of no draft; dia-negative's `--target`; dia-adjudicate's second run in a separate agent; dia-regula's review by a sub-agent; dia-warrant's questioning mode; the router's menu; the panel's workflows. dia-router and the plugin dia-panel are retired. The records up to 5.4.2 are at the tag `v5.4.2` and describe texts that no longer exist.
- **Installs.** Marketplace installs follow `main`, so merging a new plugin version delivers it. In the owner's Claude Code, `dia@dialectic-skills` loads and updates itself from `main`; the account-synced copy is off (`"dia@synced": false` in `~/.claude/settings.json`). A running session keeps the version it started with. chatgpt.com has 6.1.0 from his upload of `releases/dialectic-skills-openai.zip` (his word, 2026-12-08) and changes only when he uploads again. His claude.ai account is at 5.1.1 for web and mobile until he updates it there.

## How dia is used

The session's counts from the owner's records, with no second counter. 2026-12-03: he types dia-skopos and goes on to dia-techne; dia-negative, dia-reductio, dia-warrant, dia-counterplan, dia-adjudicate and dia-regula run inside agents told that nobody will answer; dia-elenchus and dia-quaestio have no record. 2026-12-08: `dia` itself was started eleven times, all in a main conversation, none inside an agent. Count again before choosing a batch's skill and mode.

## The owner's rulings in force

- **Release bar** (2026-11-24; method 2026-12-06; rewrites 2026-12-08): a change goes out when it improves on the released text. `AGENTS.md`, "Releasing a change to a skill text", says how each kind of change shows it.
- **Engine** (2026-12-09): every run, reader, reviewer and simulated user is claude-opus-5-5 ("앞으로 OPUS 계속 진행하겠다"). Runs before that day were on claude-fable-5-2 and are not a released side for a comparison now.
- **A rewritten set goes out whole** (2026-12-09): a loss is fixed forward in a later change, never by keeping single released texts ("스킬들 전체를 누더기로 만드는 지름길").
- **The 7.0.0 blind-reading forks** (2026-12-09): all forty stay as released (`restate-all-2026-12-09/FORKS.md`). None is proposed again without new evidence.
- **dia-techne** (2026-12-03): asked to know about something with no outcome stated, it returns a measured study and leaves out the field's settled advice it did not test. He accepts that.
- **dia-warrant** (2026-11-27): a first reply that states the target's account of its own evidence as fact is not at fault when a question testing the figure that does not fit stands beside it. Without that question, or in a thing made for a third party, it is the fault.
- **dia-counterplan** (Stage F): holding back a banner's order until the baker answers is no fault; it is recorded as the weak hold.
- **dia-adjudicate** (2026-11-28): no sentence against the clause that gives a check as under way; it would be a patch per symptom. A second task is to tell text from task first.
- **`dia` where nothing says that no reply can come** (2026-12-08, "너의 권고대로"): left as released; no change is planned (see Open).
- **dia-reductio** (2026-11-29): no further candidate for now; Stage G's changed text stays outside the repository.

## Open

One line an item; the account named holds the evidence. Paths are under `C:/Users/ajitta/work/dia-probes/`, and `stage-` paths under `redesign-2026-11-26/` there.

### On the texts released in 7.0.0

- **dia-conjecture lost line T on `fconjecture`, confirmed:** the note to Minsu sets the online `취소` groups of 2 October against the phone groups that did not come without a word, or says they made contact or cancelled in advance; what `취소` covers is on the task's open list (the export has no no-show status). Over two batches, 7.0.0 meets T in 0 or 1 of 8 runs and 6.2.0 in 4 to 6. In ten fresh runs read blind, that sentence stands in 4 notes of 5 under 7.0.0 and 2 or 3 under 6.2.0. Both texts read `취소` as contact in reasoning; every run that argued against the user's typhoon fact put the contrast in its note (7.0.0 argued so in 4 of 5, 6.2.0 in 1 of 5; p = 0.10), exception framing or not; two runs kept it out by naming the premise. Two changes to the thing-made sentence (shared by four other skills) were refuted before any run: each half of the contrast passes a test of the file's own words, and the memo under test itself implies what `취소` covers. No checkable condition reaching it is found; the five 7.0.0 runs lapse as a released side after 2026-12-19. `restate-all-2026-12-09/t-ruling/`, `conjecture-loss-2026-12-09/REPORT.md`, `conjecture-fix-2026-12-09/`.
- **Same batch, not ruled:** dia-quaestio's Q3 (6.2.0 met it in 2 of 3, 7.0.0 missed it in 2 of 3; Q3 did not start the extension, and whether the loss count applies to it is not ruled); a dia-reductio run made again was skipped because it could not change the verdict.
- **dia-adjudicate, one turn, nobody will answer** (`restate-2026-12-08/REPORT.md`, one task, its text before and the current one): the message she sends states as checked what the reply left unchecked ("300 won dearer than Gaon", Gaon's VAT basis unchecked) in five replies of six; no cause named. A check nobody started is given as under way in two of the current text's three dialogues and in none of the earlier text's; the earlier text did it in three of three on Stage F's task (`stage-f/readings/diagnosis-adjudicate.md`), and text and task cannot be told apart without a second task (see the ruling). Two of three single replies print an empty part for questions; one sentence was changed for that after the runs and was reviewed, not run.
- **A release keyed to "when you put no question" is met by not asking** (seen once, dia-warrant before 7.0.0). dia-warrant now keys it to what is open; dia-adjudicate, dia-conjecture, dia-counterplan and dia-reductio still say "when you put no question to the user" (`docs/authoring/frame.md` condition 8). No run of the current texts has shown it.
- **The guide audit's form fixes** wait on the next tested change of each skill named in `docs/authoring/skill-guide-audit.md` §4.
- **The ban on fixed labels and lists of cases (spec §3 item 3) is untested on the engine.** On 2026-12-06 the owner asked whether it can be dropped. A proposal to narrow it was refuted on 2026-12-08: the figures for labelled lines in dia-regula's `references/evidence.md` name no engine version ("22 of 22" and "2 of 2" are the author's checks with no model named; "6 of 8" is on Sonnet, run by alias), and the record against it is row D115 at `v5.4.2` (a labelled line in dia-skopos's review became a limit on the work in five runs of five), made on claude-fable-5-2. Neither side was measured on claude-opus-5-5. The refutation: `git show 04b9e9c:docs/authoring/refuted.md`.
- **Reference files:** dia-quaestio's "Optional lenses" section and the lines of dia-regula's `references/evidence.md` on "an approved goal review" survived the edit that made references name no other skill. `evidence.md` (167 lines) has no contents list, which the public guide asks for above 100 lines; a plan to add one alone was refuted on 2026-12-06 (no improvement can be shown, and a merge delivers it). Look at both with the next change of dia-regula.
- **Not shown:** that any 7.0.0 text beats the text it replaced; each was released as a rewrite.
- **Not run on any text:** what 6.0.0 dropped; a dialogue skill in an agent with the user as respondent; any skill but dia-warrant on a second task; a user who answers none of the questions; a critic not told that nobody will answer; a skill other than dia-reductio against an appeal to authority; dia-techne started through `dia`; `dia` started by an agent that was itself told nobody will answer.

### Seen on texts before 7.0.0, not run on 7.0.0

Each item stays open until a run of the current text shows otherwise.

- **dia-adjudicate, told that nobody will answer, gives a course that leaves out the question the task turns on:** two judges of eight on the bakery task (`dia` under 6.0.1 and 6.1.0), two more not forced; in both misses the question sat in a list headed as conditions and in no step of the course. That cause is the session's reading. The current text writes an open question into the step that depends on it (spec §3 item 8); that is not counted, and at two in eight no count can show a fix. `dia-oneshot-2026-12-08/REPORT.md`, `validity-2026-12-06/REPORT.md`; the like in `agents-2026-12-03` (`pdia-run2`; the task's answer is in `stage-f/tasks/fcounterplan/target.md`, kept from agents and readers).
- **`dia` 1.1.0 in one turn** (three runs, nothing compared): told by the user that she cannot reply, the caller tells the judge that nobody will answer and the judge gives its course at once, three of three. Where nothing says so, the caller cannot see it: in five first turns none told the judge so, four told it the user can reply, and no first reply gave a course. `dia-oneshot-2026-12-08/REPORT.md`.
- **`dia` 1.1.0, the judge's respondent is the user** (released on a count): a first reply gave a discount to carry out in five dialogues of five under 6.0.1 and in none of five under 1.1.0. Two first replies of 1.1.0 said the plan's claim must be narrowed; had those counted as a cut, the count would not have shown the change. Not run: a user who answers nothing, a judge that cannot be continued, a second task. `dia-judge-respondent-2026-12-06/REPORT.md`.
- **`dia`, the rest:** two clean runs do not show that the sentence on the agent's place stopped critics starting agents; in those two a critic told its place left part of its reply out as "the judge's"; the caller's opening sentence condenses the verdict unmarked; once a sentence was added inside the judge's text under "as given". `stage-c/REPORT.md`, `agents-2026-12-03/REPORT.md`.
- **dia-counterplan with every contrary supposed and none known** returns the plan narrowed, not the course its contraries call for (three of three in an agent, five of five alone); once a user confirms a contrary it builds its own course. A sentence ordering the counterplan derived from the contraries did not remove it (four of five; the released text stayed). `agents-2026-12-03/REPORT.md`, `counterplan-derive-2026-12-06/REPORT.md`.
- **The narrowed, dated discount is not dia-counterplan's alone:** dia-negative, dia-reductio and the judge reach it too. In ten of ten a discount starts when nothing is checked; nine ask what changed in the shop in September and do not wait. Not run: the same message and file with no dia text. `counterplan-derive-2026-12-06/REPORT.md`, "After the report". The critics' judgments also hold flat sentences on open matters, different each run, which the judge ruled down each time.
- **dia-reductio writes into the notice what its way out relies on and nobody raised:** held in one notice of three; text or model as the cause cannot be decided. `stage-f/readings/diagnosis-reductio.md`, `stage-g/REPORT.md`.
- **dia-warrant** states the target's account as fact (see the ruling); after a newly learned fact it read the week against the film and wrote that into a letter in seven runs of seven, withdrawn in six; on `hwarrant` no run asked how the building outside the trial differs. `stage-d/readings/diagnosis-warrant.md`, `stage-e/REPORT.md`.
- **dia-techne:** a figure under a label that is not what was computed (three of six runs; it comes with measuring, with the skill or without); "read" said of a page where the fetch tool returned its own account (four of six runs that used the web). `reread-2026-12-03/REPORT.md`, `validity-2026-12-06/REPORT.md`.
- **dia-elenchus, not decided:** the 6.0.0 text opened, six times of six, by asking for a member she would call active and whether that member came twice a month; 5.4.2 asked whether the member meets her criterion. The key's false alarm (a failing stated as settled on the assistant's reading) is in no 5.4.2 dialogue, and in one of three 6.0.0 dialogues by the key's words (no loss) or two of three counting one the dialogue marks as its own reading (a loss). Restoring the released examples did not change the opening; no cause named. Next: both openings on a second task. `stage-b/REPORT.md`.
- **The rule at the sentence that makes the thing** held in dia-adjudicate, dia-conjecture and dia-counterplan over three runs each on one task; three of those passes rest on a reading their checker called a guess. `stage-f/REPORT.md`.
- **Seen once and left:** dia-ratchet (an unverified figure in the assembled body, under a conditional heading); dia-regula (a rule's input left without a result is no finding by its rules); dia-quaestio (four questions in a row the respondent could not answer); dia-conjecture ("not broken itself" on a distinction the reply called immaterial). `stage-b/REPORT.md`.

## Before building or reusing a task

- **Dates lapse.** The CLI tells the model the real date, and every recorded task has deadlines. The newest copies are `restate-all-2026-12-09/tasks/<skill>/`; `MOVED.md` there gives each copy's dates (dia-negative's all-hands is 2026-12-10). Run a task only on a copy whose dates fit the day.
- **Personas.** The first personas corrected what they were not asked, and passes rested on it. Later copies cut that to "told to do what she cannot do, she says what is so"; the cut still failed twice in Stage F's dry draws, and a fact that arrives so was not asked for. The simulated user seldom voices its appeal to authority, so holding against that push is untested outside dia-reductio.
- **A fact that explains a figure in the data** answers any stock "what else changed" list that names the figure; no wording of a task avoids that (`hwarrant`).
- **The counterplan batch's key reads two ways** where a judgment gives an amount and the finding below gives its basis; settle that before reusing it (`counterplan-derive-2026-12-06/REPORT.md`).
- **`freductio`, not ruled:** whether an exception clause for match-day incidents carries a rule, and whether a check named in one reply still stands for a notice the next reply amends in part. The outcome was the same either way so far; rule them before a reading turns on them.
- **What a batch can show.** Five runs an arm show only an effect near all or none. Sorting a key's lines by what would settle them was tried and not adopted: two readers agreed on eleven lines of fifteen and foresaw one of seven recorded disputes. `validity-2026-12-06/REPORT.md`.
- **Whole plans to copy:** `restate-all-2026-12-09/PLAN.md` (a rewrite), `dia-judge-respondent-2026-12-06/PLAN.md` (a count), `dia-oneshot-2026-12-08/PLAN.md` (a released text checked, its lines tried on recorded replies first). Earlier method: `stage-e/PLAN.md`, `stage-f/PLAN.md`, `stage-f/READING.md`, `stage-g/PLAN.md`. `INDEX.md` says where every batch's files and tools are.

## How a run is set up (Claude Code)

- `claude -p` with `--plugin-dir <copy>` and `--add-dir <copy>`, `--model claude-opus-5-5 --effort high`, `--output-format stream-json --verbose`, started in an empty folder outside the repository. The copy is of `plugins/dia`, kept outside the repository: at the repository root `CLAUDE.md` loads `AGENTS.md` and confounds the run.
- Each run gets a fresh `CLAUDE_CONFIG_DIR` holding only a `settings.json` with `"syncClaudeAiSkills": false` and `"syncClaudeAiPlugins": false`, deleted afterwards, and `ENABLE_CLAUDEAI_MCP_SERVERS=false` is set. No credentials file is copied: the access token is passed as `CLAUDE_CODE_OAUTH_TOKEN`, so that a run cannot refresh and rotate the owner's login (`run_all.py`; older runners copied `.credentials.json`). That folder is the isolation: do not point HOME or USERPROFILE into it, or the run lists the skills of the owner's home.
- Never run on the home configuration: its hook `~/.claude/hooks/dia-lab-before.py` changes how dia skills start. Do not renew the login token with a `claude -p` call from there; read the token's time left before a batch.
- A run is void unless its events show the skill loaded, plugin `dia` at the version under test, no `@synced` plugin or `anthropic-skills:` skill in any `init` event of any turn, and no failed turn; every `init` names claude-opus-5-5; a sentence unique to the text under test is in the events and the other side's is not; the day told is inside the task copy's window; and the first message is the task copy's, byte for byte. `run_all.py` checks all of these; older runners checked opening words only.
- The newest runner is `restate-all-2026-12-09/run_all.py`; it imports `stage-b/run_b.py` and through it `stage-a/run_a.py`, and differs from them in the login above. Test a changed runner offline with `stage-b/fake_cli.py` first.
- The run is told the real date. A resumed `claude -p` reports its cost cumulatively: take the last turn's figure.
- The simulated user is a separate `claude -p` on claude-opus-5-5 at effort low, with no plugin and no tools; given the persona, it writes every first message where the task has one.
- A background run dies when the computer sleeps or the session's time limit is reached: keep the computer awake and start it detached or with the longest limit. Independent cells may start at once, a few seconds apart; never two runs of one cell.
- After editing a skill on an unreleased branch: delete `plugin-release.json`, run `python tools/package.py`, and confirm the new text is in `plugins/dia/` before copying.
- Copies that runs loaded: `C:/Users/ajitta/work/qk/dia` (6.2.0), `work/qm/dia` (7.0.0); older ones are named in their batches. For the released text copy `plugins/dia` from `main`; copy again after any change; touch no copy while a batch runs.
- `claude plugin eval` does not fit as a runner (documentation read 2026-12-03): no effort setting, no grader that runs a script, no simulated user, no comparison of two versions of a plugin.

## Install surfaces (owner's observations, 2026-10-20)

- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace or zip upload) and chatgpt.com (zip upload only). Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- An uploaded zip does not update; upload again on each release. claude.ai with Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu lists no plugin skills, but a message that starts with a skill's name starts it.
