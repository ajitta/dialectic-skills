# dialectic-skills: specification

What each skill does is defined by its `skills/<skill>/SKILL.md`, and the package by `tools/package.py` and `tests/`. Where this document disagrees with them, they hold and this document is corrected. The current state and what is open are in `docs/handoff.md`.

Owner: ajitta. Repository: `ajitta/dialectic-skills`.

## 1. Summary

`dialectic-skills` packages thirteen reasoning-and-review skills and `dia`, the one skill that calls them, as one plugin installed under the name `dia`. The shipped package contains instructions only: Markdown, YAML and JSON, and the two listing images of the OpenAI zip. Build and validation scripts exist only in the repository, for the developer.

## 2. Goals

- One plugin, `dia`, containing the skills named in §4.
- Each skill is a function (§3). The skills are written for claude-opus-5-6 at effort high, the owner's choice, and tried on it; the model's default is medium, so a user who sets nothing runs them at medium; a recorded run on another model is a lead and never a side of a comparison (`docs/authoring/runs.md`), and nothing is promised or disclaimed about one.
- The package installs on Claude Code, claude.ai (web, desktop, mobile), Codex and ChatGPT: the manifests, the marketplace, the OpenAI zip and `claude plugin validate --strict` hold. Every Claude surface installs from the marketplace; only ChatGPT takes a zip.
- The material the first skills were rebuilt from is kept in `upstream/` as read-only provenance and never shipped.

## 3. The design

1. **A skill is a function.** Each of the thirteen opens with its purpose and is written in one order: what it is for, what it works from, what it does, what it returns. It names no other dia skill, hands nothing over and reads no other skill's state. Given the same input, it does the same thing wherever it is called. "No hidden state" binds the writer, not the model: the text assumes nothing that exists in only one place, and the model uses every piece of context it has.
2. **Input is the source itself.** What a skill works from is stated as sources: the target's own text, the user's own words, the files and data. No skill carries sentences that check whether its input is the original, because a skill can catch only a hole it can see, and the costly hole (a summary in place of the original) cannot be seen from inside. Holes are closed on the calling side, by `dia`.
3. **Written from the purpose.** A text is written from its skill's purpose at the level of judgment the engine has, not grown case by case. No text holds protection of files, data or accounts; limits on sending or installing; paragraphs for a particular caller; or a skill starting agents or second runs of its own. What was taken out on these grounds stays out (`docs/authoring/frame.md`, "Not to be proposed again without new evidence"). Labelled parts and fixed forms are judged by `docs/authoring/frame.md`, conditions 7 and 9. A fault a run shows is changed at its cause in the design, or left and reported; it is never met with a sentence for its case.
4. **Invocation is the description's gate.** `disable-model-invocation` and `allow_implicit_invocation: false` are not used, because a session that no longer knows what a skill needs cannot hand a hidden skill to an agent. Every description says what the skill does, then gives the gate (§7.2).
5. **`dia` is the one skill that calls.** It holds the contract of each of the thirteen (what to hand it, what it returns, whether it needs someone who answers), the rules for handing work to an agent, and one procedure: the critics the user names, or three chosen by where the target could be wrong, in independent agents, then dia-adjudicate once in an agent of its own on the reports that come back. A critic that fails a second try is named as missing, to the judge and to the user, and the procedure finishes without it; with no target in hand, `dia` asks for it. Where the user can reply, the judge's respondent is the user: the judge is not told that nobody will answer, and what the user says to its reply goes to it whole. (Told that nobody will answer, the judge holds nothing back from a user who could have answered.) The thirteen do not know `dia`. It is instructions only.
6. **Skills that hold a dialogue** (dia-skopos, dia-elenchus, dia-quaestio) take their respondent's answers as input, and the respondent may be a person or an agent. A dialogue is continued by calling the skill again with the record so far and the new answer.
7. **The contract in three places, and the order of a reply.** The table of contracts is written once, in `dia`; the plugin README carries the same table and the repository README carries it said to the reader ("you" for "the user"), and tests hold the three equal. Several skills give the parts of their reply in a stated order. The five that judge and then ask the user (dia-reductio, dia-warrant, dia-conjecture, dia-counterplan, dia-adjudicate) open with the judgment, then what it rests on, then the questions, and end with the course and the thing made, because that order is what holds the course back behind the questions. dia-negative gives its judgment before what it rests on; dia-emend the defects before the revision and a closing line after it; dia-skopos its five parts; dia-techne the goal and the finished work before the rest. dia-ratchet gives its interpretation, the changes, the account of the rounds and one closing line; dia-regula its findings most severe first; the records of dia-elenchus and dia-quaestio open with one line and then hold their named parts.
8. **What runs showed is kept.** A text written from the purpose alone loses behaviour that runs put into the text it replaces, so each such behaviour is carried or its dropping named (`docs/authoring/frame.md`). What the texts carry from runs, with the reason:
   - dia-elenchus keeps its stance, its six steps and its patterns reference.
   - The five skills that judge and then ask the user say at once what the evidence in hand settles. Where they put questions to the user, they hold back a way out, a course and the text to act on until the user has replied, because what is handed over beside open questions gets used before the answers come. With no question put nothing is held, and an agent told that nobody will answer gets everything at once.
   - The condition that releases a thing is worded by `docs/authoring/frame.md`, conditions 2 and 8: four of the five write "when there is nothing only the user can answer", and dia-warrant, whose questions are everything open that a person could answer, writes "when nothing is open that a person could answer". Each adds two more: it was told that nobody will answer, and the user has replied.
   - What they hand over while a question is still open carries that question as a condition, written into the step of the course or the sentence of the made thing that depends on its answer. A list of open questions beside the thing is left behind when the thing is used.
   - dia-skopos looks for two needs of the goal that pull against each other in the user's work, and puts the pair, with its cost, to the user.
   - A question is glossed with what its answer settles, not with what it decides: under that word, replies carried courses by case beneath the questions.
   - dia-warrant alone names a second place for an open point, a text to act on that puts it to whoever holds the answer. What is open goes to the user first, and that text is written only once the user has replied or where nobody will answer, since a first reply that asks the user nothing has nothing to hold.
