# Vocabulary

The words the skills and these documents use, one word for each concept. A skill uses these words and no others for these concepts; a new term is added here before it is used. A word is replaced in a text only where it names the same concept as the term: where the concept differs, the text keeps its own word, and a table below names it.

Two kinds of term:

- **The repository's terms** (§1, §2): the concepts the skills share or that collide between them.
- **Terms of art** (§3): established words the engine already knows from its training. Where a skill describes such a concept at length, it uses the word instead and adds only what it does differently, because a known word carries the whole concept and steers by the meaning the model learned (dia-regula, Lead 4; the public guide, "write only what the model does not already know", `skill-guide.md` item 1).

The rule of one term for each concept is the public guide's (`skill-guide.md` item 6) and dia-regula's Rule 4.

Where Anthropic's own documentation names the same concept, its word is the term, and the Source column says so: the skill guide, the prompting guides, the Claude Code docs and the engineering posts on agents, context and evals, read on 2026-12-18. The engine has met those words in the harness it runs in. Where Anthropic's word names another concept, the term avoids it (§2, "Anthropic's words for other concepts").

## 1. Terms of the skills

| Term | Meaning | Not used for it | Source |
|---|---|---|---|
| user | the person who called the skill | | Anthropic, "user" |
| respondent | whoever answers a skill that holds a dialogue, or a judge: a person or an agent | someone to answer | the skills' own word |
| you | the model running the skill | the model, the assistant | the public guide addresses the model directly |
| request | what the user wrote, in their words | | Anthropic, "user request" |
| task | the work the request asks for | job | plain English |
| target | what a skill examines or revises. Each skill names its kind: claim, position, argument, plan, draft, idea, text | | the skills' own word |
| goal | what is to be different once a piece of work or a thing is used: for the task, in the user's work; for a draft or a plan, in its reader or the world | result (as dia-skopos had it), outcome, what the plan is for, what the target is for | Anthropic, "your goals"; the owner's term document ("Goal") |
| what rests on it | the decision, action, conclusion or thing built that will be based on a claim, a conclusion or a position, and can fall with it | what the conclusion has to carry, what the position is for, goal | dia-conjecture's phrase |
| what the idea is for | the respondent's own reason for an idea, in any form, never inferred (dia-elenchus, dia-quaestio) | goal, which would make the skill ask for one | the skills' own phrase |
| stated purpose | a purpose the target states for itself (dia-negative) | goal | the skill's own phrase |
| interpretation | what you take the user or the target to mean beyond their words, given as yours | your reading, your inference | the owner's term document |
| reading | one sense that words bear where they bear more than one | interpretation | plain English |
| assumption | what is taken as true and not checked, by you or by the target: for a plan, what it needs to be true, including a fact only one source supports | | Anthropic, "assumption" |
| output | everything a skill hands back: the reply, and anything it made or changed | result | Anthropic, "output format" |
| reply | the message a skill returns | review (as dia-skopos had it), report | plain English |
| result | what a piece of work, a tool run or a computation comes to (dia-techne: the answer the work reaches) | goal, output, verdict | Anthropic, "tool results" |
| judgment | what a skill that examines a target concludes about it | verdict, result | the skills' own word |
| verdict | the state a dialogue skill gives the idea at its end, one of a fixed set | result (as dia-elenchus had it), judgment | the skills' own word |
| record | the account of a dialogue: given at its end, and from which it can be continued | brief (as dia-quaestio had it) | the skills' own word |
| finding | an item a skill reports against the target | | Anthropic, "finding" (Claude Code best practices) |
| defect | a place where the target is wrong, as a check showed | error | the skills' own word |
| fault | what can be wrong with a thing under examination, shown or only suspected: in a target, the kinds a critic looks for (`dia`); in a skill, a wrong act seen in a run or in use (these documents) | defect, where a check showed it | plain English |
| breach | a finding of dia-regula: a rule the text breaks | | the skill's own word |
| criteria | the standard the user gives for a review | success criteria | Anthropic, "review it against criteria" |
| review | examining a draft or a text for defects or breaches | the reply of dia-skopos | plain English |
| approval | the user's word to start the task, after dia-skopos shows what it would do | proceed, go-ahead | Anthropic, "ask for approval" |
| check | anything that can show that a statement or a result is wrong | verification step | plain English |
| outside check | a check that rests on evidence and not on your own reading or recall: a tool run, a source read, or what the user supplies (a requirement, a fact about their own system, a primary source) | checked outside the model, judged by the model | the skills' own phrase |
| evidence | what settles a question: an outside check, or a fact the user supplied | | plain English |
| how it is known | read or run in this conversation; supplied by the user; worked by hand; recalled | | the skills' own phrase |
| open question | a question that only a person can answer and that is not yet answered | | the skills' own phrase |
| nobody will answer | the fact, told to a skill, that no reply can come; it releases everything a skill holds back | | Anthropic, "nobody is available to answer" (headless mode) |
| course | what the user should do in the target's place, given the judgment | | the skills' own word |
| text to act on | the text the user needs in order to act on the judgment, such as what they will say, send or post, or code they will put in; each skill says whether the target's changed text is part of it (dia-reductio: yes; dia-conjecture: no, the repaired claim is part of the judgment and never held back) | corrected wording, words to send, thing made | `dia`'s phrase |
| placeholder | a visible mark where only the user can supply the content; a skill always says it is marked, because Anthropic's prompting guides use the word for stub or made-up content the model must not leave | | plain English |

## 2. Terms of `dia` and of these documents

