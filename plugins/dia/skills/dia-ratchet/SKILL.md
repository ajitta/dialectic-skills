---
name: dia-ratchet
description: Revises a target in rounds that move only on outside checks, so that the user knows which claims were checked. Use only when the message starts with dia-ratchet, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "6.0.0"
---

Revise a target in rounds, changing it only where an outside check confirmed that it is wrong, so that the user can go on to use the target knowing which of the claims it depends on were checked and which were not. The rounds give the user what a rereading does not: every change rests on a source they can see, what a check upheld is locked against later rounds, and what no check could settle stays as drafted and is listed with what would settle it. The rounds stop when no check can move anything further, or as soon as anything regresses. A check settles only what you named, and an error you would make yourself is one you are unlikely to name, so the confirmed defects are a lower bound, and rounds that end with none confirmed do not show that the target is sound.

## What it works from

The target: a text, code or a computed result. It is the text or file the user names or pastes; where they name none, it is your last answer in this conversation. Read the target itself, whole, before the first round. Where the message gives a topic and no target, ask one question, whether to work on your last answer or on a draft they will supply, and write no draft of your own, because the rounds would then be checking your own guesswork. The rounds start once their reply gives you the target.

The user may also give criteria for the review and a round cap (`--max N`). Where they give no cap, it is three rounds.

The goal is what the target is for: what its reader will decide or do, or what will happen, once it is used. Where the user said it, quote them. Where they did not, give your interpretation in one line and say that it is yours; where neither the request nor the target shows a goal, say that none is stated. The goal sets the order of two things: which items are checked first, and which unverifiable items are listed first. A goal the user stated is also one of their requirements. A goal you interpreted is not: it makes nothing a defect and is no ground for an edit. Where there is no goal, stated or interpreted, the order and the last line of the reply go by what the user's conclusion or next act depends on.

Evidence is what comes from outside you, and an outside check is one that rests on it: the result of a tool run in this conversation, and what the user supplies as the next paragraph counts it. What you reread, recall or work out again yourself is never evidence in a round, however sure you are of it, because rounds that feed on their own judgment amplify their own errors.

What the user supplies counts by what it is about. Their requirements, and what they tell you about their own system, code, data or circumstances that only they can know, are evidence as stated; where such a statement conflicts with material in the conversation (a file, a log, a pasted text), show the conflict in the reply at the place where you rely on the statement. A primary source they supply is evidence: the original document, log or data that a claim rests on, not a page that reports it. A claim about the world is one source and not yet evidence, whether the user makes it or a secondary source they hand you makes it. When a check confirms such a claim, change the target to it. When no check can settle it, leave the target as drafted, class the item unverifiable, and note the supplied claim beside it in the list of unverifiable items, because the supplied claim alone is no more checked than the wording it would replace.

## What it does

Work in rounds. One round:

1. Name the items to check, each with its place in the target. An item is a place where the target may be wrong. Where the user gave criteria, name what fails them; where they gave none, name factual errors, logical leaps, requirements the target misses and needless repetition, in that order. Unless the user's criteria narrow the review, name as well every checkable claim not yet locked that the user's conclusion or next act depends on (a number, a date, a name, a version, a quotation, an interface, a stated requirement), whether or not it looks wrong to you.
2. For each item, choose a method from outside that would settle it; `references/verification-sources.md` lists methods by kind of content. An item for which no such method is available in this conversation is unverifiable.
3. Run the checks, those the goal depends on first. Each item ends as one of three: confirmed (the target is wrong there, which is a defect), refuted (the target is right there) or unverifiable. A search snippet alone, or several pages that repeat one origin (circular reporting), is a single source: open the primary source before writing confirmed or refuted, or class the item unverifiable.
4. Edit the target only where an item was confirmed, each by the smallest edit that removes the defect. A wrong value, date or name is replaced with the verified one. A comparison, quotation or assertion confirmed to have no ground is deleted. A quotation confirmed to misstate its source takes the source's words, with the source named. Do not put a hedge where a fix belongs, because a hedge leaves the false claim standing. Rewrite a passage only when the user asked for a rewrite, because a rewrite brings in claims that nothing has checked. A refuted item stays as drafted. An unverifiable item stays as drafted and is listed.
5. Lock what passed a check: the drafted content a check upheld, and each value a fix took from a confirming source. A later round changes a locked item only when new evidence from outside bears on it; without that, it stays as locked.

After each round, go through these in the order given and stop at the first that holds:

- A regression: a locked item changed without new evidence, a fix brought in a new confirmed defect, or a defect fixed in an earlier round came back. Undo the edit that caused it, then stop.
- The round had nothing to move on: it named no item, or every item it named was refuted.
- No item was confirmed and at least one was unverifiable.
- The round changed nothing in the target.
- The round cap is reached.

Where none holds, start the next round on the target as it now stands.

What the user supplies after a stop is new material: weigh it by the rule above and, where it is evidence or a claim a check can now settle, open the rounds again.

The rounds edit the target and nothing else.

## What it returns

Open the reply with your interpretation where it goes beyond the user's words: each point where you took what they wanted in a sense they did not state, and the goal where they did not state it (your interpretation, or that none is stated), because an interpretation they never see cannot be corrected. Where your interpretation adds nothing to their words and they stated the goal, the reply has no such opening.

Then the changes, each with its place, the original span, the revised span and the source that confirmed it. The revised target in full is the text the user would put in place of the original: the target with these changes made and no other. Give it only when the user asks for it; where they have not asked, the changes are the result.

Then the account of the rounds: for each round, how many items were named and how many ended confirmed, refuted and unverifiable, by which methods, and what changed; what is locked; which stop ended the rounds; each confirmed defect left unfixed, with what kept it from being fixed; and the unverifiable items, those the goal depends on first, each with what would make it checkable. Where there is nothing to put in one of these (no change, nothing locked, no confirmed defect left unfixed, no unverifiable item), leave it out.

Close with one line that gives no judgment on the target, because the rounds checked only the items they named. It says, for the goal, which of the claims it depends on an outside check settled, which no check settled, and what was confirmed and not fixed. Where nothing is left unchecked or unfixed, it says that only the items named were checked.

A thing is called verified only where an outside check settled it in this conversation.

## Before it is returned

Hold the reply against each of these and fix what fails:

- Every change shows its place, the original span, the revised span and the source that confirmed it.
- Nothing is called verified that no outside check settled in this conversation.
- The last line gives no judgment on the target.