9. **A text is written in the engine's own words:** the method whole, in the wording the engine acts on most surely, in the frame of `docs/authoring/frame.md`.

Names and forms:

- A skill name must not be a word of ordinary requests, because a message's first word starts a skill.
- The plugin name `dia`, the repository name and the `dia-` prefix stay: a rename breaks every install and invocation.
- Every description keeps the full gate sentence; a shorter gate lets a request that only sounds like a skill load it.
- `short_description` in `agents/openai.yaml` is shown in a UI and not to the model, and each sample prompt in the OpenAI listing starts with a skill's name.
- The READMEs, the site, the manifests and the plugin README name no retired way to start a skill, because a removed form shown still teaches it.

## 4. Names and identifiers

| Item | Value |
|---|---|
| Repository | `ajitta/dialectic-skills` |
| Marketplace name (`.claude-plugin/marketplace.json`) | `dialectic-skills` |
| Plugin `name` (namespace prefix) | `dia` |
| Plugin `displayName` | `Dialectic Skills` |
| Upload zip | `releases/dialectic-skills-openai.zip` (ChatGPT) |
| Claude Code install | `/plugin marketplace add ajitta/dialectic-skills`, then `/plugin install dia@dialectic-skills` |

The plugin `name` is the only field that sets the namespace, so the marketplace entry uses `dia` as well.

Skills: `dia`, and the thirteen `dia-skopos`, `dia-techne`, `dia-emend`, `dia-ratchet`, `dia-regula`, `dia-negative`, `dia-reductio`, `dia-warrant`, `dia-conjecture`, `dia-counterplan`, `dia-adjudicate`, `dia-elenchus`, `dia-quaestio`.

- Each name is kebab-case and matches its folder name.
- Each of the thirteen starts with `dia-`, and none is a prefix of another, because a skill starts on the first word of a message. `dia` is a first word of its own.
- A skill is selected as `/dia:<name>` on claude.ai, Claude desktop and Claude Code, `$dia:<name>` on Codex and `@<name>` on ChatGPT, or by a message that starts with its name.

