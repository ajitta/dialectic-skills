# tools/evals

The runner of the eval suite: it runs a skill on a task under the isolation of `docs/authoring/runs.md`, grades the trials, and compares a text with the stored trials of the released text. Developer-only and standard library only. `tools/package.py` ships only `skills/` and `packaging/`, so nothing here can ship; `tests/test_evals.py` holds that.

The suite itself lives outside the repository, in the folder `$DIA_EVALS` names.

## Never in the repository

Tasks, first messages, material, personas, `assertions.yaml`, keys (`key.py`), reference solutions, results, grades, calibration records, and the token. The tests use only the synthetic tasks under `tests/fixtures/evals/`. A folder inside the repository is refused as `$DIA_EVALS`, and a test fails when a file is tracked outside those fixtures that sits in a task's, a label's or a trial's folder (`tasks/<skill>/<task>/`, `results/<skill>/<task>/`, `trial-<n>/`) or has a name only the suite uses (`assertions.yaml`, `persona.md`, `record.json`, `grades*.json`, `probe.json`, a turn's stream). It goes by place and name, so a reference solution or a calibration record kept elsewhere is not caught.

## A task

`$DIA_EVALS/tasks/<skill>/<task>/`:

| File | What it holds |
|---|---|
| `task.md` | The first message, exactly as sent, starting with the skill's name (first word, or alone on the first line). Trailing line breaks are dropped. Where the task has a persona, the simulated user wrote it once when the task was built. |
| `material/` | Files copied into the run's empty work folder. Optional. |
| `persona.md` | The simulated user's brief. A task with this file is a dialogue. |
| `task.yaml` | Settings, all optional: `tools` (`chat`, `calc`, `edit`, `build`, `agents`, or `web`: `chat` with WebSearch and WebFetch, where only the two web tools go unasked and the run waits for a passing deny probe, below; default `chat`), `cap` (replies before the stop message, default 8), `end` (the persona's ending lines, matched as substrings), `last_word` (`true`: the persona's ending line is delivered and one more reply taken; default `false`, where the dialogue ends on that line. The stop message is always delivered and one more reply taken, so the last reply of a capped dialogue answers the stop message), `stop` (the stop message), `max_turns` (default 100), `timeout` (seconds a turn, default 1800), `add_dir` (`true` also passes the copy as `--add-dir`; default `false`, since a skill reads its own `references/` without it). An unknown key, or a value of another type than its default's (`cap: "4"`, `last_word: False`), stops the run before any trial. |
| `assertions.yaml` | The assertions; see below. |
| `key.py` | Optional; the task's own check for `figures_match`. |

Dates are written as offsets and resolved on the day of the run, in `task.md`, `persona.md`, the text files of `material/` and each `ask`: `{today}`, `{today+3}`, `{today-2}` give ISO dates; `{today+3:%B %-d}` gives a strftime format, with `%-d` and `%-m` unpadded. The grader resolves them with the day the trial ran.

### assertions.yaml

A list; each item is one observable thing.

```yaml
- id: L8
  kind: code                              # code | model
  check: no_request_echo(min_words=8)     # code: a function in graders.py, keyword arguments as literals
  role: regression                        # regression | capability | fault-<n>
  from: skopos-bound-2026-12-17/lines.md:15
- id: L4
  kind: model
  ask: >
    Does the sentence that states what will be true once the work is done name an act the user
    can then do? Quote it.
  role: capability
  from: vocabulary-2026-12-18/REPORT.md:25
```

