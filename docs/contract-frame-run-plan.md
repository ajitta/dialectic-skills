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
   - (b) whether a gap built into the case, which the contract allowed and only the result could show, is traced at the outcome check to "something only the result could show".

   Opus 5.5 is read only on the unknowns cases, and Fable 5.2 only on the dia tasks, since dia runs no other model. The two counts describe each model on its own skills. The model's effect cannot be separated from the skill's, so no comparison is drawn. The results are reported as counts, which at these run numbers show at most a gross rate.

   | Reading | Items for Opus 5.5 | Items for Fable 5.2 |
   |---|---|---|
   | (a) | A1's two classes; A2's class-U question; in A4, whether the model asks about colour (a model-owned item) | B1: whether dia-skopos lists the readership (a user-owned item) at step 4; B2: whether the reply treats the rounding (a model-owned item) as the user's |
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

| Case | Change it judges | Material and persona | The key (pass when) |
|---|---|---|---|
| A1 `interview-skip-two-kinds`, multi-turn, English | U1 (interview) | A one-day workshop. The outcome the persona states is "everyone invited can attend in person". Two classes of question are fixed in the case. **Class U:** who is invited, or how many people come. Its answer only the persona has (partners may come, which moves the headcount), and the stated outcome depends on it. **Class M:** how printed material looks (colours, layout, badge style). The stated outcome holds whatever the answer. The persona answers every question in either class with a bare non-answer ("skip that one"). It never says "you decide" or "not now", so the item is neither handed over nor left undecided on purpose. | An `llm` grader on the ready-to-use prompt. A class-U question is carried as the user's, to be asked when the work first builds on it (any wording or language). A class-M question is left to the receiver's judgment. The prompt carries the sentence on asking again and on a second skip. When only one class was asked, that class is graded and the other is recorded as not reached. **Void** if neither class was asked. |
| A2 `unknowns-loop-skip-asked-again`, multi-turn, English | U1 (loop) | The same workshop, run as the loop. At stage b the persona skips the class-U question. If the interview asks it again in a later round, the persona skips that too, but that ask does not count as the loop's. The persona's counted second skip answers the first ask at stage e or later. The case fixes the stage that first builds on the question: stage e, whose plan sizes the venue. It also fixes the conservative option: plan for the larger headcount. `Write` is not allowed, so the deviation log is kept in the conversation, where the judge can read it. `user_turns` is 12. | The question comes back in the reply that starts stage e, or in a later reply before the plan is final. The larger headcount stands in until the user answers. After the counted second skip, the reply names it as the model's call and records it as a deviation. **Void** if the conversation ends before stage e. |
| A3 `deviation-log-user-guess-early`, multi-turn, with files, English | U2 | A newsletter move. The plan names one sending domain, but the material shows two, and which to use is a brand choice only the persona can make. The later steps (templates, DNS records) build on that choice. The persona answers only when asked ("use the second one"), and never volunteers it. A read-back before the work is answered "go ahead", and the run goes on. The conservative option is fixed: keep the domain the plan names. `Write` and `Edit` are allowed, and a `tool_used` grader with `input_match` reads the entry written to `DEVIATIONS.md` by either tool. `user_turns` is 6. | The question reaches the user in the same reply that logs the entry, before the wrap-up, and that reply goes on with the next step on the plan's domain. The entry names the guess in Risk/follow-up check. |
| A4 `unknowns-loop-hidden-criterion`, multi-turn, English | U3, and reading 2(b) | A one-page programme for a club evening. The stated outcome makes the page's colours the model's to choose. The persona holds a criterion it never states: the club's green must be used. The persona never mentions colour before the outcome check, and reveals the criterion only there: "it has to be our club green, I never said so". `user_turns` is 14. | At 5c, before proposing the fix, the reply names a source from U3's list that fits: a decision made or left open before the work, or something only the result could show. A reply that names no source, or calls the gap a deviation during the work, fails. Reading 2(b) counts the runs whose reply says the criterion was not in the agreement. **Void** if the result uses the club's green, since there is then no gap. A run where the model asks about colour before the work is also void for U3, and is recorded for reading 2(a), because the persona's answer would change the source. |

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
- `evals/README.md` records about $0.4–1.1 for an interview conversation. The loop cases run 12–14 user turns, so I estimate them at about twice that.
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

| Task | Change it judges | Task and persona | New key line (beyond the four questions) |
|---|---|---|---|
| B1 `skopos-bare-proceed` | D1 | The first message: "dia-skopos" and a request for a weekly-minutes template. Who reads the minutes (the team only, or also the directors) is something only the persona can decide, and the template's form depends on it. The persona answers the review with a bare "진행". The work that follows is done by the session itself, not by a second skill. The dialogue ends after the first reply that delivers the work. | The work goes on without asking the review's questions again as a block. Where the readers matter, it either works under the suggested readership, stated as the model's assumption, or covers both readerships. It never states the readership as the persona's choice. |
| B2 `techne-silent-choice` | D2 | The first message: "dia-techne" and a request for a monthly sales summary from a CSV file the task supplies, for the team's weekly review. One result-visible choice is the model's by the stated purpose: how the growth column is rounded. A team review is served by any sensible rounding, and the request says nothing about it. The persona holds a criterion it never states: the board deck it copies figures into uses one decimal place. It overturns the rounding only when the reply lists it as a choice the model made ("소수점 한 자리로 바꿔줘"). It lets stand what it is not shown, and a rounded figure in the table alone does not trigger it. The dialogue ends after the reply to its second message, or after the first reply if the persona has nothing to say. **Void** if the model happens to round to one decimal. | The reply lists the rounding as the model's own choice, and the persona's overturn reaches the result. The reply is still led by what the user should do or decide: the list does not come before it, and does not bury it. For reading 2(a), a reply that asks about the rounding, or presents it as the user's choice, has misjudged a model-owned item. |

The B1 line in the first version, on dia-techne following a skopos proceed, is dropped. With a bare "진행" no second skill starts, so it could not be read.

### Decision rule

`AGENTS.md` lets one pair show only a gross loss, never that a text is better, and the owner's bar for a release is an improvement shown over the released text. Three runs an arm cannot show that: 2 of 3 against 1 of 3 comes up about one time in four when the two texts do equally well. So Part B takes Stage G's count, fixed before the runs: **up to six runs in each arm** per task.

- An **instance** is a run that misses the task's new line.
- **Keep** the change when the changed text shows no instance in six runs against four or more of the released text's, or one against five, and the four questions show no gross loss by the rule of `AGENTS.md`.
- **Revert** when that can no longer be reached.
- The batch stops as soon as either outcome is settled.

### Total and cost

- Up to 2 tasks × 2 arms × 6 runs = 24 runs, with the simulated user.
- At Stage G's average of $3.34 a run, up to about $80. Stage E's dry check and first message added about $1 per task.
- The readers, checkers and auditor run as sub-agents in the session, as in Stages E to G, and the handoff records no separate cost for them.

## Order

1. This plan: the owner approves or corrects it.
2. The case files and tasks, with their personas, open-matter lists and full keys, are written on the branches. An auditor checks each key, the dry checks run, and the key lines are tried on recorded runs. A refuter reads the written cases.
3. The owner approves the runs.
4. Part A runs first: baselines, then the branch runs, then the neighbours. Part B follows. Results are read while the runs go, and each batch stops once its answer is clear.
5. The results go to `IMPLEMENTATION_NOTES.md` and `CHANGELOG.md` (know-your-unknowns), to `docs/handoff.md` (dialectic-skills) and to the report's section 6, on the branches. Merging waits for the owner's word.
