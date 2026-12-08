# "Your Ambition is your Agent's Bottleneck": core and what applies here

Source: Addy Osmani, essay posted on X on 2026-12-02 (`x.com/addyosmani/article/2128026328871952420`). The page itself could not be fetched; it was read on 2026-12-08 from a third-party copy that carries the text and not the tables or lists set as images (the multiplier ladder, the three kinds of answer to "why not tomorrow", the backlog grid, the table of what stops work at 10x and 100x, the prompts at the end). Where the text describes one of those, it is used; nothing is reconstructed from a missing table. Restated, not quoted.

**Where it is used (2026-12-09).** The section "Before it is returned" of dia-adjudicate 6.0.0 and of `frame.md` is this essay's definition of done and check, kept to conditions that reading the reply can settle. B2 and B5 are answered by the rewrite kind of release in `AGENTS.md`. The lines marked Refuted are in `refuted.md` with their findings; the lines marked Lead (A6, A8, A9) and B1 and B4 are untouched.

## 1. The core

1. **The task you give is the ceiling of what you learn about the model.** Asked only for small things, a model looks good only at small things.
2. **There are two low estimates to get past, yours and the model's.** A model learned how long work takes and how much to take on from cautious people writing about work done by hand. Its modesty about scope is often that inheritance, not a judgment of this task.
3. **Hand over a larger goal, its boundaries and a clear definition of done, and do not script the steps.** A real check, thought out beforehand, decides how far the work got.
4. **Whatever makes right work cheap makes wrong work cheaper.** Production is no longer the limit. The limit is validation: verifying the work is right, deciding whether it is worth shipping, and killing it when it is not. Where nobody wrote down what good is, there is nothing to check against and the model guesses.
5. **Real speed is what you can stand behind.** Of fifty plausible things made, the number you would ship under your name this week is the output that counts.
6. **Start with the hardest version you can check.** Steps can be skipped; checks cannot. Each tenfold step meets a new limit, and finding that limit is the work.
7. **An estimate is a memory.** Divide it by thirty and ask what would have to be true. The answers sort into what really constrains the work, what was only assumed to (a process built for slow building), and a check that does not exist yet. Start on the first today, drop the second, build the third first.
8. **Where building is quicker than arguing, build.** Make the variants for real, test them through a funnel with the cheapest test first, and expect most to be cut early. The prototype is the specification and the log of what was learned is the requirements.
9. **Cheap to build is cheap to know, not cheap to keep.** For something built to learn from: state the measure and its threshold before launch, give it a date on which it is removed unless kept, limit whom it reaches, and treat removing it as a success.
10. **Scarcity used to decide for you.** With building cheap, choosing what not to build is the product, and it rests on people's judgment.
11. **Earn each step up.** Watch one signal per limit: how often work is reverted (verification), how long from evidence to decision (deciding), how many things that missed their threshold were removed on time (killing). Reverts rising means the checks are behind: go back and build them before reaching further.
12. **Keep a list of what failed**, each entry with the task, the prompt, the context and the check that failed, and run it again on each new model with a better input and a better check. Much of what looks impossible was underspecified.
13. **A plan made when building was expensive** should be asked afresh before it is merely done faster.

## 2. What applies to the skills

Each line names where the insight lands. "Has it" means the released text already does this. "Refuted" means the session proposed a change and an independent review on 2026-12-08 showed it runs against the text's own recorded reasons (`docs/authoring/refuted.md` §1). "Lead" means noted and not proposed.

