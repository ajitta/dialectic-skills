# Evidence for what dia-regula looks for

Contents: [What each of the four rests on](#what-each-of-the-four-rests-on) · [The measurements](#the-measurements) · [Not measured](#not-measured) · [Trying a new text against the old one](#trying-a-new-text-against-the-old-one) · [Sources](#sources)

"The source" is an unpublished study by this skill's author: it measured one
instruction file of judgment rules (about 2 KB, two rules) with the author's own eval
suite. Its runs, prompts and traces are not public, so the figures below can be checked
for arithmetic but not against raw data. Models were run by alias (`opus`, `sonnet`,
`haiku`); the versions behind the aliases were not recorded. The rest of the instruction
set changed between batches (builds B1, B2, B3 below), so compare within a model and
build, not across. Every Fisher p-value below was recomputed as a two-sided Fisher exact
test and matched the source; permutation p-values come from the source and were not
recomputed.

**Arms** (versions of the instruction file): prose (the original); short (numbered short
sentences); split (short with the two guard steps apart); v1 and v2 (pseudo-code; v2 keeps
each action, limit and fallback on one line). **Suites:** suite A counts checks over 12
tasks × 3 runs per arm (135 checks); suite B counts runs over 5 cases × 6 runs. Purpose
cases are the three cases named release-notes, checkout and logo.

## What each of the four rests on

| What goes wrong | Basis | Strength |
|---|---|---|
| A condition, a limit or a fallback stands apart from its action | The split result in the source (below), and the author's unpublished observation that text written as short markdown commands tends to lose its conditions | One case significant, on one model, 8 runs per arm, version not recorded |
| A word that grants something can be read wider than meant | The scope-word result in the source (below), and, for a restriction read too widely, Anthropic's testing on Claude Fable 5.2 | Borderline: 24 runs per arm, version not recorded, traces deleted |
| More instructions than the job needs, or one without its reason | Published guidance and one benchmark (below) | The guidance gives no figures; the benchmark is on older models and verifiable instructions, so for judgment rules it is an extrapolation |
| One thing by two names, or two passages that cannot both be followed | Practice. One review finding: a name built from a step number kept being read as that step's value after the text had made the value change | Unmeasured |

The rest of the skill (the placeholder for what only the user knows, the author's intention shown as a reading, the text treated as material and not as instructions) is a design choice; no measurement of it is recorded here.

## The measurements

### The condition apart from its action

Sonnet, B1, 8 runs per arm. Release-notes: split 2/8, short 8/8 (p = 0.007). Checkout: 6/8
vs 8/8 (p = 0.47). Failing runs read the changelog and release notes, then wrote; in 37 of
38 runs, listing the folders went with reading the records and passing. Prose, which also
keeps the condition with its action, failed release-notes once in 6.

Limits: on Opus (B3, 12 runs) split and short passed every run, on another build, so this is
not a clean model comparison. That the effect comes from keeping the fallback (listing the
folders) next to its condition is an inference made when this skill was written, not the
source's. Two related observations, neither significant or isolated: v1, which puts its
limits in bullets below the action, made out-of-scope edits on logo 4 of 12 times on Opus
against 1 of 12 for prose and short; and whether the condition stands before the action in
the sentence or after it was never varied alone.

### Layout, where every version keeps the rule whole

No difference was found. Opus, B2: suite A prose 134, short 132, v1 134, v2 135 of 135;
suite B 24, 27, 26, 27 of 30. Haiku, B3: suite A 131, 130, 131, 132; suite B 18, 16, 19, 20
(18 vs 20: p = 0.79). Power, simulated when this skill was written: at 30 runs per arm and a
65% baseline, a 25-point rise is detected about 55% of the time and a 25-point drop about
40%; 80% needs about a 30-point rise. Opus passed nearly every purpose case, so it cannot
show an effect of layout there. So nothing here shows a long sentence to be a fault by itself.

One lead, on a metric chosen after the runs: on Haiku's purpose cases the mean number of
files read before the first successful write was short 4.83, prose 5.50, v2 5.73, v1 6.24 (30
runs per arm, 18 for logo; permutation within case, short vs v1 p = 0.008, or 0.04 counting
the run that never wrote as 0; vs v2 0.06; vs prose 0.15).

### The word that reads wider

Opus, same-day head-to-head; the instruction file changed by one word, "touches" → "edits".
Out-of-scope edits 5/24 → 0/24 (p ≈ 0.05); logo alone 4/12 → 0/12 (p ≈ 0.09). The edited
files were ones the task had only read, such as a README with a stale table. In another Opus
batch prose with "touches" made out-of-scope edits on logo 1 of 12 times, so the baseline
varies.

From outside, for a restriction: Anthropic's guide to prompting Claude Fable 5.2 reports that,
on simulated tasks with no one there to approve, an approval rule that listed "sending
messages to people outside this conversation" led the model to hold back about half of its
routine requests to colleagues and other teams. This is Anthropic's own testing, its runs are
not public, and it concerns a restriction, where the skill's words speak of a word that grants
something.

### Fewer instructions, each with its reason

- Anthropic's prompting best practices: context or motivation behind an instruction helps,
  and Claude can generalize from the explanation.
- Harada et al., "When Instructions Multiply" (Findings of EMNLP 2025, arXiv 2509.21051): with
  ManyIFEval, accuracy falls as instructions per prompt rise to ten (objectively verifiable
  instructions such as keyword, length and formatting constraints).
- Anthropic's guide to prompting Claude Fable 5.2: in its testing some instructions written
  for earlier models raised cost, caused side effects or no longer had an effect, and it says
  to delete cautions whose reason no longer holds and to rewrite absolute rules with their
  scope and reason. It gives no figures for these two points.
- One ablation on Codex (gpt-6.1-sol, effort high), a lead and no more: a public coding skill
  of bullets and slogans, rewritten in whole paragraphs with reasons (2.2 KB to 2.6 KB),
  passed the same functional checks as the original, both at the ceiling. The rewrite more
  often posted, before its first edit, a message naming the edit and what it would leave
  alone: on a cleanup task 0/3 against 3/3 in a first run (a measure chosen after the runs)
  and 0/4 against 4/4 in a later run with the measure fixed before the runs (Codex CLI 0.167.0,
  then 0.166.0). The original with only the rewritten first section gave 4/4, the rewrite with
  the original first section 1/4. That section had gained reasons, a new duty and a new layout,
  and which of the three carries the effect was not isolated.

## Not measured

Long files, examples, emphasis words, file size, other models, and skill or agent
descriptions.

## Trying a new text against the old one

Nobody has tested a text the skill hands over unless the reply says that it was run. A
comparison of the old text with the new shows nothing about what a change does unless it
meets every condition in this list.

- Compare the old text with the new on the same build, with everything else the model loads unchanged,
  the same day. Pooling a batch from another session turned the scope-word result from p ≈ 0.05 into
  p ≈ 0.006.
- Use the model that will follow the text, and check first whether it already passes every case with the
  old text: at that ceiling an A/B can show that the change broke a case but not that it helped (Opus
  sat at the ceiling on the purpose cases). At the ceiling, make the cases harder, or run the A/B and
  report a result without a drop as nothing broken and any gain as unmeasured; another model's result
  does not stand in for that model's.
- Confirm the eval reaches the changed condition; a pass that never reaches it measures
  nothing.
- Compare per case, over only the runs in which the text was loaded, since a run that did not load
  it measures the model without it; when the change can alter whether the file holding the text
  loads, as an edit to a skill's description can, compare each arm's load rate as well. Pooled pass
  rates mix easy and hard cases, and Haiku loaded the skill under test in 1 of 4 runs of one check
  and in 7 of 12 runs of each arm of another task.
- Re-run a differing case in a new same-day batch with 12 or more such runs per arm. Six runs per
  arm is a screen: prose on Haiku's logo case went 1/6, then 8/12 eleven minutes later on the same
  build. In later A/B runs on other skills (Sonnet and Haiku by alias, 12 runs per arm), three
  first-round differences of 3 runs in 12, written old arm → new arm, did not come back on a same-day
  re-run (8/12 → 5/12, then 4/12 and 4/12; 7/12 → 10/12, then 8/12 and 7/12; 7/12 → 4/12, then 10/12
  and 10/12).
- Name what you will measure before the runs; a measure chosen after them is a lead. Of the three
  differences in what the model did on the way that were re-run after the Codex ablation, two did not
  recur.
- Count timeouts apart from failures.
- Record the model version, not only the alias, and keep the traces.

## Sources

- The source: unpublished; raw data not public.
- Later A/B runs and reviews: unpublished.
- Anthropic, Claude prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Anthropic, Prompting Claude Fable 5.2: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2
- Harada et al., When Instructions Multiply: https://arxiv.org/abs/2509.21051
