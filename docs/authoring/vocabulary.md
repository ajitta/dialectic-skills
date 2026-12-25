# Vocabulary

The words the skills and these documents use, one word for each concept. A skill uses these words and no others for these concepts; a new term is added here before it is used. A word is replaced in a text only where it names the same concept as the term: where the concept differs, the text keeps its own word, and a table below names it.

Two kinds of term:

- **The repository's terms** (§1, §2): the concepts the skills share or that collide between them.
- **Terms of art** (§3): established words the engine already knows from its training. Where a skill describes such a concept at length, it uses the word instead and adds only what it does differently, because a known word carries the whole concept and steers by the meaning the model learned (the public guide's "concise is key", `glossary.md`).

The rule of one term for each concept is the public guide's (`glossary.md`, "consistent terminology") and one of the four faults dia-regula looks for.

Where Anthropic's documentation names the same concept, its word is the term, and the Source column says so; those words and their meanings are in `glossary.md`. Where Anthropic's word names another concept, the term avoids it (§2).

## 1. Terms of the skills

| Term | Meaning | Not used for it | Source |
|---|---|---|---|
| user | the person who called the skill | | Anthropic, "user" |
| respondent | whoever answers a skill that holds a dialogue, or a judge: a person or an agent (`dia`; a dialogue skill says "they") | someone to answer | the skills' own word |
| you | the model running the skill | the model, the assistant | the public guide addresses the model directly |
| request | what the user wrote, in their words | | Anthropic, "user request" |
| task | the work the request asks for | job | plain English |
| target | what a skill examines or revises. Each skill names its kind: claim, position, argument, plan, draft, idea, text | | the skills' own word |
| goal | what is to be different once a piece of work or a thing is used: for the task, in the user's work; for a draft or a plan, in its reader or the world | result, outcome, what the plan is for, what the target is for | Anthropic, "your goals" |
| what rests on it | the decision, action, conclusion or thing built that will be based on a claim, a conclusion or a position, and can fall with it | what the conclusion has to carry, what the position is for, goal | dia-conjecture's phrase |
| what the idea is for | the respondent's own reason for an idea, in any form, never supplied by you (dia-quaestio asks for it; dia-elenchus takes it only where it was said) | goal | the skills' own phrase |
| stated purpose | a purpose the target states for itself (dia-negative) | goal | the skill's own phrase |
| reading | what you take the user to mean beyond their words, given as yours | interpretation, inference | plain English |
| assumption | what is taken as true and not checked: for a plan, what it silently depends on | | Anthropic, "assumption" |
| output | everything a skill hands back: the reply, and anything it made or changed | result | Anthropic, "output format" |
| reply | the message a skill returns | review, report | plain English |
| result | what a piece of work, a check or a computation comes to (dia-techne: the answer the work reaches) | goal, output | Anthropic, "tool results" |
| judgment | what a skill that examines a target concludes about it | result | the skills' own word |
| record | the account of a dialogue, given at its end; a dialogue can be continued from it | brief | the skills' own word |
| finding | an item a skill reports against the target | | Anthropic, "finding" (Claude Code best practices) |
| fault | what is or may be wrong with a thing under examination: in a target, the kinds a critic looks for (`dia`); in the model's own reasoning, what the user shows; in a skill, a wrong act seen in a run or in use (these documents) | | plain English |
| criteria | the standard the user gives for a review | success criteria | Anthropic, "review it against criteria" |
| review | examining a draft or a text for what is wrong in it | the reply of dia-skopos | plain English |
| approval | the user's word to start the task, after dia-skopos shows what it would do; the go-ahead, in the user's terms | proceed | Anthropic, "ask for approval" |
| check | anything that can show that a statement or a result is wrong | verification step | plain English |
| outside check | a check that rests on evidence and not on your own reading or recall: a tool run, a source read, a sum worked from the figures in it, or what the user supplies (a requirement, a fact about their own system, a primary source) | checked outside the model, judged by the model | the skills' own phrase |
| evidence | what settles a question: an outside check, or a fact the user supplied | | plain English |
| open | not settled by the material, a check or the user; written as a condition into the step or the sentence it affects | wrong, false | plain English |
| defect | a place where the draft is wrong or lacks something, confirmed or suspected (dia-emend) | fault, in the other texts | the skill's own word |
| interpretation | what you take the user or the draft to mean beyond their words, given as yours (dia-emend) | reading, in the other texts | plain English |
| verdict | the state in which the dialogue leaves the definition, one of a fixed four (dia-elenchus) | judgment | the skill's own word |
| nobody will answer | the fact, told to a skill, that no reply can come; dia-elenchus then gives its first question alone | | Anthropic, "nobody is available to answer" (headless mode) |
| course | a line of action: the plan's, the one its opposite assumptions give, or the one you would take | | the skills' own word |
| the thing they need next | what the user needs in order to act on the judgment, handed over finished: the text as it should now stand, a figure, a file, a message to send. Each skill names its own; these documents say "the finished thing" | the plan or offer of it | the skills' own phrase |
| placeholder | a visible mark where only the user can supply the content; a skill always says it is visible, because Anthropic's prompting guides use the word for stub or made-up content the model must not leave | | plain English |

## 2. Terms of `dia` and of these documents

The terms of evaluation (task, trial, transcript, assertion, grader, reference solution, baseline, regression and capability eval) are Anthropic's, in `glossary.md`.

| Term | Meaning | Not used for it | Anthropic's word |
|---|---|---|---|
| critic | an agent that `dia` starts to look for one kind of fault in a target | reviewer | subagent |
| judge | the agent that runs dia-adjudicate on the critics' reports | | LLM judge |
| report | what a critic returns, and what dia-adjudicate rules on | the findings of dia-regula | report |
| brief | what `dia` hands an agent | the record of dia-quaestio | brief |
| purpose | what a skill is for in every run: its opening paragraph | goal | |
| plain request | the request as the user would type it without the skill; in a run, the side with no plugin | | |
| engine | claude-opus-5-6, the model every skill is written for and run on | | model |
| released text | the skill text that users have now; its stored trials are the baseline of a release | old text | |
| batch | the trials and readings one plan makes, kept in one folder | | |
| reviewer | a subagent that reads a skill text, not a trial | grader | |

**Anthropic's words for other concepts.** These are not used for the terms beside them:
- *check*: in Claude Code's best practices, something run that comes back pass or fail, which is an outside check here; a check here is anything that can show a statement wrong.
- *transcript*: the complete record of a trial; not the record of a dialogue.
- *outcome*: the final state a trial leaves; not the goal.
- *success criteria*: the states of an output that show work is done; no skill states them, and the criteria of a review are the user's.

## 3. Terms of art

A term of art is used where it names what the sentence means, with what the skill does differently said beside it. Where the engine's own sense of a word differs from the skill's and the difference cannot be said in a clause, the skill keeps its own wording. Each word here was checked by asking a fresh instance of the engine to define it with nothing else in its context. Not used as terms of art, because the engine's sense differs from the skill's: SAST's test (the engine knows it as rating importance and certainty), dialectical inquiry (the engine expects a synthesis every time), the principle of charity (it reads a position so that it comes out consistent, which dia-reductio must not do), appeal to authority (the engine takes it as a fallacy unless the authority is sound), and steelman (to the engine it means improving the idea, which dia-quaestio does not do while it questions). A term that only a reference file uses belongs to that file and is not listed. Not known to the engine: Rieseberg's altitude, depth and range.

| Term | Where | What the skill does differently | Source |
|---|---|---|---|
| elenchus, aporia, the midwife (maieutic) | dia-elenchus | no irony; each revision is kept as an idea born; the respondent does the defining, the agreeing and the revising; the model offers no definition, advice or option while the dialogue runs | Plato, early dialogues; *Theaetetus* 149a-151d |
| Socratic questioning (its six kinds are in the question bank) | dia-quaestio | every question is aimed at the assumption that would hurt most if it were wrong, and asks for what the respondent already knows | R. Paul and L. Elder, *The Art of Socratic Questioning* |
| lemma-incorporation | dia-conjecture | the condition a breaking case lacks is built into the claim; a list of exceptions is no repair | I. Lakatos, *Proofs and Refutations* |
| warrant | dia-warrant | usually unstated, so you say it out loud and ask in which cases it fails | S. Toulmin, *The Uses of Argument* |

## 4. Person

- **Description:** third person, saying what the skill does ("Examines a claim…"), then the full gate sentence (`docs/spec.md` §3 item 4). The public guide asks for the third person because the description is put into the system prompt.
- **Body:** the imperative, with "you" for the model that runs the skill, "the user" for the person who called it, and "they" for the person a dialogue skill questions.
- A skill's opening may put the case first and the person in the third person ("Someone relies on a claim about every case").
