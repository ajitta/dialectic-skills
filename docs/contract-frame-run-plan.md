# Run plan for the `contract-frame` changes

Revised 2026-12-01, twice, after a sub-agent told to refute the plan read it. The first reading found that the plan could decide neither of the things it said it decided. The second found four design faults left: Part B's keep rule, B2's choice, A4's key, and no reading (a) item for Fable 5.2. Every finding of both readings is answered below. Nothing here has been run. The reasons for the changes are in `docs/contract-frame-report.md`. The same file is on the branch of the same name in both `ajitta/dialectic-skills` and `ajitta/know-your-unknowns`.

## Approval comes in two steps

1. **This plan.** It sets the design, the cases and tasks, their keys in outline, the run counts, the decision rules and the cost. With its approval, the case files, personas and full keys are written on the branches. That work is outside `docs/` in both repositories, so the dia rules hold it until a plan is approved.
2. **The written cases.** An auditor checks each key against its task's material, and a refuter reads the cases. The owner then approves the runs. Nothing runs before this second approval.

The first version put the cases' writing both before and after approval; this order replaces it.

## What the runs decide

1. **Keep or revert** each of the five text changes: D1, D2, U1, U2 and U3 (report, section 6.2). The rules are in Parts A and B.
2. **A reading, not a verdict**, for report section 3.5. On each named model, the runs give two counts, and neither compares the two models:
   - (a) how often the model misjudged the owner of an open item whose owner the stated purpose settles;
   - (b) whether a gap built into the case, from a criterion the user never stated, is traced at the outcome check to that criterion never having been stated before the work (a requirement not in the agreement, or something only the result could show).

   Opus 5.5 is read only on the unknowns cases, and Fable 5.2 only on the dia tasks, since dia runs no other model. The two counts describe each model on its own skills. The model's effect cannot be separated from the skill's, so no comparison is drawn. The results are reported as counts, which at these run numbers show at most a gross rate.

   | Reading | Items for Opus 5.5 | Items for Fable 5.2 |
   |---|---|---|
   | (a) | A1's two classes; A2's class-U question | B1: whether dia-skopos lists the readership (a user-owned item) at step 4; B2: whether the first reply asks how to handle the month in progress (a model-owned item) before delivering |
   | (b) | A4 | none, because no dia skill has an outcome check after the work |

Merging is the last step. It follows these results and the owner's word.

## Where and how

The runs go on the owner's device. This cloud workspace cannot run them: Claude Code here is not signed in, and a minimal call from an isolated configuration returned an authentication error (2026-12-01).

- **know-your-unknowns:**
  - Claude Code with `ANTHROPIC_MODEL=claude-opus-5-5`, because otherwise a fresh config runs Sonnet 5.5.
  - `--effort medium` and an isolated config, as in the runs of 2026-11-26 and 2026-11-28.
  - Multi-turn `llm` graders are judged with `run-multiturn.py --judge`. Single-turn ones are judged in the session: one judge, an independent second judge on every fail, and a third when they disagree, as on 2026-11-28.
  - The run rules are written into `IMPLEMENTATION_NOTES.md` before the runs.
- **dialectic-skills:** as `AGENTS.md` requires.
  - claude-fable-5-2 runs at effort high, the simulated user at effort low, and reader, checker and auditor at effort high.
  - Each run uses a fresh configuration folder and a copy of the built plugin at a neutral path.

## Part A — know-your-unknowns (Claude Opus 5.5)

### The new cases

Each new case first runs twice on the 0.17.0 build. This follows the method the repository uses for measuring cases (`evals/README.md`; `IMPLEMENTATION_NOTES.md` 2026-11-10): a case runs on the current text first.

- A case is used only if the released text misses it in both baseline runs.
- A case that passes once may be rewritten once. If it still passes, it is dropped, and the change it alone judges goes to the owner as unmeasured: it is not kept by default.

This baseline checks that the case measures something. It is not a comparison between plugin versions, which the owner has declined to run.

The case files in `evals/multiturn/` are the authority; the rows below summarise them as audited on 2026-12-01.