| # | Insight | Lands in | State |
|---|---|---|---|
| A1 | Read the goal above the thing asked for, and propose the work at the goal's level | dia-skopos (the choice proposes "for the result"); dia-techne (the thing asked for is one way among others) | Has it. This is the design of both |
| A2 | Hand over a definition of done with the goal | dia-skopos: the review states no success criteria for the request it proposes | Refuted. The text forbids it on purpose ("Do not design that work or say what form it will take"): review lines that settled the work became limits on it in five runs of five |
| A3 | Do not let a remembered estimate of effort choose the way | dia-techne compares ways by "what each would yield, how soon, at what risk" | Refuted. "How soon" is when the gain arrives, part of the outcome's own measure, and not an estimate of effort; the session misread it |
| A4 | Take the hardest version that can be checked | dia-techne, the same sentence | Refuted as a rule for choosing the way: with the skill, a reply already holds only what the run read or computed, and choosing by what can be checked would deepen that |
| A5 | Say beforehand what good is | dia-techne checks "the result against something outside yourself" and states nothing beforehand | Refuted for now: a candidate that stated what the output must hold made no difference in three runs |
| A6 | A prompt for another model carries the goal, the boundaries, the definition of done and the check, and not the steps | dia-techne: "write the prompt for it instead: the same outcome, method and check". dia-regula has the principle as a lead | Lead. No run has looked at it |
| A7 | Build it and show it instead of asking | dia-techne ("carry the work through under each reading and show what changes"; "what can be made now is made now"); dia-skopos ("what a read would settle is not asked") | Has it |
| A8 | Where the criteria are known only on seeing, make variants that really differ and let the reaction set the criteria | dia-techne makes one thing | Lead: it changes what the skill returns |
| A9 | State what would show the work failed, with its measure, before it is used | dia-techne returns "how and when the outcome itself will show" and no threshold | Lead |
| A10 | What is made has to be kept: say what each made thing is for | dia-techne ("everything made or changed, each named with what it serves") | Has it |
| A11 | The cheapest test first | dia-counterplan (the observation that would show which of a pair is true, cheapest first); dia-quaestio (one next step, on the riskiest assumption) | Has it |
| A12 | Is the plan a product of a cost that no longer holds? | dia-counterplan lists a plan's assumptions "about the situation (demand, people, cost, time)". The cost of making is one of them | No change: it is already an assumption the skill can find, and naming it would add a case |
| A13 | Verification separated from what was only produced | dia-techne, dia-emend, dia-ratchet (verified is said only of what a method from outside checked) | Has it |

## 3. What applies to how this repository works

| # | Insight | Here | State |
|---|---|---|---|
| B1 | No written standard of good means nothing to check against | A key is written per batch, outside the repository, and lapses with its task's dates | For the owner: the repository is public, so the cases would be kept outside it or in a private one |
| B2 | Let checks carry the routine changes so that judgment goes to the few that need it | Every change to a shipped file, a contents list included, needs the owner's choice among blind pairs or a count; an edit that changes no behaviour cannot be released at all | Refuted: a single review is recorded as unreliable here, and a loss would seldom be seen in use |
| B3 | Watch the revert rate; reach further only as fast as checks keep up | No release since 6.0.0 has been reverted. One text since then was shown better on a count (`dia` 1.1.0); the thirteen others are the 6.0.0 texts. What limits change here is deciding, and the essay's second signal (time from evidence to decision) is the one to watch | Recorded |
| B4 | Keep the list of what failed and run it again | `docs/handoff.md`, "Open", is that list in prose, each item with its account. It has no task, first message and check that could be run again | With B1 |
| B5 | Divide the estimate by thirty | A rewrite of fourteen skills under the current release rule is 84 runs and 42 pairs for the owner to read. What really constrains it is the reading and deciding, not the writing | Answered by the rewrite kind of release (`AGENTS.md`) |
| B6 | Give a thing built to learn from a date and a threshold | A candidate text that is not released stays outside the repository with no date | No change needed: nothing unreleased ships |

## 4. What does not apply

The essay's product advice (the backlog, twenty experiments, the next business, the startup that replaces you) is for teams deciding what to build. These skills review and reason; none of that is taken into a skill text. Nor is the claim that today's models can do ten or a hundred times more: it is the essay's premise, no evidence is given for it, and nothing here was run to test it. What is taken is narrower: how a goal, a definition of done and a check are handed over, and where a remembered estimate should not decide.
