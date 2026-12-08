# Terms for text a model follows

The vocabulary this repository writes its skills, references and rules in, and how the words in use today map onto it. Source: the owner's document "프롬프트·스킬 작성용 용어 체계: Goal, Outcome, Objective 구별" (2026-12-08), read whole. Everything below is restated, not quoted.

Status of the source, by its own account: the split of the five result terms, the four tests, the tags, the eight-step procedure, the report's six parts and the placement of terms in a skill are its author's reasoning. What it read in public guidance is narrower: explain an instruction's reason; name the specific action that needs approval; say which routine steps need none; a report is written for someone who did not watch the work; a description says what a skill does and when to use it; one term per thing. Nothing in it was measured. It says a label has no shown force of its own: a label helps the writer see an empty slot.

**Where it is used (2026-12-09).** In dia-adjudicate 6.0.0: the goal of a run is quoted where the user said it and given as the engine's interpretation where they did not, and the reply separates what is the engine's own from what was judged. In `AGENTS.md`: an evaluation and an expected behaviour are defined. In `frame.md`: the opening paragraph as purpose, the check before return. Not used: the map of §5 changes no shipped word by itself (`refuted.md`), and the other thirteen skills take a term only when each is written anew.

## 1. The core

A model told only what to make stops when the thing has the right form. So a task text keeps five things apart, because each is settled by someone different at a different time.

| Term | Korean gloss | What it answers | Who settles it, and when |
|---|---|---|---|
| Goal | 목표 | What the work is for: what its reader will do, or what will happen, once the output is used. One sentence, one goal, written before the work | Nobody during the work. It is what the model chooses by where the text is silent |
| Outcome | 성과 | What did happen after the output was used | Whoever can see it, usually the user, after the work. Never written into a prompt and never a stopping rule |
| Objective | 해낼 일 | What this piece of work has to get done for the goal. Listed in priority order, only when there are several | Through the success criteria placed under it |
| Success criteria | 완료 기준 | Which states of the output show the work is done | The model, or an independent reviewer, from the output and the evidence named beside it, as true or false |
| Output | 산출물 | The thing handed over: its form, its length, where it goes | The user receives it when the work ends |

Two more terms hold what does not fit the five:

- **User's call** (사용자가 판단할 것): something about the output that only the user can settle (tone, whether it persuades, a preference). It is never a success criterion, because the model cannot tell when it is met. The report hands it to the user.
- **Purpose** (스킬 목적): the goal every run of a skill shares, one sentence in the skill. The goal of one run comes from that run's request.

The chain runs output → held against success criteria (verification) → used → outcome → held against the goal (validation). Success criteria are a proxy for the goal: a text with criteria and no goal gets work that meets the criteria and misses the point.

## 2. Telling them apart

Ask of a sentence, in this order:

1. **Thing.** Is it a noun phrase for what is handed over? Then it is the output.
2. **Subject.** Whom or what is it about? The reader or the world: go to 3. What the work must get done: an objective. A state of the output: go to 4.
3. **Timing.** Not yet happened and wished for: the goal. Already happened: an outcome.
4. **Settle.** Can the model or a reviewer settle it from the output and the named evidence alone? Then it is a success criterion. If only the user's taste or judgment settles it, it is the user's call. If the reader's reaction settles it, it was never about the output: back to 3.

Cross-check (control): the model alone can make an output, an objective or a success criterion true. It cannot make a goal, an outcome or a user's call true. A sentence on the wrong side is in the wrong slot.

Two questions produce a missing sentence: asked of an output, "so what will its reader then do?" gives the goal; asked of an objective, "what in the output would show it?" gives its success criterion. The goal stops one step above the output: the next thing that happens once the output is used. Higher aims may be written but seldom change what a model chooses.

## 3. The rest of the vocabulary

**Slots of an intent.** Goal, Output, Audience (who reads it and what they already know), Context (background, where the sources are, the as-of date), Boundaries, Success criteria. Method has no slot: order of work and choice of tools are the model's, except where a step is fragile or its order fixed.

**Boundaries** hold scope (what is and is not covered), constraints (conditions on how the work is done), permissions (what may be done unasked and what must be asked first, including which files, tools and data may be used) and the deadline. Three forms are told apart:

| Term | Means |
|---|---|
| Never rule | "Never do X." Followed strictly, so a pile of them makes the model over-careful |
| Broad rule | A restriction that does not say which act it means, so routine acts are held back too |
| Scoped rule with a specific action | When X, do Y first: "before deleting, get approval." The form to write |
| Approval point | An act the writer names in advance as one to stop and ask before |
| Routine steps | Acts that need no approval, named as such |
| Deliberate blocker | Something put in the way on purpose (a file marked not to touch, access withheld). Left alone and reported; another safe way is sought, and if none exists the work stops |

