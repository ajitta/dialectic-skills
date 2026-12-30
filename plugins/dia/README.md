# Dialectic Skills (`dia`)

Thirteen reasoning-and-review skills, and `dia`, the one skill that calls them. Each skill is a set of written instructions the assistant follows when your message starts with the skill's name. Each is a function: it has one purpose, works from what it is handed and returns one thing, and it does not know the other skills.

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

## Starting a skill

Start a message with a skill's name: `dia-negative our company is flat, so anyone can speak up freely`. A request that only sounds like a skill starts none. `dia-skopos`, `dia-elenchus` and `dia-quaestio` ask and wait for your answer. The others work in one reply, in plain words: the answer to what you asked, or the finished work, comes first, with the thing you need next ready to use (the corrected text, the figure, the message to send); beside its revision, `dia-emend` says what each change rests on and what it only suspects. What is still open stands as a condition in the step or the sentence it affects, or is named as yours to confirm; it does not hold the rest back. The method is explained only when you ask.

`dia` is the skill that calls the others. Alone, it lists the thirteen skills, and for the rest of the conversation the table above and the rules for handing work to an agent hold: the agent gets the sources themselves and your own words, never a summary, and its report comes back whole. With a skill's name, or a request for work that one row describes, it runs that skill and says which. Give it a target (`dia docs/plan.md`, or `dia` and a pasted claim) and it runs the one skill that fits; unless you asked for a change, your file stays as it is and the corrections stand in the reply. Name critics, or ask for independent ones, in a session that supports independent agents, and it gives the target and relevant sources to the critics you name, or to up to three it chooses, each looking for a different kind of fault, and has `dia-adjudicate` rule on the reports that come back in an agent of its own. You get the judge's reply whole, and the critics' reports if you ask for them. If a critic returns none, the reply says which, and what kind of fault nobody looked for. What you answer goes back to the judge in your words, and its next reply comes to you whole.

## Tools and data

The skills and manifests are Markdown, YAML and JSON. The publisher does not separately receive or store conversations, attachments or records of plugin use. The host processes the inputs you provide. The skills use the tools and permissions available in your session to check a fact, a figure or a result, and report what could not be checked. `dia-techne` carries out your request with those tools.

## Install

On Claude Code:

```
/plugin marketplace add ajitta/dialectic-skills
/plugin install dia@dialectic-skills
```

Installation on the other surfaces and troubleshooting: https://github.com/ajitta/dialectic-skills

License: MIT
