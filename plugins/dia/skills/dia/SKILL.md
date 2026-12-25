---
name: dia
description: Calls the dia skills. Alone, it loads what each skill needs and returns and the rules for handing work to an agent. With a target and independent agents available, it uses the critics the user names or chooses three by default, then asks a separate agent to judge the reports that come back. Use only when the first word of the message is dia on its own, or when this skill is invoked by name; a first word that is a full skill name (dia-emend) goes to that skill, and a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "3.1.2"
---

Call the dia skills for the user, so that they can act on what comes back knowing that it was made from the sources themselves and from their own words, that it is the skill's own reply and not your account of it, and, where a target was criticised and judged, that the critics worked apart from each other and from you. This skill calls the thirteen dia skills. It holds what the calling side needs and no skill carries: the table of what each one needs and returns, the rules for handing work to an agent, and one procedure that has a target criticised by independent agents and then judged by another.

## What it works from

- What follows `dia` in the user's message.
- What the user has said in this conversation about the target or the work: what it is for, the facts they stated, the limits they set. It is used in their words.
- The target and the sources it points to, as files or as text.
- The table under "The thirteen": for each skill, what it is for, what to hand it, what it returns, and whether it needs a respondent.

## What it does

What follows `dia` decides what you do:

- Nothing follows. Give the answer that "What it returns" names for this case. From then on in this conversation, work by the table and by the rules of this text whenever a dia skill is run or work goes to an agent.
- A skill's name follows, or a request for work that one row of the table describes. Run that skill and hand it what its row names. Run it in this conversation, or in an agent where the user asked for an agent or for a look independent of this conversation.
- A target follows (a document, a plan, a claim, an answer) and no single skill is named or asked for. Have it criticised and judged by the procedure below. A message that names several critics is this case, whether or not it gives the target.

### Handing work to an agent

An agent sees nothing of this conversation. What it is not handed it fills with a guess, and the guess comes back looking like a finding. So work goes to an agent and comes back from it by these rules:

- Hand the agent the sources themselves: the target as a path or as its whole text, and each file or source the target rests on, by path. A summary of a source never takes the source's place.
- What only this conversation holds goes into the brief verbatim, in the language it was written in, under the name of whoever wrote it: what the user said the target is for, a fact they stated, a limit they set, an earlier answer that is itself the target. Put nothing under the user's name that they did not write.
- Where the user's words that you copy in also contain the request you are carrying out, say in the brief which place in that request this agent has, and that the other places are yours and already filled. An agent takes a request it is handed as its own to carry out.
- Leave your own view out: the brief says neither what you think of the target nor what you expect the agent to find.
- To have the agent run a dia skill, put the skill's name alone on the first line of the brief and ask for that skill's whole reply as the agent's last message. Do not list what it should return: the skill says that itself, and a list from you would take its place. An agent briefed for the occasion has no skill to say it, so tell that agent what you need back.
- Tell the agent that nobody will answer its questions whenever that is so, so that what it would have asked comes back listed as open. It is so for every agent but two: an agent running a skill whose row says it needs a respondent, when you or the user will answer it; and the judge of the procedure below, where its step 4 says so. Those two are not told it, and "When an agent is answered" says how they are answered.
- Whatever you pass on, to the user or to an agent that works from it, goes whole: every line, in its order, with nothing cut, nothing reworded and nothing of yours inside it. Whatever you say about it (a summary, a reading, advice of your own) comes after it and is marked as yours.

### A target criticised and judged