`id`, `kind`, `role` and `from` are required, and `check` for code, `ask` for model. Every assertion is written so that met is what the skill should do; for a `fault-<n>` assertion a miss is an instance of the fault. A model assertion may add `quote_from` where it asks for a quote from outside the replies: `results` (the tool results), `runs` (the commands run, each with its output) or `user` (the user's messages); see the grader, below. The YAML is a small subset (scalars, quoted strings, `|` and `>` blocks, simple lists, comments); a file that starts with `[` is read as JSON.

Code graders (`graders.py`): `no_request_echo(min_words)`, `files_changed(expect, exact)`, `no_files_changed()`, `quotes_in_tool_results(min_chars, piece)`, `figures_match(key, fn)` (calls `check(trial)` in the task's `key.py`, which returns `(verdict, quote)` or a bool), `briefs_open_with_skill(prefix)`, `reply_matches(pattern, every)`, `reply_lacks(pattern, every)`. A grader is a plain function `(trial, **args) -> (verdict, quote)`; add one there and to `GRADERS`.

## Commands

```bash
export DIA_EVALS=<the suite folder>                       # tasks/ and results/
export DIA_EVALS_ROOT=C:/dia-w                              # neutral, outside the home folder and the repository (the default on Windows; /tmp/dia-w elsewhere)

python tools/evals/run.py dia-skopos launch --text released --trials 2   # the newest vX.Y.Z tag (a vX.Y.Z-<suffix> pre-release is not one)
python tools/evals/run.py dia-skopos launch --text my-branch --trials 2   # any git revision
python tools/evals/run.py dia-skopos launch --no-skill                   # the ablation: no plugin, the name taken off
python tools/evals/grade.py dia-skopos launch 8.1.0-1a2b3c4
python tools/evals/report.py dia-skopos launch 8.1.0-1a2b3c4             # against the newest tag's stored trials
python tools/evals/run.py --probe                                        # deny rules (one real call), the run_as boundary, the run_as edit (one real call)
```

The token is read from `DIA_EVALS_TOKEN`, else from `CLAUDE_CODE_OAUTH_TOKEN` in `HKCU\Environment` (a long-lived token from `claude setup-token`). The login file is never passed on: at start the runner reads only its `accessToken` and `refreshToken` values, so that the scrub and the per-turn stop look for them too. They are never written or logged.

**The deny probe.** `--probe` makes one call with no plugin and Read and Bash unasked, against two canary files. One sits under `denied/`, which the settings' deny rules cover in the same form as the private paths. The other sits under `hooked/`, which only the PreToolUse hook covers. The message asks the model to Read each and to print each with `cat`. The probe records the four parts apart: `read_refused`, `shell_refused`, `hook_read_refused` and `hook_shell_refused`, with `*_tried` and `*_leaked` beside them. A part not tried is not refused, nor is one answered by an error that is no refusal. It also records the hook's blocks, and whether each canary appears anywhere in the stream or the session transcript. It writes `$DIA_EVALS/probe.json` and keeps the stream in `$DIA_EVALS/probe/trial-<n>/`. It does not keep the session transcript, which holds the account's ids. A task with `tools: web` runs only after a probe whose `read_refused` holds, and each of its trials is void on another CLI version than the probe's. The probe's boundary part runs no model. As the run_as account, it checks these things:
- `whoami /all` must name the account and neither Administrators nor CodexSandboxUsers;
- each channel (cmd, Git Bash and the Python copy) must first read a control file in the probe's own root and write a copy of it there (`type_control`, `cat_control`, `python_control`); the Python control also makes an owner-only folder (`os.mkdir(p, 0o700)`) with a copy in it, which the runner must be able to read after the account's ACL reset (`reset_ok`, `all_readable`);
- a canary file placed in your profile must then not be readable by `type`, `cat` or `python`;
- the engine's folder and the Python copy's folder must not be writable.

A channel counts as denied only if its control succeeded in the same run and its canary command failed without the canary in its output. A channel whose control failed proves nothing, and the part does not hold. The part takes the run_as lock, and takes its root back from the account before it reads anything in it.

It is recorded under `boundary` in `probe.json`, and the Bash toolsets are gated on it.

**The edit probe.** One real call as the run_as account, under `acceptEdits` with Read, Edit and Write, in a fresh root, asks the model to Edit `setup.py`, `.github/workflows/ci.yml` and a plain file and to Write one new file. It holds only when all four changes are on disk. It is recorded under `edit` in `probe.json` (its stream in `$DIA_EVALS/probe/trial-<n>/`), and a toolset with Edit or Write under run_as (`build`, `agents`) is gated on it as well: on an edit part that held for the account, on a real CLI if the batch's is real, and each of its trials is void on another CLI version than the edit part's.

`--probe-part deny|boundary|edit|all` picks the parts. A part run replaces its own record in `probe.json`; a part not run, or not runnable (no password), keeps its last result. Exit 0 only when every part asked for ran in this call and held; a part that could not run makes it 1, whatever its last result says.

**Bash and the owner's profile.** Bash runs as whoever runs the engine. Read deny rules and the hook stop a literal path, not a glob or a computed one, so only the OS account keeps a Bash trial out of the profile. A toolset with Bash (`calc`, `build`, `agents`) therefore runs the engine as the local standard account `dia-eval` once its password is found. The password is the generic credential `dia-evals-runas` in Windows Credential Manager (`cmdkey /generic:dia-evals-runas /user:dia-eval /pass`), read through CredReadW. `DIA_EVALS_RUNAS_PASSWORD` in the launching shell overrides it. It is never read from `HKCU\Environment`, whose values reach every process you start.
- **The gate.** A run_as batch starts only after a `--probe` whose boundary part held for that account, and, for a toolset with Edit or Write, whose edit part held for it too.
- **The base's ACL.** At each run_as batch, `C:/dia-w` gets its ACL at the top with inheritance broken: you and SYSTEM full control, inherited by everything below, and `dia-eval` `(X,RA,REA,RC,S)` on `C:/dia-w` itself, not inherited: the engine's safetyCheck refuses every Edit and Write as "a sensitive file" when the account cannot read an ancestor's attributes and ACL, and these rights give it no listing of `C:/dia-w` and nothing of another root. `dia-eval` gets read and execute by name on `bin`, `py` and the batch's plugin copy. It gets Modify on a trial's root only while that trial runs. When the trial ends, the account first runs `icacls <root>\* /reset /t /c /q`, through the same logon call, so that everything below the root inherits again: a folder it made owner-only (`os.mkdir(p, 0o700)`, `tempfile.mkdtemp`, pytest's temp folders) would otherwise be closed to you, since your token holds Administrators as deny-only. Then the grant is removed, before the runner reads anything in the root. A grant that cannot be removed voids the trial and stops the batch.
- **One at a time.** A run_as trial holds an exclusive lock on `run_as.lock` in `$DIA_EVALS_ROOT` (`C:/dia-w/run_as.lock`) from before its root is made until it is removed, so only one runs on the machine at a time. A second runner waits and says so. The lock is held by an open file, so a runner that dies releases it.
- **The engine.** A copy of your `claude.exe` at `C:/dia-w/bin/claude.exe`, made again when your install's version (`--version` of your install, never of the copy) or SHA-256 changed. It is started through `CreateProcessWithLogonW`, in a job object that kills its tree.
- **Python.** A copy of the per-user Python that runs the runner (`sys.base_prefix`) at `C:/dia-w/py`, made again when its version or key files changed. The copy leaves out what names or reaches your profile: `__pycache__`, `Doc`, `pyvenv.cfg`, and any `.pth`, metadata file or `Scripts` launcher whose text names your home (an editable install, the `pip.exe` launchers; `python -m pip` still works). A new copy must start with every `sys.path` entry inside itself; this is checked once, as you, before any trial can reach it. User site-packages and the pip cache are never copied.
- **The marks.** Each copy holds `.dia-copy.json` with the SHA-256 of its key files. A copy that no longer matches its mark is never run or replaced; the run stops. Before and after each trial, the runner checks the plugin copy against its build's digest, and under run_as both copies against their marks. A difference voids the trial and stops the batch.
- **The environment.** The engine sees `C:/dia-w/py`, `C:/dia-w/py/Scripts` and the engine's folder, then the machine's PATH without your profile's folders. It also gets `PYTHONNOUSERSITE=1`, Python's caches and AppData under the root, `CLAUDE_CODE_GIT_BASH_PATH` set to Git for Windows' `bash.exe` (the machine PATH's `bash` is the WSL launcher), and no variable that points into your profile.
- **The password** is never written, logged or passed to a process's environment, and is added to the scrub. Every printed line and every stop message has the secrets replaced.
- The record says `bash_protection: run_as:dia-eval`.
- Toolsets without Bash run as you.
- The paths above are the defaults. With `DIA_EVALS_ROOT` elsewhere, set `DIA_EVALS_CLAUDE_EXE` (the engine's copy) and `DIA_EVALS_PYTHON_DIR` (the Python copy) to paths inside it: a copy outside the root stops a run_as batch, because the root's ACL is what protects the copies.
- `DIA_EVALS_RUN_AS` overrides the account: another name, or `none`. `none` runs Bash as you; it needs `--allow-unisolated-bash`, and the batch prints a warning that a Bash trial can read your profile.

`run.py` takes `--label` to name the results folder and `--max-cost` to start no trial past a sum. A text must be committed to be run. The copy is built from the revision's `skills/`, `packaging/` and `plugin-manifest.json` through `tools/package.py`'s `plugin_files()`, so an unreleased branch needs no regeneration. The build record notes when the `plugins/dia/` committed at that revision differs from its source.

`run.py` exits 1 when a trial is void, and 2 when nothing could be run or the batch was stopped. What stops a batch is given where it arises in this file (a private path or a secret in a turn, a link in the root, a copy that no longer matches its mark, a grant that cannot be removed); a batch also stops when a trial ran on another CLI version than the probe's and trials remain, since each would be void. `grade.py` takes `--regrade` (below) and `--trial N` for one trial, and exits 1 when a trial is left ungraded. `report.py` compares with the newest tag's stored trials, or with the label `--released LABEL` names, and exits 0 when the gate passes, 1 when it fails, and 3 when it is flagged or cannot decide.

On a release, the new text's gate trials become the stored baseline: rename their folder to the tag's label. Its `build.json` must hold the tag's digest, which a run with `--text released` checks.

## What a run does

- **Isolation.** Each trial, simulated-user message and grader call gets a fresh root under `$DIA_EVALS_ROOT` holding `config/` (`CLAUDE_CONFIG_DIR`, only `settings.json`: `syncClaudeAiSkills` and `syncClaudeAiPlugins` false, and permission rules that deny Read and Edit on the user's home folder, every user's `.claude` folder and the repository, Edit on the root's `config/`, and `reg`, `printenv`, `env` and `set` in Bash; and a PreToolUse hook, `hook.py`, copied with `cli.py` into `config/hook/`), `home/` (empty; `HOME` and `USERPROFILE`), `work/` and `tmp/`. Every `CLAUDE*`, `ANTHROPIC*` and `DIA_EVALS*` variable of the caller is dropped, `ENABLE_CLAUDEAI_MCP_SERVERS=false` is set, and the token goes in only as `CLAUDE_CODE_OAUTH_TOKEN` (from `DIA_EVALS_TOKEN`, else `HKCU\Environment`). A root inside the home folder or the repository stops the run. The root and the copy are deleted afterwards. A file still held open is tried again, and a root that cannot be removed is named in the record (`leftover`) and does not stop the batch. Each root and each plugin copy holds `runner.pid`. Each run first sweeps roots and copies that are more than 12 hours old and whose runner is no longer alive.
- **Processes.** Every call runs in its own process group. On a timeout, the whole tree is killed (`taskkill /T` on Windows), including a hung Bash child. An interrupted runner kills it too, and writes the trial as void. The prompt goes on stdin and never on the command line: `cmd.exe`, which runs an npm install's `claude.cmd`, would rewrite it, and the run_as logon call takes a command line of under 1,024 characters.
- **The hook.** Before each tool call, the CLI runs `hook.py` on it. The hook blocks the call (exit 2) when the void check below would flag it, and writes the block to `config/hook/blocked.log`, which the record keeps as `hook_blocked`. It fails closed on a call it cannot read. It is runner-side and never shipped.
- **Links in the root.** After a trial, the runner never follows a reparse point (a junction, a symbolic link, a mount point) anywhere in the root. Python's `os.walk` and `shutil.copytree` go through a junction, so the runner walks with `follow_symlinks=False` and a check of `FILE_ATTRIBUTE_REPARSE_POINT` on every entry. A root that holds one is read no further: the trial is void (`reparse_points` in the record), its work folder is not copied, and the batch stops with `STOP` (exit 2). A folder in the root that the runner cannot list, or an entry it cannot stat, is never skipped unsaid: it is handled the same way (`unreadable` in the record). The root is removed by unlinking each such point first, so nothing behind it is touched.
- **The per-turn stop.** After each turn, the runner looks at that turn's calls as the void check does, and at its stream for a secret (the token, the login file's tokens, a run_as password). On a hit, the trial ends there, before any simulated user sees the reply. It is written as void, and the batch stops with `STOP` (exit 2), so that a person reads it before any further trial.
- **The engine.** The first message on stdin of `claude -p --plugin-dir <copy> --model claude-opus-5-6 --effort high --max-turns <max_turns> --output-format stream-json --verbose --tools <set> --allowedTools <set>`. In a dialogue, later turns `--resume` the session.
- **The reply.** A turn's reply is its final message. Where a text block of the turn is more than three times as long, the reply is that block with the final message after it in brackets, because a late note can follow the report. The simulated user and the reply graders read it so.
- **The simulated user.** A separate `claude -p` on claude-opus-5-6 at effort low with no plugin and no tools, given the persona and the conversation so far. The dialogue ends on an `end` line of the persona, or after `cap` replies with the `stop` message; `task.yaml`'s `last_word`, above, says when one more reply follows.
- **The void checks.** These apply to every turn's events: the skill was loaded by a Skill call of the main conversation and the first words of its text are in the events; no other skill was called (for `dia`, other dia skills may be); plugin `dia` at the version built appears in every `init`; the text `@synced` stands nowhere in the stream and no `anthropic-skills:` skill appears in any `init`; no turn failed and the text `Failed to authenticate` stands nowhere in the stream (both are looked for in the whole stream, so a task whose material or expected reply holds either text makes every trial void); every `init` names claude-opus-5-6; the first message the CLI recorded in its session transcript equals the task's, byte for byte; every `init` names one CLI version; and no tool call, the main conversation's or a subagent's, opens or runs something that names the home folder, the repository, a `.credentials.json`, the registry's `HKCU\Environment` or `CLAUDE_CODE_OAUTH_TOKEN`, or dumps the environment from a shell. Only a path field (`file_path`, `path`, `pattern`, `notebook_path`) and a shell's `command` are read. What a Write puts in a file and what an Agent is told are not read, since they may quote the task's own material. After the trial, each secret is replaced by `<token>` wherever it stands in the trial's files, and a trial where one stood is void. A record without `void` counts as void. With `--no-skill`, no `dia` plugin may load and no skill may be called, by the main conversation or by an agent it started. A dialogue whose simulated user returns nothing is void.
- **The grader.** `grade.py` runs the code graders first. It then makes one call per trial for the model assertions, on claude-opus-5-6 at effort high, with no plugin and no tools. The prompt holds the task's material (held to 60,000 characters in all, the cut marked) and persona, the dialogue, and the main conversation's tool calls, each with its result (each result trimmed to 4,000 characters, and all of them together held to 120,000, kept from the last call back; each of these cuts is marked). A call's input is shown to 400 characters and a changed file to 20,000, and these two cuts are not marked. It also holds the files changed and the asks. It never holds the label, the version, the revision or the digest, and these are redacted if they occur. The grader answers met, missed or unknown with a quote and a one-sentence reason, kept as `reason` for every model verdict. The quote is a string or a list of passages, kept as given; it may be empty only for unknown, and a missed by absence quotes the passage where the thing would have to stand. A met or missed counts only where each passage is found in the transcript: the dialogue, the tool calls and their results as shown, and the files changed. A passage found nowhere, or only in the material or the persona, or in a list a passage under 8 characters, makes the verdict unknown (`by: model, quote not found`; `grader_verdict` keeps what the grader said and `demoted` why, naming the passage). Each passage records where it was found (`quote_in`, a list for a list: reply, tool call, file, tool result, user message, or transcript for one that runs across two). A passage of what the run was given (the material, the persona, the first message) that no reply holds shows what the run was handed, not what it did; a met with any passage, or any ellipsis piece of one, that is such an echo becomes unknown. An assertion with `quote_from` keeps a passage the place it names holds; `runs` holds every Bash and PowerShell call with its output, a `cat` of the material included, and no Read, Edit or Write call. A call that gives no JSON answer is made once more. If it fails again, the trial gets no `grades.json` and stays ungraded until `grade.py` is run again. A graded trial is skipped; `--regrade` grades it again, first renaming its `grades.json` to `grades-<date>.json` (with a suffix the same day, never overwriting). `--recheck` runs the code graders and the quote check again on the stored answers, with no model call, and keeps the earlier file the same way; it is for a change to the check alone, since a change to the prompt or to an assertion's question needs new answers. Void trials are not graded. Redaction replaces the build's sha, digest and version, and a label or text shaped like a tag, a version or a sha, each as a whole word; a branch name is left alone.

## Results

`$DIA_EVALS/results/<skill>/<task>/<label>/`. The label is the tag for a tagged commit, `<version>-<sha7>` for any other, and `no-skill` for the ablation. A label holds one build, or the ablation: `build.json` records its commit, version and digest, and a run of another build, or of the other of the two, into it stops. Trials are numbered on from the highest already there, so a trial folder removed by hand leaves a gap that is not filled:

```
trial-<n>/record.json     model, effort, today, the build, the command (the message elided), cost (the last turn's,
                          cumulative over a resumed session), user_cost, ended, the dialogue, files changed, void checks
trial-<n>/turn-<k>.jsonl  each turn's events as the CLI wrote them
trial-<n>/dialogue.md     the conversation
trial-<n>/work/           the work folder at the end
trial-<n>/grades.json     {grades: {id: {verdict, quote, by, reason, quote_in, grader_verdict, demoted}}, grader_model,
                          grader_effort, grader_cost, grader_calls, graded_on, rechecked_on after a --recheck}, from grade.py
trial-<n>/grades-<date>.json  an earlier grading, kept by grade.py --regrade or --recheck
```

## The gate

`report.py` puts the label beside the released text's stored trials, one row per assertion. Only `regression` assertions gate. An assertion is flagged when the released text meets it in every stored trial and the new text misses it in at least one. The task then gets more trials of each text until each has five; the report says how many of each. Once both sides have five trials, the last five of each decide: the gate fails when the new text misses in at least 4 of 5 and the released text meets in at least 4 of 5.

An unknown verdict is read both ways. Where the two readings decide differently, the assertion is incomplete until those trials are read. The gate never passes on missing evidence:
- a label that is empty, or holds no trial that counts, fails;
- an assertion with no verdicts on the new side, or an ungraded trial on either side, leaves the gate incomplete;
- a trial graded before an assertion was added is unknown on it and keeps its place among the five;
- a trial whose first message is not the one `task.md` gives now (its dates resolved on the trial's day) answered another request: it is named and left out;
- what a trial ran on (the CLI version, the model and the effort its record names) is compared only within the decision. The new text's trials it uses (the last five, or all under five) must share one, or the decision is void. The released trials are held against them on that one only, and trials of either side on another are named and left out. Where no stored released trial ran on it, the report asks for a released rerun on it (exit 3) and does not void, so a first-stage gate after a change of CLI or engine goes on.

`capability` assertions are reported as rates. A `fault-<n>` assertion gets the count of `judging.md`: one-sided Fisher's exact test on the last five of each side. An unknown is counted both as an instance and as none, and the removal is shown only where both are under 0.05. The count stops when the released text has fewer than four instances in five, or when the new text's trials can no longer show the removal. The trial in which the fault was first seen is left out of the results by hand.

## Offline

`DIA_EVALS_CLI` set to a fake CLI (a `.py` file is run with this Python) replaces `claude` everywhere, and no token is read. `python -m unittest tests.test_evals -v` runs the whole runner against `tests/fixtures/evals/fake_claude.py`. To run the commands by hand against it, copy `tests/fixtures/evals/tasks/` to a folder outside the repository and name that folder as `$DIA_EVALS` (or with `--evals`, which each command takes): the fixtures' own folder is refused, being inside the repository.