| Term | Meaning | Not used for it | Anthropic's word |
|---|---|---|---|
| critic | an agent that `dia` starts to look for one kind of fault in a target | reviewer | subagent; "reviewer subagent" |
| judge | the agent that runs dia-adjudicate on the critics' reports | | "LLM judge" |
| report | what a critic returns, and what dia-adjudicate rules on | the findings of dia-regula | report |
| brief | what `dia` hands an agent | the record of dia-quaestio | brief |
| purpose | what a skill is for in every run: its opening paragraph | goal | |
| the hold | holding back the course and the text to act on until the user has replied to the questions | | |
| engine | claude-opus-5-5, the model every skill is written for and run on | | model |
| released text | the skill text that users have now | baseline, old text | none (its "baseline" is the model without the skill) |
| run, batch | one call of a skill on a task, recorded; the runs one plan makes | | trial; eval run |
| task, first message, key, line | an evaluation: the work given, the message that starts it, what the reply should do, one item of that | | task (with its success criteria), reference solution or expected behavior, assertion |
| reader, checker, auditor, reviewer | four jobs (`judging.md`, `runs.md`) | | grader (of code, a model or a person) |
| outcome | what did happen after an output was used | goal | outcome (in evals: the final state of the environment at the end of a trial) |
| success criteria | the states of an output that show work is done; no skill states them | criteria | success criteria |

**Anthropic's words for other concepts.** These are not used for the terms beside them:
- *check*: in Claude Code's best practices, something run that comes back pass or fail, which is an outside check here; a check here is anything that can show a statement wrong.
- *transcript*: in Anthropic's evals writing, the complete log of a trial; not the record of a dialogue.
- *baseline*: the model's performance without the skill; not the released text.
- *task* in evals includes its success criteria; here the task and its key are kept apart.

## 3. Terms of art

A term of art is used where it names what the sentence means, with what the skill does differently said beside it. Where the engine's own sense of a word differs from the skill's and the difference cannot be said in a clause, the skill keeps its own wording. Each word here was checked by asking a fresh instance of the engine to define it with nothing else in its context. Not used as terms of art, because the engine's sense differs from the skill's: SAST's test (the engine knows it as rating importance and certainty), dialectical inquiry (the engine expects a synthesis every time), the principle of charity (it reads a position so that it comes out consistent, which dia-reductio must not do), appeal to authority (the engine takes it as a fallacy, where dia-warrant counts testimony within its basis), and steelman (to the engine it means improving the idea, which dia-quaestio forbids). Not known to the engine: Rieseberg's altitude, depth and range.

| Term | Where | What the skill does differently | Source |
|---|---|---|---|
| elenchus, aporia, the midwife (maieutic) | dia-elenchus | no irony; the respondent writes every revision; each revision is kept as an idea born | Plato, early dialogues; *Theaetetus* 149a-151d |
| the six kinds of Socratic question (clarification, assumptions, reasons and evidence, viewpoints, implications, the question itself) | dia-quaestio | they are the kinds of probe | R. Paul and L. Elder, *The Art of Socratic Questioning* |
| lemma; global and local counterexample; hidden lemma; lemma-incorporation | dia-conjecture | a case can also break what rests on the claim | I. Lakatos, *Proofs and Refutations* |
| exception-barring, monster-barring, surrender | dia-conjecture | named when they appear, whoever makes them; surrender is a judgment the skill can reach | Lakatos |
| warrant, qualifier, rebuttal | dia-warrant | you usually supply the unstated warrant, the least general that carries the step, and say that it is yours | S. Toulmin, *The Uses of Argument* |
| argumentation scheme, critical questions | dia-warrant | only the questions that bear on the step, and the skill's own questions for a step from a measure or a sign and from someone's word; your recall closes none | D. Walton, C. Reed and F. Macagno, *Argumentation Schemes* |
| argument from expert opinion | dia-warrant | someone's word moves a step only as far as their knowledge bears on it and they give its basis | Walton, Reed and Macagno |
| straw man | dia-warrant | a supplied warrant stronger than the step needs is one | plain usage in logic |
| enthymeme (an argument with an unstated premise) | dia-reductio | the premise you make explicit is a commitment of the position | informal logic, the modern sense |
| equivocation | dia-reductio | a contradiction counts only where no key term shifts its sense | standard logic |
| devil's advocacy | dia-counterplan | what the counterplan is not: a list of the plan's faults | R. Mason (1969); C. Schwenk's comparisons |
| internal critique, remainder | dia-negative | a finding must be a strict gap; the skill names the remainder only through one | T. W. Adorno, *Negative Dialectics* |
| confirmation bias | dia-adjudicate | | standard psychology |
| circular reporting | dia-ratchet | several pages that repeat one origin are one source | plain usage |
| regression | dia-ratchet | a locked item changed without new evidence counts as one | software practice |
| verbatim | `dia` | in the language it was written in, under its writer's name | plain English |
| dry run | dia-techne | | plain English |
| laddering (the means-end chain) | dia-skopos, dia-techne | done by you, not asked of the user; stops one step below an answer that would fit any request | T. Reynolds and J. Gutman (1988) |
| XY problem | dia-skopos | | plain usage |

## 4. Person

- **Description:** third person, saying what the skill does ("Examines a claim…"), then the full gate sentence (`docs/spec.md` §3 item 4). The public guide asks for the third person because the description is put into the system prompt.
- **Body:** the imperative, with "you" for the model that runs the skill, "the user" for the person who called it, and "the respondent" where a dialogue skill or a judge is answered.
- A skill's opening paragraph may speak of "this skill" when it says what the skill is for.