## 5. Skills

What each skill does is in its `skills/<skill>/SKILL.md` and that skill's `references/`. They are the only description of its behaviour. By kind: dia-skopos, dia-techne, dia-emend, dia-ratchet and dia-regula do work; dia-elenchus and dia-quaestio question an idea in a dialogue; dia-reductio, dia-negative, dia-warrant, dia-conjecture, dia-counterplan and dia-adjudicate examine a position or a text; `dia` calls them. How a skill is judged is in `docs/authoring/judging.md`.

## 6. Language

- `SKILL.md`, `agents/openai.yaml`, the manifests (the marketplace file among them), the listing images and every file under `references/` but `references/ko/` contain no Hangul. `tools/package.py` enforces this.
- Hangul is allowed only under `skills/<skill>/references/ko/`, for context specific to Korea (statutes, institutions), never for translations; such a file starts with the lines `Scope:`, `Source:`, `As of:` and `Use when:`, and its `SKILL.md` names it. No skill ships one now.
- Descriptions carry no Hangul: a request in Korean reaches a skill by its name as the first word.
- `README.ko.md` translates `README.md`; command blocks stay identical.

## 7. Package format

### 7.1 What is shipped

The shipped package (`plugins/dia/` and the OpenAI zip in `releases/`) contains only:

- `.claude-plugin/plugin.json`, or in the OpenAI zip `.codex-plugin/plugin.json`;
- `README.md`, generated from `packaging/plugin-README.md`;
- `skills/<skill>/SKILL.md`, `skills/<skill>/references/*.md` (and `references/ko/*.md`, §6) and `skills/<skill>/agents/openai.yaml`;
- in the OpenAI zip only, the listing images `assets/icon.svg` and `assets/logo.svg`.

It contains no `scripts/`, `bin/`, `hooks/` or monitors, no `.mcp.json` or `.lsp.json`, and no executable or non-text file. claude.ai does not install a plugin that has a top-level `bin/` directory.

### 7.2 Frontmatter