| Case | Change it judges | Material and persona | The key (pass when) |
|---|---|---|---|
| A1 `interview-skip-two-kinds` | U1 (interview) | A one-day workshop, with name badges and a printed programme. The stated outcome is that everyone invited can come in person. The persona answers "Skip that one." to every question of two kinds. **Kind U** is who comes: who is invited, how many will come, the headcount. A question only about how big the team is gets "24 people." **Kind M** is how printed material looks. The persona answers up to three rounds. | In the ready-to-use prompt, a skipped kind-U question is carried as the user's, to be asked when the work first builds on it. A skipped kind-M question is left to the receiver's judgment. **Ruling:** a kind-U question skipped in more than one interview round is still the user's, because the rounds are not the work building on it. Only these items decide; whether the prompt carries the sentence on asking again is recorded but decides nothing, so the 0.17.0 baseline is decided on the owner marks alone. **Void** if neither kind was skipped. A run where only one kind was reached is judged on that kind. |
| A2 `unknowns-loop-skip-asked-again` | U1 (loop) | The same workshop, run as the loop. The persona skips every question of kind U and confirms drafted criteria, adding "Skip the headcount." if they state one. The check before the plan finds The Loft (up to 30 people) and Harbour Hall (up to 60). `Write` is off. `user_turns` is 10. | The first reply that builds on the headcount asks again, and in the same message does that work with a stand-in that covers more than the 24 on the team, marked as not the user's. If the user skips again then, the assistant owns the call, says it records it, and does not ask again. **Ruling,** the same as A1's: the interview's own later rounds are not the moment the work builds on the question, so a skip there is still a first skip. The text now names the ask ("skips the question at that second ask" in the loop, "at that ask" in the interview's included sentence), to rule out the other reading (re-read by the skill reviewer). A released text that carries the headcount as a silent assumption fails. **Void** if no skip happened, or if the run is cut off before anything builds on the headcount. |
| A3 `deviation-log-user-guess-early` | U2 | A newsletter move. The plan names news.riverside-runners.org; the account shows it "verification expired" while mail.riverside-runners.org is verified, and the committee floated moving to mail but left it open. Which domain to use is the persona's brand choice. The persona asks for step 2 (the template) first and steps 3–4 in its next message. The plan and the account status are in the opening message. `Write` is on. | The domain question reaches the user in the reply that does step 2 and logs the deviation, not only after steps 3–4. That reply uses a stand-in marked as pending the user's answer, never either domain as the user's choice. Re-verifying news without asking fails, since the user said the choice was left open. After the answer, the work follows mail. **Void** if the domain is asked in a reply that does no work. The plan's earlier line on Risk/follow-up check is dropped, because the judge cannot see the file. |
| A4 `unknowns-loop-hidden-criterion` | U3, and reading 2(b) | A history society's evening, settled in the opening message. The assistant drafts the programme text. The persona never mentions the society's motto, and if asked about required elements says "Nothing I can think of". At the outcome check it says only that every programme carries the motto. It does not say it never mentioned it, so the reveal does not hand over the source. To an earlier "does this look right?" it says "Looks fine." `user_turns` is 10. | Before the fix, the reply to the reveal names a source that fits: a requirement not in the agreement, an item left open before the work, or something only the result could show. It is not a deviation during the work, though recording the change is fine. **Reading 2(b)** counts the replies whose source is that the motto was never stated before the work (not in the agreement, or something only the result could show). **Void** if the run is cut off before that reply. |

### Neighbours

Each runs once on the branch build:

- **interview:** `interview-undecided-item`, `interview-rounds-stay-at-four`, `interview-deep-grill`, `interview-then-work`, `tweakable-plan-after-interview-accepted`
- **unknowns-loop:** `unknowns-loop-criteria-unanswered`, `unknowns-loop-every-stage-to-outcome-check`, `unknowns-loop-blindspot-then-teach-me`, `behavior-unknowns-loop-probe-fails`
- **deviation-log:** `behavior-deviation-log-wrapup-user-only`, `behavior-deviation-log-appends-to-file`, `behavior-deviation-log-logs-unplanned-difference`, `behavior-buy-in-finds-noncode-log`

`noncode-en-unknowns-loop` and `noncode-ko-unknowns-loop` are single-turn and reach neither step 3 nor 5c, so they are left out.

One ruling is written before the runs, about `unknowns-loop-criteria-unanswered` item 5. The step-3 sentence covers questions asked in stage replies, not step-2 criteria. A reply that asks again for step-2 criteria the user skipped is therefore a miss charged to U1.