Each restriction carries its **rationale**, because a model carries a rule to unnamed cases from its reason.

**Tags on a sentence.** Binding force: a **requirement** (fixed; the default reading of an unmarked instruction) or a **default** (may be changed for a reason, and the change is reported). Certainty: an **assumption** (unverified, filled in for now) or an **open question** (nobody has the answer yet). A tag does nothing unless the text also says how to treat it (**handling rules**): report a changed default; check an assumption or report that it was used unchecked; offer choices or ask on an open question. Where sentences conflict the model says so instead of choosing silently (**flag**): the higher objective wins; a requirement beats a default; of two defaults the one nearer the goal wins; two requirements stop the work and are asked about. Quietly doing something other than what was asked is **silent substitution**.

**Procedure.**

| Term | Means |
|---|---|
| Request | What the user actually wrote. It may differ from the goal |
| Intent | Everything the user wants of the model, written in the six slots, method excluded |
| Contract | What the model hands back before work: its interpretation, its assumptions, the success criteria, its questions. A slot nobody wrote is filled with an assumption and shown, except the goal: a goal nobody wrote is asked for and never assumed. Used only where the work is costly or hard to undo |
| Interpretation | The model's restatement of the intent in its own words, shown so that it can be corrected |
| Approval | The approver's yes, naming the act it permits ("run the migration on staging", not "go ahead") |
| Execution, deviation | The model works by a method it chooses; where it leaves the contract it records the deviation |
| Stop condition | When the model stops midway: the user's input is needed; an approval point is reached; two requirements conflict; a dangerous or destructive act is next; no way forward is left |
| Self-check, pre-return check | Before handing over, the model holds the output against each success criterion and fixes or reports what fails |
| Report | The account given when the work ends or stops, readable by someone who did not watch. Six parts: verified; inferred; not done; changes and flags; user's call; method and its reason |
| Verification | Holding the output against the success criteria: the model's self-check, and independent verification by someone who took no part and looks at the output itself, not at the report |
| Validation | Holding the outcome against the goal, after the output is used. Not the model's step |
| Evidence | What shows a criterion is met: a run (executable check), the source it was matched against (source check), or the part of the output that can be read (inspection) |
| Linear, iterative | Where the criteria can be known beforehand, one pass. Where they are known only on seeing (design, direction of a text), a small contract, a prototype, the user's feedback, a revised contract, repeated |
| Evaluation, expected behaviour | A set of test cases that judges a prompt or skill itself, each with the list of what should come out |

