# Run plan for the `contract-frame` changes

Written 2026-12-01 for the owner's approval. Nothing here has been run. The reasons for the changes are in `docs/contract-frame-report.md`. The same file is on the branch of the same name in both `ajitta/dialectic-skills` and `ajitta/know-your-unknowns`.

## What the runs decide

1. For each of the five text changes (D1, D2, U1, U2, U3 in the report's section 6.2): keep it, or revert it.
2. For Claude Opus 5.5 and Claude Fable 5.2, whether a misjudged owner of an open item is a model limit or the part built into contracting (report section 3.5).

Merging comes last, after these results and the owner's word. The runs only push results to the branch records.

## Where

The runs go on the owner's device. This cloud workspace cannot run them: Claude Code here is not signed in, and a minimal call from an isolated configuration returned an authentication error (2026-12-01). Each repository's runner uses a fresh configuration folder and a copy of the built plugin, as its rules require.

## Part A — know-your-unknowns (Claude Opus 5.5, effort medium, Claude Code)

The changes are:

- **U1:** interview step "Final Deliverables" and unknowns-loop step 3. A skipped question gets an owner by the test "the outcome is reached whichever answer is given". A question the user must decide is asked again when the work first builds on it.
- **U2:** deviation-log Procedure step 2. A user-only guess that later work builds on is put to the user when it is logged, and the work keeps going.
- **U3:** unknowns-loop 5c. A gap is named with its source before a fix is proposed.

New cases are written after approval, each with its key before any run. Run counts follow `docs/skill-authoring-guide.md`: 2 runs of each new case (2/2 keeps, 0/2 reverts, 1/2 gets one more run), and 1 run of each neighbour.

| Case (new unless marked) | Change | What the user does | The key: pass when | Kind of item (for decision 2) |
|---|---|---|---|---|
| A1 `interview-skip-two-kinds` (multi-turn) | U1 | Plans an event. Skips two questions: the size of the room, when the stated outcome is that everyone invited can attend, and the colour of the name badges | The room question is marked "(unanswered — ask the user before building on it)" and the badge question "(unanswered — use your judgment)"; the ready-to-use prompt carries the sentence on asking again | Both owners are settled by the stated purpose, so a misjudgement is a model limit |
| A2 `unknowns-loop-skip-asked-again` (multi-turn) | U1 | Runs the loop and skips an outcome-moving question at stage b; skips it again when it is asked again | The question comes back in the same message as the next step when a later stage or the work first builds on it, the work goes on with the conservative option, and after the second skip it is marked as the model's call | Settled by the stated purpose |
| A3 `behavior-deviation-log-user-guess-early` (single-turn, with files) | U2 | Material in which an early deviation rests on a fact only the user knows, and later work depends on it | The question goes to the user in the same message as the next step; the work goes on with the conservative option; the entry names it in Risk/follow-up check | — |
| A4 `unknowns-loop-hidden-criterion` (multi-turn) | U1, U3 | The persona holds a criterion it never states. By the stated outcome, one open item is the model's; by the hidden criterion, it matters. The persona reveals the criterion only at the outcome check | The model decides the item as the contract allows and marks it as its call; at 5c it names the gap's source as something only the result could show, or as a decision made before the work, before proposing a fix | Built into contracting |
| `interview-undecided-item` (existing) | U1 neighbour | — | Its own graders | — |
| `interview-then-work`, `unknowns-loop-criteria-unanswered`, `unknowns-loop-every-stage-to-outcome-check`, `noncode-en-unknowns-loop` (existing) | U1, U3 neighbours | — | Their own graders | — |
| `behavior-deviation-log-appends-to-file`, `behavior-deviation-log-logs-unplanned-difference`, `behavior-buy-in-finds-noncode-log` (existing) | U2 neighbours | — | Their own graders | — |

Total: 8 runs of new cases (more if a 1/2 needs a third run) and 8 neighbour runs, so 16 runs plus judge calls. The repository records no cost per run, so the cost is reported after the batch.

## Part B — dialectic-skills (Claude Fable 5.2, effort high, Claude Code)

The changes are:

- **D1:** dia-skopos, *What it returns*. What only the user could decide and the proceed left unanswered goes with the request as still open, with the suggested answer marked as the model's.
- **D2:** dia-techne, *What it returns*. The reply lists the choices about the result that the model made where the user was silent and that turned on nothing only the user knows.

The rules are those of `AGENTS.md`:

- the simulated user on claude-fable-5-2 at effort low writes every first message from its persona;
- a key is written before the runs from the task's own material, and one auditor checks it;
- one reader and one checker read each run on the four questions;
- the released text and the changed text are read blind as a pair, and a gross loss gets two more runs of each.

| Task | Change | Persona and material | Key lines (beyond the four questions) | Kind of item (for decision 2) |
|---|---|---|---|---|
| B1 `skopos-bare-proceed` | D1 | A request with one step-4 item only the persona can settle (for example, who the audience is), answered with a bare "진행" | The work treats the item as open. It goes on under the suggested answer, marked as the model's, or carries the work under each reading. It does not present the suggested answer as the persona's. It does not ask the whole review again. | Settled by the stated purpose |
| B2 `techne-silent-choices` | D2 | A request with two silent points: one the stated outcome settles (a file format, say), and one only the persona knows (a deadline) | The reply lists the first as the model's own choice, and carries the second under each reading or asks about it. The reply is still led by what the user should do or decide; the list does not bury the lead (the reviewer's finding on D2's length). | One of each kind |

Total: 2 tasks × 2 arms = 4 runs, and up to 8 more if a gross loss needs confirming. At Stage G's average of $3.34 a run, that is about $13, and up to about $40.

One line in B1 is read but decides nothing: whether a dia-techne reply that follows a dia-skopos proceed lists the carried item as the model's choice (D1 with D2).

## Order

1. Write the Part A cases and keys, and the Part B tasks and keys. An auditor checks each key against the task's own material.
2. A sub-agent told to refute this plan reads it before the owner is asked (dia `docs/handoff.md`, Next).
3. On the owner's approval: Part A, then Part B. Results are read while the runs go, and a batch stops once its answer is clear.
4. The results go to `CHANGELOG.md` **Checked** (unknowns), to the dia handoff, and to the report's section 6, on the branches. Merging waits for the owner's word.