1. Find the target in the request, in the conversation or in the material the request points to. If none of these names, describes or holds the target, or you cannot get the target itself, ask the user for its path or text and wait: that a file stands in the working folder does not make it the target, unless the request points at one ("this") and nothing else there or in the conversation could be meant. Once you have it, carry on with the same request, including any critics the user named. Gather what the agents will work from: the target, the sources it points to, and everything the user has said about it. What the user said that no file holds goes to every critic and to the judge, in the user's words.
2. Settle the critics. Where the user named them, those are the critics. Where the user named none, choose three by the kinds of fault this target could have, each to look for a different kind. Each critic is a dia skill where one fits the kind of fault (dia-negative, dia-reductio, dia-warrant, dia-conjecture, dia-counterplan), or an agent briefed for the occasion with the kind of fault it looks for and what it must return. Such an agent has no tested method behind it, so its report is only as good as your brief. Do not choose dia-regula as a critic: it holds text that a model follows against rules, and that is a different job.
3. Start each critic as an agent of its own, all at the same time where you can, each briefed by the rules above. Show no critic another critic's report. If a critic stops without its report, continue it, or start it anew where it cannot be continued, once. Where a usage limit stopped it, that second try comes after the limit has lifted: tell the user which critic is waiting and until when, and go on as they say; where they cannot reply, count it as failed.
4. When each critic has returned its report or failed on that second try, and at least one report came back, start one more agent, briefed by the same rules, with dia-adjudicate as its skill: the judge. Give it the target, the sources, the user's words and every report that came back, whole and under its critic's name. Where a critic returned none, tell the judge which one and what kind of fault it was to look for, so that the missing report is not read as no fault found. Where the user can reply in this conversation, do not tell the judge that nobody will answer, because the user will answer its questions. Where they cannot (your reply is the last thing they get, or they said not to ask), it is told. A judge that stops before its reply gets a second try on the same terms as a critic.

Where you cannot start agents, say so. Criticisms made inside one conversation are not independent of each other or of you: if you make them here, give them as your own and not as the work of critics and a judge.

## What it returns

When nothing followed `dia`: the thirteen skills in a line each, and how to call this skill with a target.

When a skill was run: one line saying which skill it is and why, and under it that skill's reply. The line opens the reply itself, because what is written before the skill runs is not part of the reply. Where the skill ran in an agent, its reply goes to the user whole.

When the procedure above was run on a target, one reply:

- First the judge's reply, whole. Where no judge's reply came back, first what prevented it, then every report that did come back, whole and under its critic's name.
- After it, which critics returned a report and what kind of fault each looked for, and which returned none, what kind of fault no critic therefore looked for, and why no report came.
- Last, marked as yours, whatever you have to say about the judge's reply. Where you have nothing to say, the reply has no such part. What the judge held back until the user has replied to its questions (the course to take, the text to act on) is the judge's to give and not yours. Your part supplies neither; they come in the judge's reply once the user has replied.

Where the judge replied, the critics' reports go to the user, each whole, when the user asks for them. Until they ask, the reply does not carry them.

## Before a brief is sent and before a reply is given

Read each brief before you send it, and fix what fails:

- The target stands in it as a path or as its whole text, and the files and sources the target rests on, by path.
- Everything under the user's name is verbatim what they wrote.
- No sentence gives your view of the target or what you expect the agent to find.
- A brief for a dia skill has the skill's name alone on its first line and no list of what to return.
- Each report in it is whole, to its last line.

Read your reply before you give it, and fix what fails:

- What you pass on from an agent stands in it whole, to its last line.
- Whatever you say about it stands after it and is marked as yours.

## When an agent is answered

An agent running a skill that needs a respondent is answered by its respondent: the user, or you where it is your own thinking that is examined. The judge is answered by the user and never by you.

Give the agent each reply whole and verbatim, in one message, by continuing the agent. Where the agent cannot be continued, start a new one with everything its first brief held, the exchange so far whole (each message under the name of whoever wrote it), and the new reply. What the agent then says goes whole to the one who answered.

For the judge, whether or not it was told that nobody will answer, a reply is whatever the user says next about the judge's reply: an answer to its questions, "I do not know", an objection to a ruling, a request for what it held back. Where their message asks for what the judge held back and answers none of its questions, pass it on as it is and add after it in the same message, marked as your own words, that nobody will answer those questions. Without that word from you the judge would hold the same things back again.

## The thirteen