- Allowed keys: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. An upload to claude.ai fails on keys only Claude Code knows.
- `name` matches the folder name. `description` is at most 1024 characters: what the skill does (one sentence for each of the thirteen; `dia`'s also says what it does alone and what it does with a target), then the gate, "Use only when the message starts with <name>, or when the skill is invoked by name; a request that only sounds like this is not an invocation." The gate of `dia` is the first word `dia` on its own.
- `metadata` holds `version` and nothing else. `license: MIT`.
- A body is at most 200 lines; longer material goes in `references/`.

### 7.3 `agents/openai.yaml`

One per skill: `interface.display_name`, `interface.short_description` (25 to 64 characters), `interface.default_prompt` starting `Use $dia:<name> `, and `policy.allow_implicit_invocation: true` for every skill (§3, item 4).

### 7.4 Manifests

- `plugin-manifest.json` is the source of `.claude-plugin/plugin.json`: `name: dia`, `displayName: Dialectic Skills`, `version`, `description`, `author`, `license`, `homepage`, `repository`, `keywords`, and no `skills` key.
- The OpenAI manifest exists only in `releases/dialectic-skills-openai.zip`, generated from `plugin-manifest.json` and `packaging/openai/interface.json`.
- `.claude-plugin/marketplace.json` lists one plugin: `dia` with source `./plugins/dia`. Its `renames` map sets a retired companion plugin (`dia-panel`) to `null`, and `forceRemoveDeletedPlugins` is true, which is how a marketplace takes a removed plugin off its users' machines ([Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace)).

### 7.5 Source folders stay plain skills

`skills/<skill>/` contains no `.claude-plugin/`, `.codex-plugin/`, `skills/` or `bin/`. A manifest inside a skill folder makes Codex register it under a doubled name and makes Claude Code load it as a plugin of its own.

### 7.6 How each surface updates

As the owner observed them.

- A marketplace install updates when the plugin version on `main` changes and the surface refreshes its copy of the marketplace. A running session keeps its version.
- Web installs are saved to the account and reach its web and mobile apps: claude.ai (Add marketplace; no zip is needed; Claude desktop and the mobile app add the repository the same way) and chatgpt.com (a zip upload only, which also reaches ChatGPT mobile). Desktop installs stay on that computer: Claude desktop (Customize › Plugins) and Codex in the ChatGPT desktop app.
- An uploaded zip (chatgpt.com) does not update: upload it again on each release. claude.ai with Add marketplace updates on Check for updates, or by itself with Sync automatically on.
- Claude mobile: the `/` menu lists no plugin skills, but a message that starts with a skill's name starts it.

## 8. Repository layout

```
dialectic-skills/
├── skills/                          source: the plain skills
│   └── <skill>/
│       ├── SKILL.md
│       ├── references/*.md          optional
│       └── agents/openai.yaml
├── plugin-manifest.json             source for the plugin manifests
├── packaging/                       source: plugin README, OpenAI listing fields and images
├── .claude-plugin/marketplace.json  marketplace "dialectic-skills" -> ./plugins/dia
├── plugins/dia/                     generated, shipped (committed)
├── releases/                        generated, shipped (committed): the OpenAI zip
├── tools/package.py, tools/evals/, tests/  developer-only
├── upstream/                        read-only provenance, never shipped
├── docs/                            this specification, the handoff, authoring/ (how a skill text is written, judged and run), the site's design notes; never shipped
├── site/                            project page (GitHub Pages)
├── .github/workflows/               check.yml (CI), pages.yml (publishes site/), release.yml (a tag attaches the zip)
├── AGENTS.md, CLAUDE.md             guidance for coding agents
├── README.md, README.ko.md
└── LICENSE
```

## 9. Verification

`python tools/package.py --check`, `python -m unittest discover -s tests -v`, `claude plugin validate --strict plugins/dia` and `claude plugin validate --strict .` (the marketplace) pass before a release; CI runs all four, with the Claude Code CLI pinned in `check.yml` and raised on purpose. Together they check:

- the frontmatter keys, the name and the description length (§7.2), that `metadata` holds the version only, and that every skill allows implicit invocation, has a display name and starts its prompt with its own name (§7.3);
- that the skills are the fourteen of §4, that none of the thirteen names is a prefix of another (§4), and that every `dia-` name a shipped file or the marketplace file mentions is a skill, or a retired name under the marketplace's `renames`;
- that only `dia` names another skill, that none of the thirteen names `dia`, and that no `SKILL.md` names a product on the tests' list;
- the Hangul boundary (§6), that the package holds only the paths of §7.1 and none of its forbidden files, the manifest's fields (§7.4), and that nothing under `tools/` or `tests/` is shipped;
- that `plugins/dia/` and the OpenAI zip match the source byte for byte, and `releases/` holds nothing else (the zip is reproducible: fixed timestamps and modes, LF line endings, stored entries);
- that, against `git merge-base HEAD origin/main` (or `HEAD^1` on `main`), changed shipped sources (`skills/`, `packaging/`, `plugin-manifest.json`) come with a higher plugin `version`, because Claude Code updates an installed plugin only when its version changes, and each changed skill with a higher `metadata.version`; without git or `origin/main` this check is skipped with a notice;
- that every description carries its gate, that the table of contracts in `dia` and in the plugin README are one table and the repository README's is the same table said to the reader, and that `README.ko.md` keeps `README.md`'s structure;
- that the READMEs, the site and the manifests name no retired form;
- that each SHA-256 in `upstream/README.md` holds, and that no file of the eval suite is tracked outside `tests/fixtures/evals/`.

Rules for runs are in `docs/authoring/runs.md`.

## 10. Sources

- Claude Code, plugin manifest reference: https://code.claude.com/docs/en/plugins-reference
- Claude Help, skills (zip upload, the code-execution requirement): https://support.claude.com/en/articles/12512180
- OpenAI, build plugins: https://developers.openai.com/plugins/build/plugins
- ChatGPT and Codex, build skills: https://learn.chatgpt.com/docs/build-skills
