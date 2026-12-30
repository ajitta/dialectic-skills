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

1. **A skill is a function.** Each of the thirteen opens with its purpose and is written in the frame of `docs/authoring/frame.md`: what it is for, where to look that the engine does not look by itself, what the user gets and, where the skill judges, how an answer changes the judgment. It names no other dia skill, hands nothing over and reads no other skill's state. Given the same input, it does the same thing wherever it is called. "No hidden state" binds the writer, not the model: the text assumes nothing that exists in only one place, and the model uses every piece of context it has.
2. **Input is the source itself.** What each skill is handed is stated in the table of contracts, as sources: the target's own text, the user's own words, the files and data. A skill text says to read them only where its purpose turns on it (dia-adjudicate reads before it weighs the reports, dia-skopos before it says how it reads the request). No skill carries sentences that check whether its input is the original, because a skill can catch only a hole it can see, and the costly hole (a summary in place of the original) cannot be seen from inside. Holes are closed on the calling side, by `dia`.
3. **Written from the purpose.** A text is written from its skill's purpose at the level of judgment the engine has, not grown case by case. No text holds protection of files, data or accounts (one sentence of `dia` excepted, item 5); limits on sending or installing; paragraphs for a particular caller; or a skill starting agents or second runs of its own. What was taken out on these grounds stays out (`docs/authoring/frame.md`, "Not to be proposed again without new evidence"). A fault a run shows is changed at its cause in the design, or left and reported; it is never met with a sentence for its case.
4. **Invocation is the description's gate.** `disable-model-invocation` and `allow_implicit_invocation: false` are not used, because a session that no longer knows what a skill needs cannot hand a hidden skill to an agent. Every description says what the skill does, then gives the gate (§7.2).
5. **`dia` is the one skill that calls.** It holds the contract of each of the thirteen (what to hand it, what it returns, whether it needs someone who answers), the rules for a brief, and what it does with a target. It runs the one skill that fits, in the conversation, or in an agent where the user asks for one. Where the user names critics, or asks for independent ones or a panel, it runs one procedure instead, the panel: the critics the user names, or up to three, one for each kind of fault that would matter most in the target, in independent agents, then dia-adjudicate once in an agent of its own on the reports that come back. The user gets the judge's reply whole, then who looked for what, and the critics' reports on request. A critic that fails a second try is named as missing, to the judge and to the user, with the kind of fault nobody looked for, and the procedure finishes without it; with no target in hand, `dia` asks for it. An agent is told that nobody will answer only where that is so; what the user answers to the judge goes back to it in their words. The thirteen do not know `dia`. It is instructions only.
   - Until 9.0.0 the panel ran on every target. On twelve new requests, six of them with several files, two readers of different model families, not told which reply was which, chose the panel's reply over the one skill's in 5 of 24 readings; the points found were level (96 and 95 of 110), at about five times the time and the cost. In the five larger requests that held planned faults, each of the 15 critics found all of them by itself. Not measured: a target the session itself wrote, where the critics' independence could count for most.
   - "Unless the user asked for a change, their file stays as it is" is a protection, which item 3 keeps out of the texts. It stands on runs: without it, 2 of the 12 took dia-emend and edited a file whose owner had only asked to have it looked at. With it none of 24 runs edited such a file, and 9 of 9 edited where the user asked for a change; without it 4 of 24 did, all of them on the two requests that had first shown the fault. Six new requests did not show it. The exception is the owner's word (2026-12-29). The dia-emend that did this was replaced in 9.2.0; whether the sentence is still needed was not run.
   - A critic is told to do the work itself and start no agents, because in 2 of 14 runs one started agents of its own. With the sentence none of 12 panels did; 9.0.0 showed none in 12 either, so that the sentence removes the fault is not shown.