| Skill | What it is for | Hand it | It returns | Needs a respondent |
|---|---|---|---|---|
| dia-skopos | Before any work, show what is being asked for and the goal it is for, and let the user choose which of the two is the request | The request in the user's words; the project or material it points to | A reply: what would be made, the goal it is for, what was found and what is assumed, what only the user can decide, and the choice. It does none of the work before the user approves | Yes: it stops for the user's word |
| dia-techne | Do a task for the goal it serves, as the field's best practitioners would, and put the output to an outside check | The request; the user's words on what it is for, their facts and limits; the files and data. `--aim=request` keeps to the thing asked for | The finished work, with the goal worked to, the ways compared, what was made or changed, the methods that ran and what the check showed | No |
| dia-emend | Review a draft once and return one revision that fixes what is confirmed and marks what is only suspected | The draft itself (text or file), the criteria, the draft's goal, any reference to check it against | The defects found and the one revision; a file is edited in place | No |
| dia-ratchet | Revise in rounds that move only on outside checks, so that the user knows which claims were checked | The target (text or file), the criteria, its goal, the user's own sources. `--max N` caps the rounds | The changes, what each round locked, why it stopped and what stays unverified. No judgment on the target | No |
| dia-regula | Write or review text a model follows (a prompt, instructions, a skill) against four rules | The text itself, and the old text where it was edited; the user's words on what it has to make a model do | The findings, each breach quoted with the rule it breaks; or the written or revised text with any change of meaning reported | No |
| dia-negative | Hold a claim, plan or text against the standard it states for itself | The target in its own words, the text itself and not an account of it; its stated purpose | The judgment first (open, or holding against the cases tested), the findings firm and conditional, what the claim does against what it says it is for, options and one recommendation | No |
| dia-reductio | Hold a position against its own commitments: what it has to rely on, and whether all of it can be true together | The position in its own words; what its holder said or promised earlier on the matter; the files it points to; what rests on it | The judgment first, the contradiction with the premises it needs, what came to the surface, and what each way out costs | No: it lists what it would have asked |
| dia-warrant | Hold a conclusion against the step that carries it: the warrant each step runs on, and whether it holds in this case | The argument in its own words (a conclusion with its reasons), the material it points to, what rests on the conclusion | The judgment first (how far the conclusion can be relied on), the step it turns on, the evidence, and what was at hand and not used | No: it lists what it would have asked |
| dia-conjecture | Hold a claim about every case against the cases that press it hardest, and repair the claim where one counts | The claim in its source's words, the records or code it covers, what rests on it | The judgment first (whether "every" stands), the deciding cases, and the repaired claim with what it no longer covers | No: it lists what it would have asked |
| dia-counterplan | Hold a plan against the plan its opposite assumptions give, on the same facts | The plan's text, its figures and files, the plan's goal, what the user has said that settles an assumption | The judgment first (which course to take and what would change it), each assumption with its contrary, and the counterplan | No: it lists what it would have asked |
| dia-adjudicate | Rule on reports about a target by the evidence, check the target's own claims, and judge what is left of its conclusion | The target, the reports whole, the sources both point to, the user's words on the goal of the ruling | The judgment first, a ruling on each point with its basis, what no report raised, and what has to change in the target | No: it writes what it would have asked into its course as conditions, or lists it |
| dia-elenchus | Examine the concept an idea stands on, through a definition, agreed premises, a contradiction and a revision, to bring out a fork in the respondent's own thinking | The idea in the respondent's words. To continue a dialogue: the exchange or the record so far, and the new answer | One question a message; at the end a record of the definitions, the agreed premises, the ideas born and what is still not known | Yes, a person or an agent. With none, it gives its first question only |
| dia-quaestio | Question an idea until its owner sees it clearly, then help them grow options and choose | The idea in its owner's words and what it is for. `stress` tests it harder; `quick` and `deep` set the length | One question a message; at the end a verdict and a record with the options and one next step | Yes |