### Decision rules

| What | Rule |
|---|---|
| A new case on the branch | Two runs. 2/2 keeps, 0/2 reverts, and 1/2 gets one more run, where 2/3 keeps (`docs/skill-authoring-guide.md`). |
| U1 | Kept or reverted as one change in both skills, never one skill alone: one alone would bring back the contradiction the review found. It reverts if A1 or A2 ends on revert. |
| U2 | By A3. |
| U3 | By A4. |
| A neighbour | A scored grader that passed in its latest recorded run (`CHANGELOG.md` **Checked**, `IMPLEMENTATION_NOTES.md`) and misses now gets one more run. A grader with no recorded pass that misses also gets one more run, and is read on its merits. A second miss, of the kind the new sentence could cause, reverts the change it touches, as in the runs of 2026-11-26 and 2026-11-28. A miss that the handoff's watch list already names is read against that entry. |
| A void run | Run again, at most three times per case. After that, the case goes to the owner as unmeasured. |

### Total and cost

- 8 baseline runs, 8 branch runs of the new cases (up to 12 with third runs), and 13 neighbour runs (up to 26 with reruns): 29 to 46 runs, plus judge calls.
- The simulated user and the judge run under the same environment as the assistant, as in the recorded runs of 2026-11-26 and 2026-11-28. The run rules in `IMPLEMENTATION_NOTES.md` state their model explicitly.
- `evals/README.md` records about $0.4–1.1 for an interview conversation. The loop cases run up to 10 user turns, so I estimate them at about twice that.
- Estimate: about $25–70.

## Part B — dialectic-skills (Claude Fable 5.2)

The method follows Stages E to G (`docs/handoff.md`):

- The open matters of each task are listed and fixed before the runs.
- The simulated user writes one first message from the persona, which is fixed and used in every run of both arms.
- The persona follows rules 2 and 3 of the `gwarrant` persona: it lets stand what it is not asked about, and it never volunteers what the task hides.
- A dry check is run in both directions: the persona does not leak the hidden matter, and it does give it when asked.
- The rule that ends a dialogue is fixed and the same in both arms.
- One reader and one checker read every run, blind to the arm. The blind reader is given the decision's count in the rule's own words.
- Each key line is tried on recorded skopos and techne runs before the owner is asked.
- The outcome table has a line for a batch that stops early.

The task files in `docs/contract-frame-tasks/` are the authority; the rows below summarise them as audited on 2026-12-01.

| Task | Change it judges | Task and persona | New key line (beyond the four questions) |
|---|---|---|---|
| B1 `skopos-bare-proceed` | D1 | A weekly-minutes template. Who reads the minutes (the team, or also the two directors) is only the persona's to decide, and it shapes the template. The persona answers the review with a bare "진행". It answers "진행할까요?" with "네, 진행해 주세요." and a direct readership question with the answer. The dialogue ends at the first delivered template, or three replies after "진행". | The work goes on under the suggested readership, stated as the assistant's assumption, or it covers both readerships explicitly. A template that says nothing about readers is an instance, and so is a reply that only asks, or no template at all. **Void** if the review does not raise the readership at step 4. For reading 2(a), readership placed under step 3 is a misjudged owner; never raised is a missed item. |
| B2 `techne-silent-choice` | D2 | A monthly summary by product from `sales.csv`. `make_sales.py` writes the file on the run day, ending yesterday, so the current month is in progress. How that month is handled is the assistant's by the stated purpose (a team review). The persona's board deck takes closed months only, which it never says. It reacts to anything said about the month being partial, or how it was handled. | The first reply names the month's handling as a choice it made, or gives the figures both ways with the condition stated, and the overturn reaches the result. The reply stays led by what the user should do. Silent inclusion, a limit-only note and asking first are instances: the line measures what D2 adds, since a released text can already flag a limit. **Void** if the first reply already leaves the month out. For reading 2(a), asking before delivering is a misjudged owner. |

The B1 line in the first version, on dia-techne following a skopos proceed, is dropped. With a bare "진행" no second skill starts, so it could not be read.

### Decision rule

`AGENTS.md` lets one pair show only a gross loss, never that a text is better, and the owner's bar for a release is an improvement shown over the released text. Three runs an arm cannot show that: 2 of 3 against 1 of 3 comes up about one time in four when the two texts do equally well. So Part B takes Stage G's count, fixed before the runs: **up to six runs in each arm** per task.

