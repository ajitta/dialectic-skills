# Anthropic's terms

The words Anthropic's own documentation uses for prompting, context, skills, agents and evaluation, each with its meaning there and how this repository uses it. Where one of these words names the concept a document or a skill means, it is the word used. The engine (claude-opus-5-6) has met these words in the harness it runs in, so a term carries its concept without explanation. The dialectic terms of art and the skills' own terms are in `vocabulary.md`.

Meanings are paraphrased from the sources at the end, read on 2026-12-20. "Here" says where the repository uses the term, or the word it uses instead and why.

## Writing for the model

| Term | Meaning at Anthropic | Here |
|---|---|---|
| prompt engineering | refining a prompt against success criteria and empirical tests | the work on a skill text |
| be clear and direct | explicit instructions, output format, constraints and ordered steps, not left to inference | the frame of `frame.md` |
| context and motivation | the reason an instruction matters, so the model can generalise from it | a skill's purpose paragraph |
| few-shot (multishot) examples | several varied examples that steer form and content | few in skills: one example narrows a rule the model should work out |
| XML tags | descriptive tags that separate instructions, inputs and examples | not used in skill texts; briefs to agents may use them |
| system prompt, role | system-level instructions that set role and behaviour | not used: a skill loads into the conversation, not the system prompt |
| chain of thought | asking the model to reason before answering, where thinking is off | not used: runs use adaptive thinking at an effort level |
| adaptive thinking, effort | the model decides when and how deeply to think; effort sets how much work the whole response gets | all on claude-opus-5-6: the engine, the graders and the reviewers at effort high, the simulated user at low (`runs.md`, with its exceptions) |
| self-check | the model verifies its answer against stated criteria before finishing | only dia-elenchus and dia-emend have one, "Before it is returned"; where another skill checks its result, the check is an outside one (`vocabulary.md`) |
| prompt chaining | a task split into sequential calls, each working on the last one's output | a dialogue continued with its record (spec §3 item 6) |

## Context

| Term | Meaning at Anthropic | Here |
|---|---|---|
| context, context window | every token the model samples from: instructions, tools, files read, results, history | |
| context engineering | curating the smallest set of high-signal tokens for the outcome wanted | how the documents and the skills are laid out: what loads holds only what changes an act now |
| attention budget | the model's finite attention, which every added token spends | why a sentence the model does not need is cut |
| context rot | recall that falls as the context grows | |
| right altitude | instructions concrete enough to guide, general enough to leave the model heuristics; between brittle rules and vague advice | a skill is written from its purpose at the level of judgment the engine has (spec §3 item 3) |
| just-in-time context | keeping references (paths, links) and loading the material with tools when needed | `references/` read only when a skill says when |
| compaction | summarising a long conversation into a fresh context | |
| structured note-taking | notes kept outside the context and read back as memory | a dialogue's record |
| sub-agent architecture | focused agents with clean contexts, returning distilled results to a lead agent | `dia`'s critics and judge |

## Skills

| Term | Meaning at Anthropic | Here |
|---|---|---|
| Agent Skill, `SKILL.md` | a folder of instructions and resources the model loads when relevant; `SKILL.md` holds frontmatter and body | the fourteen skills |
| metadata, description | the name (at most 64 characters: lowercase letters, digits, hyphens) and the description (at most 1,024, no XML tags), always loaded; the description says what the skill does and when to use it, in the third person | every description is what the skill does, then the gate (spec §7.2) |
| consistent terminology | one term for each concept throughout | `vocabulary.md` and this file |
| a default, not a menu | one way to do a thing, with one way out, not a list of options | |
| progressive disclosure | metadata first, the body when the skill starts, other files when read | body of at most 200 lines, `references/` one level deep (`references/ko/`, which no skill has now, would be the one folder below it) |
| concise is key | add only what the model does not already have: "Claude is already very smart"; ask of each paragraph whether it justifies its tokens | a skill states what the engine would not do by default, and no more |
| degrees of freedom | how prescriptive a text is, matched to how fragile the task is: prose, a pattern with parameters, an exact script | prose throughout: no step of these skills is fragile in that sense |
| feedback loop | do, check against something, fix, repeat | a skill's outside check; dia-ratchet's rounds |
| evaluation-driven development | observe the model fail without the skill, write evaluations and a baseline first, then the least text that passes | the eval suite and the no-skill baseline (`judging.md`) |
| Claude A / Claude B | one instance helps write the skill, a fresh one uses it; what the second gets wrong goes back to the first | the session writes; a blind reader and fresh trials use the text |

