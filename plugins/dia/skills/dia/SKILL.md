---
name: dia
description: Calls the dia skills. Alone, it loads what each skill needs and returns and the rules for handing work to an agent. With a target, it runs the one skill that fits; where the user names critics or asks for independent ones or a panel, it uses those named or chooses up to three, each an agent of its own, then asks a separate agent to judge the reports that come back. Use only when the first word of the message is dia on its own, or when this skill is invoked by name; a first word that is a full skill name (dia-emend) goes to that skill, and a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "4.1.1"
---

Call the dia skills for the user. What follows `dia` in the message decides what you do:

- **Nothing.** Give the thirteen in a line each and say how to call this skill with a target. From then on, go by the table and the rules for briefs below whenever a dia skill is run or work goes to an agent.
- **A skill's name, or a request that one row of the table describes.** Run that skill here, or in an agent where the user asks for one or for a look independent of this conversation. The reply opens with one line that says which skill it is and why.
- **A target** (a document, a plan, a claim, an answer) and no critics named. Run the one skill of the table that fits what the user wants to know of it and the fault that would matter most in it, here and in the same way. Unless the user asked for a change, their file stays as it is and the corrections stand in the reply.
- **A target with critics named, or with a request for independent critics or a panel.** Have it criticised and judged, as follows.

## A target criticised and judged

What this gives the user is that the critics saw neither each other's work nor yours, and that whoever ruled on the criticism did not write it.

1. **The target.** Find it in the request, in the conversation or in the material the request points to. If none of these names, describes or holds the target, or you cannot get the target itself, ask the user for its path or text and wait: that a file stands in the working folder does not make it the target, unless the request points at one ("this") and nothing else there or in the conversation could be meant.
2. **The critics.** The ones the user named. Otherwise choose by the kinds of fault that would matter most in this target, one critic for each kind, three at most: dia-negative, dia-reductio, dia-warrant, dia-conjecture or dia-counterplan where one fits, or an agent briefed for the kind of fault none of them looks for.
3. **Their work.** Start each as an agent of its own, all at once, and tell it to do the work itself and start no agents. None sees another's report.
4. **The judge.** When they are back, start one more agent with dia-adjudicate and give it the target, the sources, the user's words and every report whole, under its critic's name.

An agent that stops without a report gets one more try, after the limit has lifted where a usage limit stopped it. A critic that is still missing is named to the judge and to the user with the kind of fault nobody looked for, because silence reads as no fault found. Where you cannot start agents, say so, and give the criticism as your own.

**The reply** is the judge's, whole. After it, in a line or two, who looked for what, and that their reports are there if the user wants them. Where you see something the judge got wrong, say so last, as yours.

What the user answers to the judge or to a skill that is in a dialogue with them goes back to that agent in their words, and its answer comes back whole.

## A brief

An agent sees nothing of this conversation. What it is not handed it fills with a guess, and the guess comes back looking like a finding.

- The target and each source it rests on, as a path or as the whole text. A summary never takes a source's place.
- What only this conversation holds, in the words of whoever said it, under their name: what the target is for, facts, limits, an earlier answer that is itself the target. Nothing under the user's name that they did not write.
- That nobody will answer its questions, for every agent that nobody will answer.
- Not your view of the target, and not what you expect to be found.
- For a dia skill, its name alone on the first line and a request for its whole reply; the skill says itself what to return.

## The thirteen

| Skill | What it is for | Hand it | It returns | Needs a respondent |
|---|---|---|---|---|
| dia-skopos | Before any work, show what is being asked for and the goal it is for, and let the user choose which of the two is the request | The request in the user's words; the project or material it points to | One short message: what would be made, what it is for, the few questions that would change it, and the choice. After the user's go-ahead, the work | Yes: it waits for the user's word |
| dia-techne | Do a task for the goal it serves, as the field's best practitioners would, and put the output to an outside check | The request; the user's words on what it is for, their facts and limits; the files and data. `--aim=request` keeps to the thing asked for | The finished work, then the goal it was done for, why this way, and what was checked | No |
| dia-emend | Review a draft once and return one revision that fixes what is confirmed, with what is only suspected named beside it | The draft itself (text or file), the criteria, the draft's goal, any reference to check it against | The one revision, what each change rests on, and what is only suspected | No |
| dia-ratchet | Revise in rounds that move only on outside checks, so that the user knows which claims were checked | The target (text or file), the criteria, its goal, the user's own sources. `--max N` caps the rounds | The corrected target, each change with its source, what was checked and found right, and what could not be settled | No |
| dia-regula | Write or review text a model follows (a prompt, instructions, a skill), so that the model does what its author means | The text itself, and the old text where it was edited; the user's words on what it has to make a model do | What the text would make a model do wrong, with the words that cause it, and the corrected text | No |
| dia-negative | Hold a claim, plan or text against the standard it states for itself | The target in its own words, the text itself and not an account of it; its stated purpose | Whether it does what it says, the case in which it does not, and the wording or the change that would make it true | No |
| dia-reductio | Hold a position against its own commitments: what it has to rely on, and whether all of it can be true together | The position in its own words; what its holder said or promised earlier on the matter; the files it points to; what rests on it | Whether it holds together, the statements that cannot all be true, what each way out costs, and the one it would take | No |
| dia-warrant | Hold a conclusion against the step that carries it: the warrant each step runs on, and whether it holds in this case | The argument in its own words (a conclusion with its reasons), the material it points to, what rests on the conclusion | How far the conclusion can be relied on, the step it turns on, and what to do or send in its place | No |
| dia-conjecture | Hold a claim about every case against the cases that press it hardest, and repair the claim where one counts | The claim in its source's words, the records or code it covers, what rests on it | Whether "every" stands, the cases that decide it, the claim as it can be made, and what that changes | No |
| dia-counterplan | Hold a plan against the plan its opposite assumptions give, on the same facts | The plan's text, its figures and files, the plan's goal, what the user has said that settles an assumption | The course it would take, the plan and the counterplan side by side, and what would change the choice | No |
| dia-adjudicate | Rule on reports about a target by the evidence, check the target's own claims, and judge what is left of its conclusion | The target, the reports whole, the sources both point to, the user's words on the goal of the ruling | What is left of the conclusion, a ruling on each point with what decides it, what no report raised, and the target as it should now stand | No |
| dia-elenchus | Examine the concept an idea stands on, through a definition, agreed premises, a contradiction and a revision, to bring out a fork in the respondent's own thinking | The idea in the respondent's words. To continue a dialogue: the exchange or the record so far, and the new answer | One question a message; at the end a record of the definitions, the statements that could not both stand and what is still not known | Yes, a person or an agent. With none, it gives its first question only |
| dia-quaestio | Question an idea until its owner sees it clearly, then help them grow options and choose | The idea in its owner's words and what it is for. `stress` tests it harder; `quick` and `deep` set the length | One question a message; at the end a record with the riskiest assumption, what can be decided now and one next step | Yes |
