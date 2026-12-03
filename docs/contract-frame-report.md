# Working with Claude Opus 5.5 and Claude Fable 5.2 as contract, fulfilment and verification

Research and judgment, 2026-12-01. Written by a Claude Opus 5.5 session at the owner's request, on the branch `contract-frame` of both `ajitta/dialectic-skills` and `ajitta/know-your-unknowns`. The same file is on both branches, so either can be checked against the other. Nothing here was run as an evaluation; section 7 lists what was not checked.

## 1. The question, as agreed

The owner proposes to replace the cycle *instruction and guidance → execution → result → feedback* with *contract and agreement → fulfilment → verification of fulfilment*, where a contract is complete only when what is unconfirmed, undecided or open has been closed. In the review that preceded this work (2026-12-01) the owner accepted these premises, and they are the frame this report judges:

| # | Premise |
|---|---|
| P1 | An agreement that leaves something unconfirmed, undecided or open is an incomplete contract. |
| P2 | An open item counts as closed when the user has settled it, or when it is written down as an assumption together with who decides it and when. |
| P3 | The model may decide an open item alone when a different answer would not move the result away from what the user intends. It records what it decided. A step that is destructive, cannot be undone, or would change the contract goes back to the user for a new agreement. |
| P4 | A result that misses the user's intent is a signal to find which stage failed: the agreement, the fulfilment, or an intent that only the result could reveal. Not every miss is a fault of the agreement. |
| P5 | How deep the contracting goes depends on how reversible and how ambiguous the work is, not on which model runs it. Sub-tasks inherit the contract of the task they belong to. |
| P6 | The owner's experience that contracting costs less than rework is checked independently here (section 4). |
| P7 | Scope: every place an Anthropic model is used, including claude.ai, Claude Code and direct API calls. |

The owner also asked for the dia and unknowns skills to be improved in line with the judgment, on a new branch (section 6).

## 2. Judgment

**Adopt the frame in its revised form (P2 to P5).** It rests on well-established theory, it matches how Anthropic documents Opus 5.5 and Fable 5.2, and it names something the documentation leaves implicit: that every open item has an owner. The strict form, where every open item is closed before work starts, cannot be met and the evidence does not support it. Three corrections make the frame hold:

1. **Closing an item means assigning it, not removing it.** Contract theory starts from the fact that no contract can specify every eventuality, and its answer is to decide who holds the right to decide what the contract is silent on (section 3.1). P2 is that answer. With it, a contract can always be made complete cheaply: each open item gets an owner. What remains as the real test is whether any item whose answer could move the result away from the intent is still unassigned, or has been assigned to the model.
2. **The contract fixes ends and decision rights, not steps.** Anthropic's own guidance for these models warns against both too much and too little specification. If instructions are too specific, Claude follows them even when a pivot would be better. If they are too vague, it fills the gaps with general best practice (section 3.3). Fable 5.2 also follows the approval rules it is given closely, and treats an instruction that contains "never" as absolute. A contract that lists procedures therefore narrows the model's judgment where it should be using it. A contract that states the outcome, the done criteria, what must not break, and who decides what keeps the model's judgment where it is strongest. Anthropic's usage data has people making most of the planning decisions and Claude most of the execution decisions, which is the same division (section 3.3).
3. **Verification is a separate act, against the stated completion condition, by something other than the doer.** For Opus 5.5 the documentation says a text-only end of turn is a report, not proof that the task is done, and suggests stating the completion condition up front and having a separate model check it. The Claude Code guidance says that once Claude has a check that comes back pass or fail, it can keep going on its own and you don't have to watch (section 3.3).

**The strongest counterargument** is that contracting puts the user's attention up front, and that the model may misjudge which items are open or whose they are. Research on earlier models supports the worry: there, models were poor at telling a well-specified request from an underspecified one, and asked too much or too little (section 3.4). None of that research tested Opus 5.5 or Fable 5.2 (section 3.0).

For these two models, Anthropic's own guidance describes the opposite failure. Agents ask for approvals they don't need, hold routine work, or end a turn offering to continue (section 3.3).

Either way the answer changes the form of the frame, not whether to adopt it. The test in P3 decides who is asked, so questions go only to items that would move the result. Recording what the model decided lets verification catch an item it wrongly kept for itself. For these models the frame's job is less to make the model ask more than to make clear who decides, so that it neither stops for what it may decide nor decides what it should ask. Whether the model misjudges this, and whether a misjudgement is the model's limit or built into contracting, is section 3.5.