6. **Skills that hold a dialogue** (dia-skopos, dia-elenchus, dia-quaestio) take their respondent's answers as input, and the respondent may be a person or an agent. A dialogue is continued by calling the skill again with the record so far and the new answer.
7. **The contract in three places.** The table of contracts is written once, in `dia`; the plugin README carries the same table and the repository README carries it said to the reader ("you" for "the user"), and tests hold the three equal.
8. **What a reply holds.** The answer and the finished thing come first, in plain words, for a reader who has never heard of the method.
   - The six that examine a position or a text (dia-negative, dia-reductio, dia-warrant, dia-conjecture, dia-counterplan, dia-adjudicate) share one section: the reply opens with the answer to what was asked and what it means for what the user is about to do, and hands over the thing they need next, finished. Each names its own finished thing.
   - Nothing is held back behind questions. What is still open is written as a condition into the step or the sentence it affects, because a list of open points beside a thing is left behind when the thing is used. dia-emend differs: where only the user can decide it leaves a gap in the revision, and it names a doubt about the draft beside it.
   - What is written for the user to send, post or read out says no more than the material shows, because it leaves without the reply beside it. A shorter draft without this sentence lost it in runs, and it was put back.
   - The names of the method and an account of how the skill went about it stay out unless the user asks.
   - dia-techne and dia-ratchet give the work or the corrected text first, then what it rests on and what was checked, since that is what the user relies on; dia-emend gives a revision that can be used as it stands and keeps out of it what the changes rest on and what is only suspected, because the user would have to take that out before sending it; dia-regula what the text would make a model do wrong, the worst first, then the corrected text. dia-skopos sends one message without fixed headings that puts the choice to the user, and does no work before their word, which is its purpose. dia-elenchus and dia-quaestio ask one question a message; the record at their end keeps named items, because it is what the user takes away.
   - No text of the frame gives a one-reply answer fixed, labelled parts, holds a course until the user has replied, or lists checks to make before return. The first two went because of runs of the same request with and without the skill, read by models of two families that were not told which reply was which. Taken over all skills, they chose the reply without the skill more often, because the other took longer to read, reported its method and held back the finished thing; the points found were about level. The list of checks was not measured alone; it went with the parts it checked.
9. **A sentence earns its place.** It stays only where a run shows that the engine does not do the thing without it, or where the skill's purpose needs it. What the engine shows by itself was measured, by running the same request without the skill, and not guessed from reading a text. What the texts keep on these grounds, besides item 8:
   - dia-elenchus: the respondent does the defining, the agreeing and the revising, and the record gives no advice; an idea that rests on no undefined concept is not examined.
   - dia-skopos: two needs of the goal that pull against each other in the user's work are named, with what more of one costs the other.
   - dia-regula: what only the user knows gets a visible placeholder, never a value the model made up.
   - dia-emend: the files that lie beside a draft are read, also where the message does not mention them. On six requests with the draft in a file, the plain request read them in 3 runs and two shorter drafts of this text in 5 each, and a reply that had not read them passed a wrong draft; on six with the draft pasted and no file mentioned none of them did. The clause was written after that: with it the files were read in 12 of 12 of the same requests, and in 6 of 6 new ones with the draft in a file. And where only the user can decide, a gap is left: a draft without that clause made a dinner for "18, or 20" a firm 20 in 2 of 2.
   - A fact from memory is said to be from memory (the six, and dia-techne).
10. **A text is written in the engine's own words.** A method the engine knows is called by its name (the elenchus, Toulmin's warrant, Lakatos's lemma-incorporation) and not explained; the text says where to look and what this skill does differently. `docs/authoring/vocabulary.md` holds the words.
11. **What a rewrite had to show, and the one exception.** A new text ships where two readers of different model families, not told which reply was which, chose it over the released one and at least as often as the reply to the plain request, with about as many points found. In 9.0.0 two of thirteen missed the second half, the mended ones too.
   - dia-elenchus ships all the same, on the owner's word (2026-12-26): it was chosen over 8.2.0 in 23 of 32 readings, and it is behind the plain reply (10 of 32) mostly because that reply gives a verdict and finished wording at once, which the elenchus leaves to the respondent.
   - dia-emend kept its text of 8.2.0, on the owner's word, until 9.2.0. The four sentences it has now were chosen over that text in 22 of 24 readings and over the plain reply in 21 of 24, on twelve new requests written after the text; points found 77, 79 and 72 of 82.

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