## Agents and workflows

| Term | Meaning at Anthropic | Here |
|---|---|---|
| augmented LLM | a model with retrieval, tools and memory it chooses to use | the engine as a skill runs it |
| workflow, agent | a workflow follows code paths set beforehand; an agent directs its own process and tool use | each skill directs its own work; `dia`'s procedure is a workflow written in prose |
| parallelization (sectioning, voting) | calls run at once and their outputs aggregated: different subtasks, or the same task several times | `dia`'s critics: sectioning by kind of fault |
| orchestrator-workers | a lead model splits the task, hands the parts out and puts the results together | `dia` with its critics |
| evaluator-optimizer | one model produces, another evaluates and feeds back, in a loop | dia-ratchet; dia-emend once |
| subagent | an assistant with its own context window, prompt and tools, returning a result | critic, judge, reviewer, reader |
| verification | checking work with commands that pass or fail and with evidence, not by the model's own account | the skills' "outside check" |
| plan mode, explore-plan-code-commit | reading and proposing a plan before any edit | dia-skopos does the task's reading and stops at the choice |

## Evaluation

These are the repository's terms for testing a skill (`judging.md`, `runs.md`).

| Term | Meaning at Anthropic | Here |
|---|---|---|
| evaluation (eval) | an input given to a system, and grading logic applied to its output | |
| task | one test case: inputs and success criteria | a first message, its material, a persona for a dialogue, and assertions |
| trial | one attempt at a task; tasks are run in several trials because outputs vary | one call of a skill on a task, made by `tools/evals/` |
| transcript | the complete record of a trial: outputs, tool calls, reasoning, intermediate results | the trial's stream of events |
| outcome | the final state the trial leaves in the environment, apart from what the agent says it did | files made or changed, graded beside the reply |
| grader | logic that scores one aspect of the performance, possibly through several assertions | |
| assertion | one check a grader makes | one observable thing, with a role: regression, capability or fault |
| code-based grader | programmatic checks: string match, tests, static analysis, the outcome verified | run first |
| model-based grader | a model scoring by a rubric, a comparison or natural-language assertions; calibrated against people | one per trial, for what code cannot check |
| human grader | expert review; costly, and what calibrates the others | the owner: calibration (or a reader he names for it), flagged trials, pairs when he asks |
| reference solution | a known output that passes every grader, showing the task can be solved and the graders work | a recorded output for each assertion |
| success criteria | specific, measurable, achievable and relevant targets for the output | a task's assertions; no skill states success criteria for its own work |
| eval suite | a set of tasks with one broad goal | three tasks per skill, outside the repository; `docs/handoff.md` says which are built |
| capability eval, regression eval | hard tasks with a low pass rate, to improve on; tasks that used to pass and should keep passing | roles of assertions; only regression assertions gate a release |
| pass@k, pass^k | at least one of k trials passes; all k pass | a task is flagged where a regression assertion that every stored trial of the released text meets fails pass^k (one miss by the new text); the gate itself fails only on four of five against four of five (`judging.md`) |
| saturation | an eval every solvable task of which passes, so it shows no more improvement | |
| baseline | performance without the change under test; in the skill guide, the model without the skill | the stored trials of the released text, and once per skill the no-skill baseline |
| ablation | (not in the sources; general usage) the same test with one part taken out, to see what that part does | a cut tested by the gate on the text without the sentence |
| held-out set | tasks kept out of the iteration, to show that a change generalises | |
| evaluation harness | the infrastructure that runs trials, records them, grades and aggregates | `tools/evals/` |

## Where this repository departs from the guides, and why

- **Descriptions** end in the gate "use only when the message starts with the name", where the guide asks for when to use the skill: a dialogue skill started by a request that only sounds like it takes the conversation over.
- **Names** are `dia-` and a term of art, not a gerund: the first word of a message starts a skill, so a name must not be a word of ordinary requests.
- **One engine**, claude-opus-5-6, where the guide asks for every model the skill is meant for; the package also ships for OpenAI surfaces, with no promise about them.

## Sources

Read through a search agent on 2026-12-20; the run's raw output is in the batch folder `restructure-2026-12-20/inv/exa-glossary.json`.

- Prompting: [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking).
- Context: [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [Explore the context window](https://code.claude.com/docs/en/context-window).
- Skills: [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview), [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills).
- Agents: [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents).
- Claude Code: [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), [Create custom subagents](https://code.claude.com/docs/en/sub-agents), [Common workflows](https://code.claude.com/docs/en/common-workflows).
- Evaluation: [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests).
