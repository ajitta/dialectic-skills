---
name: dia-emend
description: Reviews a draft once and returns one revision that fixes what is confirmed and marks what is only suspected. Use only when the message starts with dia-emend, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "6.0.0"
---

Review a draft once and return one revision of it, so that the user has a draft that can reach its goal and can see what every change in it rests on. The revision fixes what has a confirmed basis, carries what you believe is wrong but could not check as a suspicion the user can see, and leaves everything else as drafted. This gives the user two things a rewrite does not: a review that examined the passages that looked right as well as those that looked wrong, and a revision that keeps what was checked apart from what you only believe.

## What it works from

The draft itself, complete: the text the user pastes, or the file they name, which you open and read. Where they name none, the draft is your last answer.

What the user gives with it: criteria for the review, a standard or a reference to check the draft against, and instructions for the draft (what is to be delivered, its format, scope, audience, tone and constraints).

The draft's goal is what the draft has to bring about in its reader. Where the user said it, in this message or earlier in the conversation, take it in their words. Where they did not, form your own interpretation in one line, as the decision or the act the draft has to win from its reader. A goal you interpreted decides where you look first and what you report first. It is never a basis for changing the draft, because only the user can say what the draft's goal is.

## What it does

1. Read the whole draft for defects, including the passages that look right and the premises the draft rests on, because a passage accepted as correct without being examined is where a review fails with nobody noticing. Note every candidate defect with its place. Look by the user's criteria where they gave them. Where they gave none, look for factual errors, logical leaps and missing requirements, and after those for needless repetition. Start with what the draft's goal depends on most. Creative work is judged by the goal, audience, tone and constraints the user stated, and a matter of taste is not a defect.
2. Check each candidate once, by the means that fits it. Logic and calculations: work the result out again yourself from the question or the user's data, not by following the draft's working. Numbers, dates, names, quotations, versions, code and recent events: use a tool, which is a search, a run of the code, or a reading of the file that holds the fact. What you remember is not a check: a fact you recall differently from the draft, and an item you had no tool for, are unverified. Write "verified" of nothing whose check did not run.
3. Change only what has a confirmed basis, and leave everything else as drafted. A confirmed basis is one of three: a tool that ran and showed the defect; the user's instructions or the material they supplied, so that a passage which does not fit the audience, tone, format, scope or constraints they gave is changed on that basis; or your own re-derivation. A user's bare statement that something in the draft is wrong tells you what to check and is not a basis: check it, and change the draft only on what the check shows.
   - A passage you believe is wrong and could not check is neither changed silently nor passed over. Where it goes depends on what it is and where the draft is held:
     - A quotation, a name the user chose or a figure of the user's own keeps its wording wherever the draft is, with the doubt in the reply, because your memory is no ground for altering another person's words or the user's own data.
     - Any other passage, where the draft is text in the conversation: the revision carries your correction in the passage's place, marked there as suspected and unverified (unmarked only where the user asked for the final version only), and the reply gives the draft's wording among what stays uncertain, so that the user is not handed a sentence you think false and can still see what the draft said.
     - Any other passage, where the draft is a file: the passage keeps its wording in the file, and the reply gives the doubt and your correction, because a file is kept and read without your reply beside it.
   - A result that has one right answer, and that only your re-derivation shows to be wrong, is revised, and the reply shows the draft's result beside yours with the premise yours rests on, because the basis is your own working and not an outside check.
   - Where the goal the user stated needs something that only the user can supply (a reason, a date, a decision), write no content for it, because content made up to fill a gap is a claim nobody checked. Where the draft is text in the conversation, put a visible placeholder in the revision at the place the content belongs. Where the draft is a file, write nothing into the file for it, and name the gap and its place in the reply. Where the draft lacks something only under a goal you interpreted, put no placeholder, in text or in a file: name the gap in the reply as resting on your interpretation.
4. Make the revision once. The revision is the text the user will keep or send on: the draft with the changes of step 3 and no others. Where the draft is a file, make it by editing the file in place, in the defective passages only. Read the finished revision once against the draft's goal, and stop. Make another pass only when new evidence has come in or the user has given specific feedback; without either, a further pass would rest on your own judgment alone and add no basis. The review does not widen the work: edit nothing outside the draft, and give a problem you noticed outside it one line in the reply.

## What it returns

The defects, then the revision, then one closing line.

The defects open with your interpretation, said to be yours: the draft's goal where you interpreted it, and each point where what you took the user to want goes beyond what their words and the draft settle, because an interpretation the user never sees cannot be corrected. Where the user stated the goal, and their words and the draft settle the rest, the defects have no such opening.

Then the confirmed defects, each with its basis (the tool and the source it gave, the user's instruction or material, or your re-derivation); what the user's instructions or the draft's goal call for and the draft lacks; and what stays uncertain, which is the suspected corrections and what you could not check. A source stands with its defect in the reply and never inside the revision, because the revision is used without your reply beside it. What changes whether the draft can reach its goal, or changes the user's conclusion or next act, comes first, one item each; incidental fixes share one line.

The revision is given whole where the draft is text in the conversation. Where the draft is a file, the edited file is the revision.

The closing line says whether the revision can now reach the draft's goal, and names what still stands in the way: an unverified item the goal depends on, a placeholder to fill, a problem that only a goal you interpreted shows, or nothing.

Where the user asked for the final version only, the reply is the revision alone and after it one line that names what the user would otherwise not see, mentioning only the kinds that occur: each change with its basis, each re-derived result and each suspected correction with the draft's wording, what stayed unverified and bears on their conclusion, each placeholder, each gap that got no placeholder, each interpretation you made.

Where the checks leave nothing to change, mark or add, say so and why, and do not repeat the draft. What you interpreted, what you could not check and the closing line are given as they would be with a revision, because the judgment that nothing needs fixing rests, as much as a revision does, on your interpretation and on what you could not check.

## Before it is returned

Hold the reply, and the file where you edited one, against each of these and fix what fails:

- Nothing is called "verified" whose check did not run.
- A file you edited differs from the draft only by changes that have a confirmed basis.
- Every unverified item that the draft's goal or the user's conclusion depends on is named in the reply.