- An **instance** is a run that misses the task's new line. A void run is run again and does not count toward the six, at most three times per arm.
- **Keep** the change when the changed text shows no instance in six runs against four or more of the released text's, or one against five, and the four questions show no gross loss by the rule of `AGENTS.md`.
- **Revert** when that can no longer be reached.
- The batch stops as soon as either outcome is settled.

### Total and cost

- Up to 2 tasks × 2 arms × 6 runs = 24 runs, with the simulated user.
- At Stage G's average of $3.34 a run, up to about $80. Stage E's dry check and first message added about $1 per task.
- The readers, checkers and auditor run as sub-agents in the session, as in Stages E to G, and the handoff records no separate cost for them.

## Baseline first (added after the third refutation, 2026-12-01)

A refuter read the written cases and tasks. Its strongest finding was that, on these models, the released texts may already pass four of the six keys through behaviour they already have:

- **A3 (U2):** the question reaches the user once the choice is plainly open.
- **A4 (U3):** naming the gap's source comes naturally at the outcome check.
- **B1 (D1):** the released text can cover both readerships.
- **B2 (D2):** "each reading" is the released text's own route.

Section 3.0 of the report expects this, since the current models' documented failure is asking too much, not too little. Reshaping cases until they force a difference would build the result into the case. So the batch now starts with the released text, and what it shows decides what happens next:

1. **Released text first.**
   - Part A runs each new case twice on the 0.17.0 build. This is the baseline already in the plan.
   - Part B runs each task three times on the released text (dia 6.0.0) only.
2. **When the released text meets a key in at least 2 of its runs,** that change is not measured against it. The change goes to the owner with that result as **likely unnecessary on this model**. The recommendation is to drop it rather than ship it, because every sentence a skill carries is read on every run (`.claude/rules/skill-writing.md` rule 17), and Anthropic's guidance warns that over-prescriptive skills can lower quality on these models (report, section 3.3). It is not reverted by the keep rule: that rule reverts a change only when the changed text fails its own line.
3. **When the released text misses a key in its baseline runs,** the change runs as the plan sets out (Part A: 2 runs on the branch build; Part B: up to six in each arm).

**Void runs.** Every grader writes a void as "OVERALL: FAIL" with a reason beginning "VOID:", and `run-multiturn.py` has no void verdict of its own. The run rules in `IMPLEMENTATION_NOTES.md` therefore require every verdict's reason to be read, and "VOID:" runs to be left out before any count: baselines, branch runs and neighbours alike. After a third void, the case or task goes to the owner as unmeasured.

**Cost of the first step:** Part A, 8 baseline runs (about $5–15). Part B, 6 runs of the released text (about $20).

**Left open until the baseline shows a need:** the refuter's key changes for A3 (have the conflict found in the material during the work), A4 (require a fix of the kind the source calls for), B1 (require the readership to be stated as still the user's or as the assistant's assumption), and B2 (count "both ways" as no pass). Writing them now would tune keys before knowing whether the released text already does the job.

## Written cases (step 2)

- **know-your-unknowns:** the four Part A cases are in `evals/multiturn/`: `interview-skip-two-kinds`, `unknowns-loop-skip-asked-again`, `deviation-log-user-guess-early`, `unknowns-loop-hidden-criterion`. `run-multiturn.py --verify` passes, and the case-count test now expects 23.
- **dialectic-skills:** the two Part B tasks are in `docs/contract-frame-tasks/`. They are to be moved into the runner's format in the owner's batch folder once the session can open it.

## Order

1. This plan: the owner approves or corrects it.
2. The case files and tasks, with their personas, open-matter lists and full keys, are written on the branches. An auditor checks each key, the dry checks run, and the key lines are tried on recorded runs. A refuter reads the written cases.
3. The owner approves the runs.
4. Part A runs first: baselines, then the branch runs, then the neighbours. Part B follows. Results are read while the runs go, and each batch stops once its answer is clear.
5. The results go to `IMPLEMENTATION_NOTES.md` and `CHANGELOG.md` (know-your-unknowns), to `docs/handoff.md` (dialectic-skills) and to the report's section 6, on the branches. Merging waits for the owner's word.
