# Dialectic Skills (`dia`)

**English** | [한국어](README.ko.md)

Website: [ajitta.github.io/dialectic-skills](https://ajitta.github.io/dialectic-skills/)

Thirteen reasoning-and-review skills in one plugin, and `dia`, the one skill that calls them. Each skill is a function: it has one purpose, works from what it is handed, and returns one thing. None of the thirteen knows the others. The package is instructions only: Markdown, YAML and JSON, and two listing images in the ChatGPT zip. A skill starts only when you call it by name: as the first word of your message, or selected the way your app selects a skill.

| Skill | What it is for | Hand it | It returns | Needs a respondent |
|---|---|---|---|---|
| `dia-skopos` | Before any work, show what is being asked for and the goal it is for, and let you choose which of the two is the request | The request in your words; the project or material it points to | One short message: what would be made, what it is for, the few questions that would change it, and the choice. After your go-ahead, the work | Yes: it waits for your word |
| `dia-techne` | Do a task for the goal it serves, as the field's best practitioners would, and put the output to an outside check | The request; your words on what it is for, your facts and limits; the files and data. `--aim=request` keeps to the thing asked for | The finished work, then the goal it was done for, why this way, and what was checked | No |
| `dia-emend` | Review a draft once and return one revision that fixes what is confirmed, with what is only suspected named beside it | The draft itself (text or file), the criteria, the draft's goal, any reference to check it against | The one revision, what each change rests on, and what is only suspected | No |
| `dia-ratchet` | Revise in rounds that move only on outside checks, so that you know which claims were checked | The target (text or file), the criteria, its goal, your own sources. `--max N` caps the rounds | The corrected target, each change with its source, what was checked and found right, and what could not be settled | No |
| `dia-regula` | Write or review text a model follows (a prompt, instructions, a skill), so that the model does what its author means | The text itself, and the old text where it was edited; your words on what it has to make a model do | What the text would make a model do wrong, with the words that cause it, and the corrected text | No |
| `dia-negative` | Hold a claim, plan or text against the standard it states for itself | The target in its own words, the text itself and not an account of it; its stated purpose | Whether it does what it says, the case in which it does not, and the wording or the change that would make it true | No |
| `dia-reductio` | Hold a position against its own commitments: what it has to rely on, and whether all of it can be true together | The position in its own words; what its holder said or promised earlier on the matter; the files it points to; what rests on it | Whether it holds together, the statements that cannot all be true, what each way out costs, and the one it would take | No |
| `dia-warrant` | Hold a conclusion against the step that carries it: the warrant each step runs on, and whether it holds in this case | The argument in its own words (a conclusion with its reasons), the material it points to, what rests on the conclusion | How far the conclusion can be relied on, the step it turns on, and what to do or send in its place | No |
| `dia-conjecture` | Hold a claim about every case against the cases that press it hardest, and repair the claim where one counts | The claim in its source's words, the records or code it covers, what rests on it | Whether "every" stands, the cases that decide it, the claim as it can be made, and what that changes | No |
| `dia-counterplan` | Hold a plan against the plan its opposite assumptions give, on the same facts | The plan's text, its figures and files, the plan's goal, what you have said that settles an assumption | The course it would take, the plan and the counterplan side by side, and what would change the choice | No |
| `dia-adjudicate` | Rule on reports about a target by the evidence, check the target's own claims, and judge what is left of its conclusion | The target, the reports whole, the sources both point to, your words on the goal of the ruling | What is left of the conclusion, a ruling on each point with what decides it, what no report raised, and the target as it should now stand | No |
| `dia-elenchus` | Examine the concept an idea stands on, through a definition, agreed premises, a contradiction and a revision, to bring out a fork in the respondent's own thinking | The idea in the respondent's words. To continue a dialogue: the exchange or the record so far, and the new answer | One question a message; at the end a record of the definitions, the statements that could not both stand and what is still not known | Yes, a person or an agent. With none, it gives its first question only |
| `dia-quaestio` | Question an idea until its owner sees it clearly, then help them grow options and choose | The idea in its owner's words and what it is for. `stress` tests it harder; `quick` and `deep` set the length | One question a message; at the end a record with the riskiest assumption, what can be decided now and one next step | Yes |

## Contents

- [Install](#install)
- [Starting a skill](#starting-a-skill)
- [`dia`: the skill that fits, or a panel](#dia-the-skill-that-fits-or-a-panel)
- [Handing a skill to an agent](#handing-a-skill-to-an-agent)
- [Troubleshooting](#troubleshooting)
- [Repository layout](#repository-layout)
- [Develop](#develop)
- [License](#license)

## Install

Where you install decides where dia shows up. An install made on the web (claude.ai, chatgpt.com) is saved to your account and appears on the web and in the mobile app. An install made in a desktop app stays on that computer.

### Claude Code

```
/plugin marketplace add ajitta/dialectic-skills
/plugin install dia@dialectic-skills
```

- Update: `/plugin marketplace update dialectic-skills`, then update the plugin (or turn on auto-update for the marketplace).
- Uninstall: `/plugin uninstall dia@dialectic-skills`.
- A plugin you added on claude.ai also syncs into Claude Code when you sign in with the same account. Do not install it a second time from the command line.

### claude.ai web, Claude desktop and mobile

1. Settings › Capabilities: turn on **Code execution and file creation**. Skills need it.
2. Customize › Plugins › Add › Add marketplace, and enter `ajitta/dialectic-skills`.
3. In Customize › Plugins, open Discover, select `dia` (Dialectic Skills), and select Add.
4. Type `/dia` in the message box. Fourteen entries should appear: the thirteen skills and `dia:dia`.

Every Claude app adds the repository `ajitta/dialectic-skills` the same way, and none needs a zip. Claude desktop installs on that computer only. In the mobile app, add it there too, or let an install made on claude.ai reach it through your account. Its `/` menu does not list plugin skills, so start the message with the skill's name.

To update, select Check for updates in Customize › Plugins, or turn on Sync automatically there.

### Codex and ChatGPT

```
codex plugin marketplace add ajitta/dialectic-skills
codex plugin add dia@dialectic-skills
```

For ChatGPT on the web and mobile, upload [`dialectic-skills-openai.zip`](https://github.com/ajitta/dialectic-skills/releases/latest/download/dialectic-skills-openai.zip) from the latest release on chatgpt.com. In the ChatGPT desktop app, add the marketplace `ajitta/dialectic-skills` and install `dia` from its plugin list; that install stays on the computer.

An uploaded zip does not update itself: upload the new one after each release. An install made through the marketplace updates through it.

## Starting a skill

Start the message with the skill's name: `dia-reductio Remote work always raises productivity.` A message that only asks for a skill's method in words ("use proof by contradiction on ...") starts no skill.

A skill can also be selected the way each surface selects one:

| Surface | Syntax | Example |
|---|---|---|
| claude.ai, Claude desktop, Claude Code | `/dia:dia-<x>` | `/dia:dia-reductio` |
| Codex | `$dia:dia-<x>` followed by a space | `$dia:dia-skopos write a backup script` |
| ChatGPT | `@` then pick the skill | `@dia-negative` |

What follows the name is what the skill works from: the claim, the plan, the draft, a path to a file, your words on what it is for. The table at the top says what each skill needs. A few skills read an option from the request:

- `--aim=request` (`dia-techne`): keep to the thing asked for instead of working for the goal behind it.
- `--max N` (`dia-ratchet`): the most rounds. Without it, the rounds go on until one finds nothing more that a source can settle.
- `stress`, `quick`, `deep` (`dia-quaestio`): test the idea harder, or set the length of the dialogue.

`dia-skopos`, `dia-elenchus` and `dia-quaestio` hold a dialogue: they ask and wait for your answer. The other ten work in one reply, in plain words (`dia-ratchet` first asks which text when your message gives only a topic).

- **The answer and the finished thing come first.** `dia-negative`, `dia-reductio`, `dia-warrant`, `dia-conjecture`, `dia-counterplan` and `dia-adjudicate` open with the answer to what you asked and what it means for what you are about to do, and hand over what you need next: the corrected wording, the figure, the message to send. `dia-techne` and `dia-ratchet` give the finished work or the corrected text first; `dia-emend` gives a revision you can use as it stands, with a visible gap where only you can decide, and beside it what each change rests on and what it only suspects; `dia-regula` says what the text would make a model do wrong, then gives the corrected text.
- **What is still open does not hold the rest back.** It stands as a condition in the step or the sentence it affects ("if she has paid since, leave her out"), as a marked placeholder in a text a model will follow, or by name as something for you to confirm. The reply does not end on a list of questions.
- **The method is explained only when you ask.** What a change rests on stays in the reply of `dia-techne`, `dia-emend` and `dia-ratchet`, and what was checked in that of `dia-techne` and `dia-ratchet`, because you rely on it.

## `dia`: the skill that fits, or a panel

`dia` is the skill that calls the others.

- **`dia` alone** lists the thirteen skills in a line each. For the rest of the conversation, the table above and the rules for handing work to an agent hold.
- **`dia` with a skill's name, or with a request for work that one skill's row describes,** runs that skill and says in a line which and why.
- **`dia` with a target** (`dia docs/plan.md`, or `dia` and a pasted claim) runs the one skill that fits what you want to know of the target and the fault that would matter most in it, and says in a line which and why. Unless you asked for a change, your file stays as it is and the corrections stand in the reply.
- **`dia` with a target and critics you name, or with a request for independent critics** (`dia docs/plan.md with dia-counterplan, dia-warrant and a security reviewer`), has the target criticised by independent agents and their reports judged by a separate one. The session gathers the target, the sources it points to and everything you said about it; takes the critics you name or, where you name none, picks up to three, one for each kind of fault that would matter most in this target (a dia skill where one fits, or an agent briefed for the occasion); starts them apart from each other; then hands the target, the sources, your words and the reports that came back, whole, to `dia-adjudicate` in its own agent. You get the judge's reply whole, and after it a line or two on who looked for what; the critics' reports are there if you ask for them. What you answer goes back to the judge in your words, and its next reply comes to you whole.

Ask for a panel where you want critics who saw neither each other's work nor your conversation, and a judge who wrote none of the criticism. On twelve requests it took about five times the time and the cost of one skill and found about as much. If you name critics and nothing in the conversation gives a target, `dia` asks for it. Where agents cannot be started, it says so and gives the criticism as its own: criticisms made inside one conversation are not independent of each other. Where a critic returns no report even on a second try, the judge rules on the reports that came back, and the reply says which critic is missing and what kind of fault nobody looked for.

## Handing a skill to an agent

An agent sees nothing of your conversation. What it is not handed it fills with a guess, and the guess comes back looking like a finding. `dia` holds these rules, and they are worth following by hand as well:

- Hand the agent the sources themselves (the target as a path or its whole text, the files it rests on), never a summary.
- What only the conversation holds goes in verbatim and marked as whose it is: what the target is for, a fact you stated, a limit you set. Nothing goes under your name that you did not write.
- Give it none of the session's own view of the target.
- Begin its brief with the skill's name alone on the first line, and ask for the skill's whole reply as its last message.
- Tell it that nobody will answer its questions when nobody will. Where someone will answer (a skill that holds a dialogue, or the judge of a `dia` run when you can reply), it is not told that: each reply is passed to it in the words it was given, and what it says next comes back whole.
- Pass its report on whole.

## Troubleshooting

- **A skill did not start.** A request in plain words starts no dia skill. Start the message with the skill's full name.
- **`dia` followed by a text did something unexpected.** `dia` with a target runs the one skill it finds fitting. To choose the skill, start the message with that skill's name; to have the target criticised by several agents and judged by another, ask for independent critics.
- **A message that began with `dia` was answered without the skill.** A Korean title right after `dia` (teacher, coach) can make the word read as a person's name. Write the request first and the rest after it, or select the skill itself: `/dia:dia` on Claude.
- **`Repository not found` when adding the marketplace.** Check the spelling: `ajitta/dialectic-skills`.
- **Every skill appears twice.** The plugin is installed through two routes (an upload and a marketplace, for example). Remove one.
- **dia works on one device but not on another.** Desktop installs stay on that computer; web installs are saved to your account and reach the mobile app.
- **Skills section missing or greyed out on claude.ai.** Turn on Settings › Capabilities › Code execution and file creation.

## Repository layout

```
skills/<skill>/                 source: plain skills (SKILL.md, references/, agents/openai.yaml)
plugin-manifest.json            source for the plugin manifests (Claude's, and the one in the OpenAI zip)
packaging/plugin-README.md      source for plugins/dia/README.md
packaging/openai/               OpenAI directory listing fields and images
.claude-plugin/marketplace.json marketplace "dialectic-skills" -> ./plugins/dia
plugins/dia/                    generated, shipped
releases/dialectic-skills-openai.zip
                                generated, OpenAI directory upload
tools/package.py                validate and build (developer-only)
tools/evals/                    run, grade and report trials of the eval suite (developer-only)
tests/                          developer-only
upstream/                       material the seven original skills were rebuilt from; never shipped
docs/spec.md                    the package rules
docs/handoff.md                 the current state and what is open
docs/authoring/                 how a skill text is written, judged and tried
docs/site/                      the project page's design records
site/                           the project page (GitHub Pages); never shipped
```

## Develop

```bash
python tools/package.py            # validate, write plugins/dia/ and the OpenAI zip
python tools/package.py --check    # validate; fail if the committed output lags the source or a version was not bumped
python -m unittest discover -s tests -v
claude plugin validate --strict plugins/dia
claude plugin validate --strict .   # the marketplace
```

Edit `skills/`, never the generated output. Any change to a shipped file needs a higher `version` in `plugin-manifest.json`, and a changed skill a higher `metadata.version`. When this README changes, update `README.ko.md` in the same commit; a test checks that it keeps the same structure.

## License

MIT