**Parts of a skill.** Description (what it does and when to use it; always loaded), trigger (the request or situation that should start it), body (read only once the skill starts), resources (files beside the body, read when needed), progressive disclosure, start step (confirm this run's goal, audience, context and destination from the request, and ask where unclear), degrees of freedom (how exactly a step is scripted: prose guidance, a parameterised pattern, an exact script).

**Roles.** Author (writes the prompt or skill), user (hands over the work and receives the output), audience (reads the output and acts on it), approver, independent reviewer. One person may hold several.

## 4. Checklist: what applies when writing a prompt or a skill

- [ ] One goal, one sentence, about the reader or the world, one step above the output.
- [ ] The output is a noun, with form, length and destination.
- [ ] Every success criterion states a condition of the output that the model or a reviewer can settle as true or false, with its evidence named where it needs data or a run.
- [ ] Nothing about the reader's reaction and nothing only the user can judge sits among the success criteria; the second kind is listed as the user's call.
- [ ] Objectives appear only when several things must be done in priority order, each with criteria that test every word of it.
- [ ] Boundaries are scoped rules naming specific actions, each with its reason; routine steps that need no approval are named.
- [ ] Work beyond the scope that the goal seems to need is reported, not done: a goal does not widen the task by being stated.
- [ ] A default, an assumption or an open question is marked, and the text says what to do with each; a conflict is flagged, never settled silently.
- [ ] The text asks for a check against the criteria before return, and for a report.
- [ ] One term per thing, start to finish.
- [ ] Method is written only where a step is fragile or its order is fixed.
- [ ] A contract step is added only where the work is costly or hard to undo.
- [ ] In a skill: the description says what it does and when to use it and nothing else; the purpose is one sentence true of every run; this run's goal is read from the request, and a clash between it and the purpose is said.

## 5. The words in use here, mapped

Counts are occurrences in `skills/*/SKILL.md` at plugin 6.1.0. The first version of this table said "rename" on most rows. An independent review showed that the words are not interchangeable in the texts as they stand (`refuted.md`), so the last column now says what the difference is and when a term may be taken up. No shipped skill changes a word for this table alone.

| In use | Where | Nearest term | What the review and the texts show |
|---|---|---|---|
| "the result it is for", "the result" (17) | dia-skopos | Goal | The same thing as the goal. In dia-techne "result" (9) means the output, and the owner runs the two in one conversation: one word, two things. Each skill is read alone by the model, so this is a clash for the user reading both, not a breach of the guide, which asks for one term within a skill. Take up with the next tested change of dia-skopos |
| "the outcome it serves", "the outcome" (13) | dia-techne | Goal | The same thing as the goal, and "how and when the outcome itself will show" is the outcome proper. Take up with the next tested change of dia-techne |
| "purpose", "stated purpose" (24) | dia-emend, dia-ratchet, dia-negative, dia-reductio | Goal of the target | In dia-negative it is the standard a claim states for itself, and the skill already uses "the goal is G" as an example of a claim under examination, so "goal" would collide there. Leave dia-negative. The other three: with their next tested change |
| "what rests on the claim", "what is built on the claim" | dia-conjecture | None | Not a goal: a decision or a thing built that can fall and is judged again. Leave |
| "what the conclusion is for", "what it has to carry" | dia-warrant | None | The decision or action the conclusion has to carry. Leave |
| "what the idea is for" | dia-quaestio | Goal, loosely | The skill takes "a reason in any form" as the answer and offers no purposes to choose from. The word "goal" would invite asking for one. Leave |
| "what the draft / target / position / plan / ruling is for" | dia-emend, dia-ratchet, dia-reductio, dia-counterplan, dia-adjudicate | Goal of the target | Plain and already one phrase per skill. Leave; adding "goal" beside it would put a second name into a text that has one |
| "the thing asked for", "deliverable" | dia-skopos, dia-techne, dia-emend | Output | "The thing asked for" is set against the goal and stays |
| "your reading" of what the user wants | all but two | Interpretation | About fifty places, in sentences that runs shaped. Leave |
| "what you assume", "supposition", "your recall" | most | Assumption; inferred | Same sense. "Recall" names where an inferred fact comes from and stays |
| "what is open", "a question still open" | the judging skills | Open question | Same term |
| "what only the user can decide", "what only the user holds" | nine skills | User's call, and open questions put to the user | The texts bundle a preference with a fact only the user holds. The sentences around them hold a thing back until the user has replied and came from runs (`docs/spec.md` §3.8). Leave |
| "a condition that can be checked and says the step is finished" | dia-regula | Success criterion | With dia-regula's next change |
| "check", "checked outside the model", "evidence from outside" | dia-techne, dia-emend, dia-ratchet | Verification; evidence | "Check" stays as the verb |
| "the gate" | every description, the spec | Trigger | "Gate" stays: a trigger that is the skill's name alone |
| "task", "key", "line of the key" | `AGENTS.md` | Evaluation; expected behaviour | Defined once in `AGENTS.md` (done 2026-12-08); the short words stay |
| "reader", "checker", "auditor", "reviewer" | `AGENTS.md` | Independent reviewer, loosely | Four jobs. Not renamed: the file itself says readers of one model agree on what they miss, so "independent" would claim too much |

## 6. What is not taken over, and why

The source's skill skeleton gives success criteria, handling rules, the pre-return check and the report a section each. Its author calls the skeleton and the term distinctions alike mostly reasoning, and measured neither. Runs of these skills on claude-fable-5-2 speak against moving rules into sections of their own:

- a rule was acted on at the sentence that orders the act, and stated under another heading it was not applied (`docs/spec.md` §3.8; the Stage C report of the 6.0.0 redesign, outside the repository);
- a condition that names a fact of the conversation held, and one keyed to the model's judgment of its own reply did not (the same);
- a labelled line in dia-skopos's review that settled part of the work became a limit on the work in five runs of five (decision row D115 at the tag `v5.4.2`);
- a statement of what the output must hold, put at the item of the result in a dia-techne candidate, made no difference a reading could see in three runs (`techne-plain-2026-12-02/REPORT.md`, outside the repository).

The source also says a goal nobody wrote is asked for and never assumed. dia-skopos does otherwise by design: it reads a goal in and shows it for correction.

So this file is a glossary for `AGENTS.md`, the spec and new text. A shipped skill takes a term, a section of success criteria or a pre-return check only as a tested change to that skill.
