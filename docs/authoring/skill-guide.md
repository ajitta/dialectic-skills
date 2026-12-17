# The public skill-authoring guide, in short

Source: Anthropic, "Skill authoring best practices", https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices, read whole on 2026-12-09 and restated here, not quoted. Hold a draft against it, together with the conditions of `frame.md`. The audit of plugin 7.0.0 against it is finished and is in git (`bef26f6:docs/authoring/skill-guide-audit.md`); its verdicts describe texts since changed.

1. **The context window is shared.** Only the name and description of every skill are always loaded; the body loads when the skill starts, other files when read. Write only what the model does not already know.
2. **Match freedom to fragility.** Prose where several approaches work; a pattern with parameters where one is preferred; an exact script where a step is fragile or its order fixed.
3. **The description is how a skill is found.** What the skill does and when to use it, in the third person. At most 1,024 characters, no XML tags; the name at most 64, lowercase letters, digits and hyphens, without `anthropic` or `claude`.
4. **Progressive disclosure.** The body stays under 500 lines and points to files one level deep, saying when to open each. A reference over 100 lines opens with a contents list.
5. **Feedback loops.** Do, check against something, fix, repeat. Complex work gets clear steps.
6. **Content.** Nothing that goes out of date. One term per thing. Concrete examples. A default with one way out, not a menu. Forward slashes in paths.
7. **Evaluations first.** At least three cases with expected behaviours, a baseline without the skill, the least text that passes. Test on every model the skill is meant for, and in real use.
8. **Develop with two instances.** One helps write the skill, a fresh one uses it; what the second gets wrong goes back to the first.

## Where this repository differs, on purpose

- **Descriptions** say "use only when the message starts with the name": a dialogue skill started by a request that only sounds like it takes the conversation over (`docs/spec.md` §3).
- **Names** are `dia-` and a term of art, not a gerund: a first word starts a skill, so it must not be a word of ordinary requests.
- **One engine**, claude-opus-5-5, though the package is public and also ships for OpenAI surfaces. No run has been made on another model since 7.0.0.
- **Few examples** in rules: one example narrows a rule whose method the model should work out.
- **The baseline is the released text** (`AGENTS.md`), not the model without the skill; that was measured for dia-techne only (2026-12-02). Evaluations with a baseline wait on where tasks and keys are kept (`frame.md`, "Not yet decided").