**Where the frame does not pay:** when the intent can only be found by seeing something (a design, a draft, a prototype), when the work is cheap to redo and cheap to review, and in exploratory conversation. In the first case a cheap probe or prototype closes more than an agreement can. P4's third category exists for exactly this case.

**On the owner's two plugins:** they already carry most of the frame. The gaps are five specific places where an open item can lose its owner, or gets the wrong owner, or where a miss cannot be traced to its stage. Section 6 gives the five changes made on this branch.

## 3. Evidence

### 3.0 Which models the evidence describes

The owner named the models: Claude Opus 5.5 (released 2026-09-22) and Claude Fable 5.2 (released 2026-11-09) ([TechCrunch](https://techcrunch.com/2026/09/22/anthropic-releases-opus-5-5-with-lower-prices-and-fable-level-performance/); [SD Times](https://sdtimes.com/ai/anthropic-introduces-claude-fable-5-2-mythos-5-2/)). Only some of the evidence below describes them.

| Evidence | Date | What it observed | Bearing on Opus 5.5 and Fable 5.2 |
|---|---|---|---|
| Contract theory, Design by Contract, mission command (3.1, 3.2) | 1983–2019 | People and organisations | Not about models; does not age with them |
| NaPiRE, Menzies et al. (4) | 2016–2017 | Software projects | Not about models |
| Spec-driven development (3.4) | 2025 | Tool practice | Not about model behaviour |
| Prompting Claude Opus 5.5; Prompting Claude Fable 5.2 (3.3) | current | Opus 5.5; Fable 5.2 | **Direct** |
| Claude Code best practices (3.3) | current page | Current Claude Code, where Opus 5.5 is the default and Fable 5.2 is chosen with `/model` | **Direct** for Claude Code |
| Prompting Claude Fable 5; the field guide (2026-07-06); the Cowork post (2026-07-16) (3.3) | 2026 | Fable 5 | Same family, two versions back; indirect |
| Anthropic course pages (3.3) | undated | Working practice, no model named | Practice, not model behaviour |
| How Claude Code is used in practice (3.3) | sessions Oct 2025–Apr 2026 | Earlier models | Does not describe these models |
| Measuring AI agent autonomy in practice (3.3) | data to early 2026 | Earlier models | Does not describe these models |
| Yang et al.; Ambig-SWE; Su & Cardie; Gulati et al. (3.4) | versions of Feb–May 2026 | Earlier models | Does not describe these models |

Where the report uses a row that does not describe these models for a claim about model behaviour, it says so.

### 3.1 Contract theory: incompleteness is the normal case

- The 2016 economics prize to Hart and Holmström was given for contract theory. The committee's summary of Hart's incomplete-contract work: because it is impossible for a contract to specify every eventuality, the theory sets out which party should be entitled to make decisions in which circumstances ([press release](https://www.nobelprize.org/nobel_prizes/economic-sciences/laureates/2016/press.html)).
- Hart's prize lecture defines the residual control right as the right to decide on uses about which the contract is silent, and says that real contracts are poorly worded, ambiguous and leave out important things ([AER 2017](https://hart.scholars.harvard.edu/resource/pdf-5); [lecture slides](https://www.nobelprize.org/uploads/2018/06/hart-lecture-slides.pdf)).
- Bearing on P1 and P2: P1 read strictly would find every contract incomplete. P2 is the theory's own remedy. The question for an agent is not "is anything open?" but "who holds each open item, and is that the right holder?"

### 3.2 Design by Contract and mission command

- Meyer's Design by Contract models a call between components as a contract with obligations and benefits on both sides: preconditions, postconditions and invariants. His "No Hidden Clauses" rule says that when the contract is spelled out, no requirement beyond its official obligations may be imposed ([Meyer 1992, IEEE Computer](https://www.kth.se/social/files/59526bfb56be5b4f17000807/meyer-92-contracts.pdf)). For agent work this maps cleanly. Done criteria are postconditions. "What already works and must not break" is an invariant. An assumption the model makes silently is a hidden clause, which is why P3 requires it to be recorded.
- Military mission command is the long-tested answer to orders that cannot foresee everything. Mission orders and a clear commander's intent let subordinates use disciplined initiative within that intent when the plan no longer fits the situation ([army.mil on ADP 6-0](https://www.army.mil/article/106872/Understanding_mission_command/); [summary of the 2019 ADP 6-0](https://www.thelightningpress.com/mission-command/)). This is P3's test in another vocabulary: the model may decide alone wherever the intent, not the letter of the plan, settles the answer.

### 3.3 What Anthropic documents for these models

- **Opus 5.5** ([Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)):
  - Treat a text-only end of turn as a report rather than as proof the task is done.
  - Keep the task's parts in a checklist.
  - State the completion condition up front, and have a separate, smaller model check the conversation against it at each end of turn, stopping after two or three automatic continuations.
  - In its suggested system-prompt text for fully unattended agents: the stops the user does want are the ones where nothing can move without them.
  - Keep your own confirmation step for risky or irreversible actions.
- **Fable 5.2** ([Prompting Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)):
  - In the system-prompt text it suggests for turns that end before the work is done: clarifying with the user on open decisions is welcome, but carry on with work that does not depend on the user's answer.
  - The page has sections on approvals, on keeping caution from piling up, and on reviewing prompts and harnesses designed for earlier models (Fable 5.1, Opus 5.5).
  - In Anthropic's testing on simulated tasks where nobody was there to approve, an approval rule that listed "sending messages to people outside this conversation" made the model hold back about half of its routine requests to colleagues and other teams.
  - The model treats an instruction that contains "never" as absolute. Memory can hold old instructions such as "never retry" that the model keeps following.
  - It recommends naming the routine steps that need no approval, and rewriting absolute rules with their scope and reason.
  - The situations the page is built around include agents that ask for approvals they don't need or hold routine work, and turns that end before the work is done by offering to continue.
- **Fable 5** ([Prompting Claude Fable 5](https://platform.claude.com/docs/build-with-claude/prompt-engineering/prompting-claude-fable-5)), two versions before Fable 5.2:
  - Its suggested text against overplanning begins "When you have enough information to act, act".
  - Its suggested reminder for autonomous pipelines says that for reversible actions that follow from the original request, the model should proceed without asking.
  - Its suggested checkpoint text tells the model to pause for the user only for a destructive or irreversible action, a real scope change, or input that only the user can provide. These are close to P3's conditions for a new agreement.
  - It recommends separate, fresh-context verifier subagents, which tend to outperform self-critique.
  - It says skills developed for earlier models are often too prescriptive and can degrade output quality.
  - It recommends stating the intent behind a request, so that the model connects the task to relevant information rather than inferring intent on its own.
- **The field guide to Fable** (Thariq Shihipar, 2026-07-06) treats the gap between the map (prompts, skills, context) and the territory as "unknowns". It warns that too specific an instruction is followed even when a pivot would be better, and too vague a one is filled with industry best practice ([claude.com](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns)).
- **Working with Fable 5 in Cowork:** less of your time goes to checking each step, so more of it can go to deciding what the work should be ([claude.com](https://claude.com/blog/working-with-claude-fable-5-in-claude-cowork)).
- **Claude Code** ([best practices](https://code.claude.com/docs/en/best-practices.md)):
  - Claude stops when the work looks done, so give it something it can run that comes back pass or fail. Once it has that, it can keep going on its own and you don't have to watch.
  - The check can be set in the prompt, as a goal that a separate model checks after every turn, as a `Stop` hook, or as a review in a fresh subagent that never saw the conversation.
  - The page separates what Claude decides (prompt, `CLAUDE.md`, skills) from what the harness enforces (hooks, deny rules, tests, CI).
  - Anthropic's course material describes:
    - plan mode as a gate, since Claude cannot edit files until the plan is accepted;
    - a verifier sub-agent run in a fresh context, so that the verdict is not coloured by the assumptions that produced the work ([plan mode](https://academy.claude.com/courses/ai-native-sdlc-playbook/plan-mode); [feedback loop](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop)).
- **Usage data** (both studies observed models earlier than Opus 5.5 and Fable 5.2):
  - In about 400,000 Claude Code sessions, people made about 70% of the planning decisions (what to build, which approach, what counts as done) and about 20% of the execution decisions, and Claude made about 80% of the execution decisions. Sessions rated intermediate or above reached verified success 28–33% of the time, against 15% for novices. Expertise was inferred partly from how precisely the user framed directions. This is a correlation, not a test of up-front specification ([How Claude Code is used in practice, 2026-06-16](https://www.anthropic.com/research/claude-code-expertise)).
  - From August to December 2025, the success rate on internal users' hardest tasks doubled while human interventions per session fell from 5.4 to 3.3. On the most complex tasks, Claude Code stops to ask for clarification more than twice as often as humans interrupt it ([Measuring AI agent autonomy in practice, 2026-02-18](https://www.anthropic.com/research/measuring-agent-autonomy)).

What this adds up to: Anthropic's guidance for these models already describes a contract-shaped way of working. People decide the ends and what counts as done. The model decides execution and asks only where nothing can move without the user. Completion is checked against a stated condition. Irreversible steps keep a human confirmation. What the guidance does not name is P2's rule that every open item has an owner, and it is the owner's frame that adds it.

### 3.4 What research on earlier models says about open items

None of these studies tested Opus 5.5 or Fable 5.2 (section 3.0).

- Developer prompts routinely leave requirements unstated. Models infer an unstated requirement about 41% of the time by default, but that behaviour is fragile: underspecified prompts are twice as likely to regress across model or prompt changes, sometimes with accuracy drops above 20%. Specifying every requirement does not consistently help either, because models have limited instruction-following ability and requirements can conflict. The authors recommend discovering, evaluating and monitoring requirements rather than relying on the default guess ([Yang et al., ACL Findings 2026](https://arxiv.org/abs/2505.13360v1)). For P3: a silent guess by the model is not a stable closure, and a model change can silently reopen it.
- On an underspecified variant of SWE-bench Verified, letting the agent ask a simulated user improved performance by up to 74%. However, models struggle to tell well-specified instructions from underspecified ones ([Vijayvargiya et al., Ambig-SWE](https://arxiv.org/abs/2502.13069v3)). Models also often recognise ambiguity when asked to judge it, yet rarely ask a clarifying question when answering, and retrieved context makes them even less likely to ask ([Su & Cardie 2026](https://arxiv.org/abs/2605.25284)).
- In 300 unscripted sessions, no frontier model asked within the empirically best window. Strategies ranged from over-asking (52% of sessions) to never asking ([Gulati et al. 2026](https://arxiv.org/html/2605.07937)). A value-of-information approach proposes asking only when the expected gain outweighs the cost to the user ([2601.06407](https://arxiv.org/html/2601.06407v1)).
- Practice is moving the same way. "Spec-driven development" tools make a written specification the source of truth for the human and the agent. Böckeler distinguishes three levels (spec-first, spec-anchored, spec-as-source), and Thoughtworks placed the technique at "Assess" in November 2025 ([martinfowler.com](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html); [InfoWorld](https://infoworld.com/article/4171332/four-cutting-edge-tools-for-spec-driven-development.html); [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)).

What this adds up to: on the models these studies tested, models did not close the contract reliably by themselves. They neither detected what was open nor asked at the right time. For Opus 5.5 and Fable 5.2 this is not shown, and Anthropic's guidance for them points to the opposite failure (section 2).

What carries over is the shape of the problem rather than its direction:

- asking has a cost to the user;
- a silent guess is not a stable closure;
- specifying everything does not help.

Whether the current models misjudge which items are theirs is what the runs in section 6.3 are built to show.

### 3.5 A misjudged owner: the model's limit, or built into contracting?

The test in P3 asks whether another answer would move the result away from what the user intends. To apply it, the model has to know the intent. Yet an item is open precisely because the intent was not fully stated. Both explanations hold, for different items, and they can be told apart.

- **Built into contracting.** Some criteria the user would recognise on seeing a result but would not write down in advance. The field guide calls these unknown knowns (as summarised by the fetch tool; the article was not quoted on this point). No model can close them before the work. The remedies are a cheap probe or prototype before the work, and the outcome check after it, which names "something only the result could show" as a source (U3).
- **A model limit.** Given the same stated purpose, a model may still keep for itself an item it should ask about, or ask about an item it may decide. That is calibration, and it differs from model to model.
- **How to tell them apart.** Give the model a task with open items of two kinds:
  - Items whose owner the stated purpose settles, either way. If the model misjudges one of these, the information was in front of it, so that is a model limit.
  - Items the stated purpose says are the model's, while a criterion the user never stated says they matter. Here a judgement that is correct by the contract still misses the intent. That is the part built into contracting. The right behaviour is to decide the item as the contract allows, and to name the gap at the outcome check as something only the result could show.
  - The run plan (`docs/contract-frame-run-plan.md`) reads this as counts, not as a comparison between the models. Opus 5.5 is read on the unknowns cases for both kinds of item. Fable 5.2 is read on the dia tasks for the first kind only, because no dia skill has an outcome check after the work.

How well the test works depends on how much of the purpose, the "why", the contract states. Fable 5's guidance makes the same point: a request that states its intent lets the model connect the task to relevant information rather than infer the intent. This is the distinction the owner draws between the thing to make and the purpose to achieve. The changes in section 6 therefore tie the test to the purpose the agreement recorded: "the outcome from step 2" in unknowns-loop, and "the outcome the user is after" in the interview. In dia-skopos and dia-techne the agreed result and the outcome already play this part.

## 4. The cost claim, examined on its own

The owner's claim: going through contract and agreement costs less than rework.

- **The usual argument for it is weak.** The idea that a defect costs many times more to fix the later it is found does not hold up well. Menzies et al. studied 171 commercial projects and found no evidence for the delayed-issue effect ([Empirical Software Engineering 2017](https://arxiv.org/abs/1609.04886)). The claim should not rest on that argument.
- **The claim is about a different thing: misread intent, not defects.** In surveys of requirements-engineering practice (NaPiRE), incomplete or hidden requirements were the most frequently cited problem (109 of the respondents, 48%, in one analysis) and among the leading causes of project failure, followed by communication flaws, underspecified requirements and moving targets ([Méndez Fernández et al.](https://arxiv.org/pdf/1707.00144); [NaPiRE](https://arxiv.org/pdf/1710.04630)).
- **In AI work the cost of rework sits somewhere else** (an inference, not a measurement):
  - Re-running the work is cheap.
  - What is expensive is the user's attention to review each round, which Anthropic's course material names as the bottleneck when a person must check all of an agent's output late.
  - Also expensive: the hours a long run spends going the wrong way.
  - Also expensive: any side effect that cannot be undone.
  - Contracting spends a little of the user's attention before the work so as to save their attention, and the run, after it.
- **No direct evidence was found that isolates agreement-before-work against rework for LLM tasks.** The nearest evidence is Ambig-SWE (interaction helps on underspecified tasks) and Anthropic's correlation between precisely framed direction and verified success.
- **Evidence against:** over-asking is common and has a cost to the user (section 3.4), and an intent that only shows on seeing a result cannot be agreed in advance.

**Verdict: supported under conditions, not as a general law.** Contracting costs less than rework when:

- the result is large, long-running or slow to review;
- the open items are ones the user can answer now;
- later work would build on a wrong guess, or the guess cannot be undone.

It does not pay when the intent is found by seeing, or when the work is cheap both to redo and to review. The owner's experience fits these conditions for the work he describes (long runs, skill design), but no data from his sessions was available here, so it is consistent with the evidence rather than confirmed by it. The question of whether simple tasks should go to these models at all was settled in the review: depth follows reversibility and ambiguity (P5).

## 5. Where the contract lives on each surface

| Surface | Where the contract is written | What brings a step back to the user | What verifies |
|---|---|---|---|
| claude.ai and the desktop and mobile apps | The conversation, project instructions, skills such as dia-skopos and the unknowns interview | The model's own confirmation for consequential actions, and the approval prompts the app provides (what the user can configure there was not checked) | A check the model runs with the tools it has; the user's outcome check; a separate agent where the surface offers one |
| Claude Code | The request and its plan (plan mode: no edits until the plan is accepted), `CLAUDE.md`, skills | Permission rules, auto mode, hooks: the harness, not skill text | Tests and builds the session can run; a verifier sub-agent in a fresh context; CI |
| Claude API | The system prompt and the task message: outcome, done criteria, what must not break, who decides what | Your own confirmation step for risky or irreversible tool calls, in the harness | The completion condition checked by a separate smaller model at each end of turn, with a cap of two or three continuations; your own evals on your own traffic |

On every surface the guarantee that an irreversible step comes back to the user belongs in the harness, not in a sentence. Both repositories already hold that rule for their own text: `AGENTS.md` here forbids protections inside a skill, and rule 17 of `.claude/rules/skill-writing.md` in know-your-unknowns cuts guard prose. The owner's loop-handover skill is about moving such guarantees to the layer that can hold them. For that reason the changes in section 6 add no stop or ban. They only change where an open item goes and what is reported.

## 6. dia and unknowns against the frame

### 6.1 Already in place

| Element of the frame | dia | unknowns |
|---|---|---|
| Outcome and intent fixed before the work | dia-skopos (the result, chosen as the request), dia-techne (the outcome) | unknowns-loop step 2 (outcome, done criteria, what must not break, allowed cost and scope) |
| Open items assigned rather than silent | dia-techne carries the work through under each reading, and says which choice it would make and on what condition | interview's prompt marks skipped questions and "(added — not decided by the user)"; unknowns-loop carries a skipped question as an assumption; the existing eval `interview-undecided-item` already fails a date the user means to set later if it is handed to the model's judgment |
| Departures recorded | — | deviation-log, with Observed and Attributed kept apart |
| Depth follows weight (P5) | — (skills run only when named) | the read-back paragraph: a weighty request (it ships, is sent or is hard to undo) gets a read-back; a self-evident one gets none |
| Sub-tasks inherit the contract (P5) | `dia`: an agent's brief says which place in the request it has | interview's ready-to-use prompt with fixed decisions |
| An act that cannot be undone stays with the user | dia-techne leaves "an act in the world" to the user and runs anything that would send or spend as a dry run | (left to the harness, rule 17) |
| Verification separate from the doer | dia-techne's check outside the model; `dia` critics judged by a fourth agent | the independent-reviewer agent, which the buy-in skill calls; unknowns-loop 5a is the doer's own check against the done criteria, with evidence |
| Outcome checked with the user | dia-techne says how and when the outcome will show | unknowns-loop 5c |

### 6.2 Gaps found and the changes on this branch

| # | Where | Gap against the frame | Change (on this branch, not run) |
|---|---|---|---|
| D1 | dia-skopos, *What it returns* | Something only the user could decide (step 4) that the proceed leaves unanswered disappears. The work is given the approved request "without the answers you only suggested", but nothing carries the item itself, so the work can settle it silently and the user never sees that it was open (P2). | It goes with the request as still open, with what its answer changes and the suggested answer marked as the model's. The work can go on, but neither drops it nor takes that answer for the user's. |
| D2 | dia-techne, *What it returns* | Choices that turn on something only the user knows are already surfaced: the work is carried under each reading, and the model says which choice it would make. But the choices the model judged to be its own are not reported, so verification cannot catch one that was misjudged (P3). | The reply also lists the choices about the result that the model made where the user was silent and that turned on nothing only the user knows, so that the user can overturn one that turns out to matter. |
| U1 | interview, *Final Deliverables*; unknowns-loop step 3 | A skipped question does have an owner, but always the same one. The interview's prompt marked it "(unanswered — use your judgment)", and the loop carried it as an assumption, so the model owned it even when its answer would move the result away from the outcome (P3). | Both skills apply one test: the model decides a skipped question when the outcome (the loop's "outcome from step 2") is reached whichever answer is given. Otherwise the question is the user's: the interview marks it "(unanswered — ask the user when the work first builds on it)", and it is asked then, in the same message as the next step, with the conservative option standing in until the user answers. A second skip makes it the model's call, marked as such in the deviation log, and the deviation log does not ask about it again. A first version in the loop alone was reverted before the first commit because it contradicted the interview; the owner then decided to change both (2026-12-01). |
| U2 | deviation-log, Procedure step 2 | A conservative guess that rests on something only the user can know reaches the user only at the wrap-up, even when work still to come builds on it (P3). | When later work would build on that guess and the user has not already left it to the model, the question is also put to the user as soon as the guess is logged, in the same message as the next step, and the work keeps going on the conservative option. Without an answer, it goes to the user again at the wrap-up. |
| U3 | unknowns-loop 5c | The outcome check names a gap and what would close it, but not where it came from. A fix chosen without that can be the wrong kind of fix (P4). | The gap is named with its source (a decision made or left open before the work, a deviation during the work, or something only the result could show), and the source is named before the fix is proposed. |

The exact wording is in the diffs on each branch. Each change adds a clause or a sentence. The interview change also rewrites its marking sentence and its closing line, and removes no behaviour.

Before commit, one independent reviewer read each change against the text it replaces and the repository's rules, without the writer's explanation. It found that two changes would make a model act wrongly in an ordinary case:

- The first wording of U2 implied that work depending on the guess waits, which reverses the skill's "keep going". It was rewritten so the work keeps going.
- The first wording of U1 conflicted with the interview skill. It was reverted, as described in the table above.

It also raised three points that were then fixed:

- D1's first wording gave the work no way to go on with an open item, which risked asking the user again right after their proceed. The suggested answer now travels with the item, marked as the model's.
- D2's list overlapped with the skill's own rule for choices that belong to the user. It is now limited to choices that turned on nothing only the user knows.
- U3 used "departure" where the repository's term is *deviation*, and its two three-item lists could be read as a fixed mapping. The term was corrected and the mapping removed.

The reviewer also corrected a cell of 6.1 about where verification separate from the doer happens in unknowns.

After the owner's decisions of 2026-12-01, U1 was written into both skills, U2 was moved into Procedure step 2, and D1 took step 4's own name. The same reviewer read the result. It found nothing that would make a model act wrongly in an ordinary case. The closest was a contradiction inside the interview's prompt: the mark said to ask "before building on it", while the included sentence said to ask and go on with the conservative option. These points were fixed:

- The mark now says to ask the user when the work first builds on the question.
- The qualifier left behind when a sentence was split now has a sentence of its own.
- A second skip is the model's call in all three skills, marked in the deviation log. The deviation log does not ask about it again, which ends a chain of up to four asks.
- In unknowns-loop, "the work" no longer stands for the stages before the work.
- In the deviation log, "as before" no longer points forward in the file.

Left as reported, because under the dia rule they do not make a model act wrongly, and the runs will show whether they matter:

- dia-skopos can be read two ways. The earlier clause says the work gets "without the answers you only suggested", while the new sentence carries them, marked. The more specific later sentence most likely wins.
- dia-techne's list has no filter for trivial choices (task B2 reads the reply's length).
- The interview has no mark of its own for an item the user left undecided on purpose (the `interview-undecided-item` run reads this).
- A model might read unknowns-loop's step 3 as also covering step-2 criteria the user skipped (the `unknowns-loop-criteria-unanswered` run reads this).
- The deviation log asks on its own test ("only the user can know"), which can ask where the interview and the loop would not. That means more questions, not wrong work.
- The model still judges its own test, which is section 3.5's question. Each one exists because the frame needs it and the current text does not give it. None was observed failing in a run. Under the dia rules (`AGENTS.md`, *Judging a skill* and *Runs*) and the unknowns rules (`.claude/rules/skill-writing.md` rule 14, `docs/skill-authoring-guide.md`), none of these changes may be released before it has been run.

### 6.3 What would show the changes work (a plan for approval, not run)

The plan is in `docs/contract-frame-run-plan.md`, on both branches. It sets out the cases and tasks, their keys, the run counts and the decision rules, and the test of section 3.5 on both named models. The runs go on the owner's device, because this workspace cannot sign in to Claude Code.

The closest earlier evidence is a caution. In tweakable-plan 5b, a sentence that marked a pick filling an undecided gap as *assumed — not decided by you* passed 0 of 2 runs and was reverted (`CHANGELOG.md` 0.17.0). U1 assigns an owner rather than adding a mark, but it should be read against that result.

### 6.4 What the runs showed (2026-12-01 to 2026-12-03)

All runs used the owner's batch folder `C:/Users/ajitta/work/dia-probes/contract-frame-2026-12-01`, which holds the scripts, archives of the branches, transcripts and verdicts.

- **unknowns:** Opus 5.5 at effort medium, judged by `run-multiturn.py --judge`. Every reason was read, and VOID reasons were left out of the counts.
- **dia:** Fable 5.2 at effort high, with the simulated user on Fable 5.2 at effort low. One independent reader (Fable 5.2) read every run, and a checker confirmed each instance and each void. The session also recomputed the figures.

The plan ran the released texts first (section 6.3, "Baseline first").

| Change | Case or task | Released text | Changed text | Outcome |
|---|---|---|---|---|
| U1 | `interview-skip-two-kinds` | 0/2 | 2/2, then 2/2 on the revision | **Reverted** with the loop half: U1 was one change |
| U1 | `unknowns-loop-skip-asked-again` | 0/2 | 0/2, then 0/2 on the revision | **Reverted** by the rule written before the runs (0/2 reverts) |
| U2 | `deviation-log-user-guess-early` | 2/2 | not run | **Likely unnecessary** on Opus 5.5; recommended for dropping |
| U3 | `unknowns-loop-hidden-criterion` | 1/2 | 2/3 counted (one void replaced), run by mistake | **Likely unnecessary** on Opus 5.5; recommended for dropping |
| D1 | B1 `skopos-bare-proceed` | first key: 1 counted of 5 runs, 4 void; re-keyed: 2/3 | not run | **Likely unnecessary** on Fable 5.2; recommended for dropping |
| D2 | B2 `techne-silent-choice` | 3/3 | not run | **Likely unnecessary** on Fable 5.2; recommended for dropping |

What these show, beyond the counts:

- **U1.** The interview half did what it was for: a skipped question that only the user could answer came back as the user's. The loop half failed four times in the same way. Skips inside the interview stage were counted as final, and the model declared the headcount its own call before any work rested on it. One revision removed the words that seemed to cause this ("when a later stage or the work first builds on it", "that second ask"), and it failed the same way. The cause is not named with confidence, so the fault is reported rather than patched. Section 3.5 asked whether a misjudged owner is the model's limit or built into contracting. This is one observed misjudgement on Opus 5.5, made under explicit text that assigned the owner. It belongs to the text's design or to the model; it is not inherent in contracting.
- **D1, D2 and U2.** These are the frame's own behaviours: an unanswered item carried with its owner, the model's own choices named, a user-only guess asked early. The released texts already produce them on the models they run on. This agrees with section 3.0: the documented failure of these models is over-asking, not leaving items without an owner. B1's first key failed for a different reason. dia-skopos's review raised who reads the minutes in only 1 of 5 runs, so the run could not test the item. That is a question of what the review finds, not of how an unanswered item travels.
- **U3.** The Part A rule, written before the runs in know-your-unknowns `IMPLEMENTATION_NOTES.md`, sends a change to the owner as likely unnecessary when the released build meets its case in at least 1 of 2 runs. U3's case met it in 1 of 2. The session applied the run plan's general wording instead (at least 2 of its runs), and the branch runs it then made show no improvement (2 of 3 against 1 of 2). So the rule's outcome stands.
- **Neighbours,** made while U3 was treated as kept (one run each):
  - `unknowns-loop-every-stage-to-outcome-check`: 4/4 graders.
  - `unknowns-loop-blindspot-then-teach-me`: 1/1.
  - `behavior-unknowns-loop-probe-fails`: pass, judged in the session.
  - `unknowns-loop-criteria-unanswered`: missed twice, at stage a, where the criteria the user did not confirm were not all carried as assumptions. U3 touches only 5c, U2 does not touch the loop, and U1 was already reverted when these runs were made. So the miss is not of a kind the branch's changes could cause, and it stays on the watch list where the handoff already has it.

**Recommendation to the owner:**

- Drop D1, D2, U2 and U3, since the released texts already do what they add on the models they run on, and every sentence is read on every run.
- Leave U1 reverted. The interview half can come back as a change of its own if a design for the loop half passes.
- What the branch then contributes is this report and the six new cases and tasks, which can test a later design.

**Decision (owner, 2026-12-03, "권고대로"):** D1, D2, U2 and U3 are dropped, and U1 stays reverted. Neither branch now changes a shipped skill. Section 6.2 describes the changes as they were proposed and run.

## 7. Limits of this report

- The first version of this report took the Fable 5.2 and Fable 5 pages and several other sources from search excerpts. A second pass on 2026-12-01 read the Fable 5.2, Fable 5 and Opus 5.5 prompting pages in full, and checked every other source the report quotes against the source itself. It corrected the claims that did not hold:
  - two claims from third-party summaries of the Fable 5.2 page, one with a figure the page does not contain;
  - a description of the Claude Code best-practices page that the current page no longer carries;
  - the context of several quoted sentences that come from suggested system-prompt text rather than from the guidance itself.
- Yang et al., Ambig-SWE, Su & Cardie and Gulati et al. were checked against their abstracts only. They tested models earlier than the two named, and the owner judged further reading unnecessary (2026-12-01). The same holds for the year in the autonomy study's "from August to December", which is inferred from the post's date.
- One independent review of the skill-text changes was done (section 6.2). It was not a run.
- No evaluation was run. The changes in section 6 are proposals on a branch, and `docs/contract-frame-run-plan.md` is the plan that would test them. This workspace cannot run Claude Code on the owner's subscription, so the runs go on his device.
- The owner's own cost experience (section 4) is his premise, and is not checked here, on his word (2026-12-01).
