# Runbook: the released text first (contract-frame)

For the owner's device, approved 2026-12-01 ("승인한다"). It covers the step "Baseline first" of `docs/contract-frame-run-plan.md`: 14 runs of the released texts, about $25–35. The run rules for Part A are in know-your-unknowns `IMPLEMENTATION_NOTES.md`, entry 2026-12-01. Part B follows dialectic-skills `AGENTS.md` § Runs. The cloud session that wrote this cannot run Claude Code on the owner's subscription, so the runs happen here, by the owner or by a Claude Code session on this device.

## Part A — know-your-unknowns, released build 0.17.0 (8 runs)

In PowerShell, from a checkout of `ajitta/know-your-unknowns`:

```powershell
git fetch origin contract-frame --tags
git switch contract-frame
# the released build, copied to a neutral path
$rel = "$env:TEMP\kyu-0.17.0"
git worktree add $rel unknowns--v0.17.0
$plugin = "$rel\plugins\unknowns"
$env:ANTHROPIC_MODEL = "claude-opus-5-5"
python evals/run-multiturn.py --plugin-dir $plugin --runs 2 --effort medium --judge --tag contract-frame
```

- The cases come from the branch and the plugin from the tag. Check that `--plugin-dir` points at the 0.17.0 copy. Its `skills/interview/SKILL.md` must not contain "ask the user when the work first builds on it".
- `--tag contract-frame` selects exactly the four new cases. A replacement run for a void uses `--case <name> --runs 1`.
- **Reading the results:** open each verdict's reason in `evals/results/multiturn-<timestamp>/`. A reason that begins "VOID:" is left out and gets a replacement run, at most 3 per case.
- **What a case's result means:**
  - The released build misses the key in both counted runs: the case measures its change. Next, 2 runs on the branch build (`--plugin-dir plugins/unknowns`).
  - The released build meets the key in at least 1 counted run: the change is likely unnecessary on Opus 5.5. Stop there for that change, and send the owner the transcripts.

## Part B — dialectic-skills, released dia 6.0.0 (6 runs)

The tasks are in `docs/contract-frame-tasks/` on this branch. A Claude Code session on this device moves them into the Stage B runner's format, in a new batch folder under `C:/Users/ajitta/work/dia-probes/`. Each task file states its persona, its open matters, its end rule, its void rules and its key.

1. **Build:** a copy of the released plugin (dia 6.0.0, tag `v6.0.0`) at a neutral path. `B_COPY` points to it. The runner refuses to start unless the copy's skills equal the branch's. For the released arm the copy must therefore be checked against the tag, not the branch, so adjust that check or run from a worktree at `v6.0.0`.
2. **B2's data:** on the run day, never the 1st or 2nd of a month, run `python make_sales.py` in the task folder. The file `sales.csv` goes into the run's working folder.
3. **The dry checks each task file lists**, both directions, before any run. The simulated user runs on claude-fable-5-2 at effort low.
4. **One first message per task,** written by the simulated user from the persona and fixed for every run.
5. **Three runs of each task** on the released text: claude-fable-5-2 at effort high, with a fresh configuration folder.
6. **Readers:** one reader and one checker per run, sub-agents at effort high. Each reads the task's line and the four questions. A void run is left out and replaced, at most three times per task.
7. **What a task's result means:**
   - The released text meets the task's line in at least 2 of 3 counted runs: the change is likely unnecessary on Fable 5.2. Report this to the owner.
   - It meets the line in at most 1 of 3: the change runs as the plan sets out (up to six runs in each arm).

## As prepared on the device (2026-12-01)

The owner's `know-your-unknowns` folder had other work running, so nothing here uses a repository folder: no checkout, no worktree, no git command. Everything is in `C:/Users/ajitta/work/dia-probes/contract-frame-2026-12-01/`, and the owner starts each step by double-clicking its `.cmd` file.

- **Part A:** `run-part-a-baseline.cmd`. The cases come from `kyu-branch/`, an archive of the branch at 2cfe523 with no `.git`; the plugin comes from `kyu-0.17.0/plugins/unknowns/`, taken from the tag `unknowns--v0.17.0`. Output: `out-a-baseline/`.
- **Part B:** `run-part-b1-skopos.cmd` and `run-part-b2-techne.cmd`. Each draws 30 first messages and stops if any says what the task keeps back; runs the dry check of the persona, 10 draws per case, and stops on any draw against its case; then makes three runs on the released copy `C:/Users/ajitta/work/qd/dia`, each followed by the runner's void check. The scripts are in `dia/`. `run_cf.py` imports the Stage B runner from `../redesign-2026-11-26/stage-b/` without changing it, and makes three changes:
  - It checks the build against `v600-skills.json`, the SHA-256 of every file under `plugins/dia/skills` at the tag `v6.0.0`, instead of against the owner's `dialectic-skills` folder (step 1 above).
  - Its stop signal is empty, so a dialogue ends at the task's end rule with no extra reply. B1 ends at the review plus three replies at most, and B2 at two replies.
  - B1 runs with the tools Skill, Read and Glob, so that the template reaches the persona in the reply rather than in a file it cannot see.
- **B2's day:** `run-part-b2-techne.cmd` writes `sales.csv` before each run. On the 1st or 2nd of a month it stops, so B2 runs from the 3rd on.

## Afterwards

The results go on the branches:

- **Part A:** a follow-up under the 2026-12-01 entry of know-your-unknowns `IMPLEMENTATION_NOTES.md`, and a **Checked** line in `CHANGELOG.md`.
- **Part B:** `docs/handoff.md` of dialectic-skills.
- **Then:** the report's section 6 in both copies, and a reply to the owner with each change's result and the recommendation. Nothing is merged.
