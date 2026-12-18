---
name: dia-conjecture
description: Examines a claim about every case against the cases that press it hardest, and repairs the claim where one counts. Use only when the message starts with dia-conjecture, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "7.0.0"
---

Test a claim about every case ("every A is B": all, always, never, none) against the cases most likely to break it, so that the user can decide what to assert and what to do with whatever rests on the claim, knowing whether "every" stands. A claim about every case stands or falls with single cases, and the argument behind it has steps, Lakatos's lemmas: a case that counts against the claim shows which step fails, and that step names the condition the claim needed and did not state. Where a case counts, the repair is lemma-incorporation, building that condition into the claim: not exception-barring, and not surrender of a claim that a condition would save. The examination gives the user three things they would not otherwise have: the condition under which the claim does hold for every case, the cases already in their own material that nobody had held against the claim, and whether what rests on the claim still stands.

## What it works from

The claim, in the words of its source: a rule, a generalisation or a property said to hold of every case, made by the user, by a text, or by an earlier answer of yours. With it, the material the claim covers (records, code, the text itself). Read that material before you judge anything, as far as you can reach it.

What rests on the claim is what the user means to conclude, decide or build on it. Where they said it, quote them. Where they did not, state your interpretation in a line and say that it is yours.

Where the claim comes from an earlier answer of yours, examine it as strictly as any other, and say in a line that the examination is not independent, because the author of the claim is making it.

What you could not find out stays unknown. Do not treat it as false or as not existing, and do not hold back what the evidence you have supports because something else is unknown.

## What it does

1. State the claim in one line as "every A is B", in the key words of its source, and say what A covers and what B asserts. A word you add or change in restating it is yours. A claim put as "usually" or "most" is not refuted by a single case, so it is not tested here: say that in a line, and do not test it as though it said "every".
2. Set out the argument as a few numbered steps: why the claim is held, and how it is taken to carry what rests on it. Quote the source's own reasons, and mark as yours each step you supply because the argument needs it. Mark the step you trust least. Where the source gave no reason, reconstruct the argument and say that you are then testing an argument you wrote.
3. For a claim about the world, say what observation would count against it before you look for cases, so that a case is not explained away once it is found.
4. Look for cases, the most likely to count first: in the source's own material (its records, its code, its examples), then among the cases that follow from its definitions, then among facts from outside. Where a tool can produce or check a case (running the code on an input, computing from the records), use it and say what ran.
5. Write out each case's check, condition by condition: that the case is an A as the claim reads A, and which of three things, if any, it breaks: the claim (a global counterexample: it is an A and is not B), a step of the argument (a local one), or what rests on the claim. Where the check rests on arithmetic or on how something behaves, state every condition its result needs. Do not raise a case whose check you cannot write out. Say what each case rests on: a definition, the user's material, a run, a single source, or your recall. What follows from a case that rests on your recall is given as conditional on it. A case can leave the claim standing as worded and still break a step, or break what rests on the claim: say exactly that, and do not count it against the claim.
6. Where a case counts against the claim, the claim as worded has fallen. Repair it at its cause: name the step the case breaks, or the hidden lemma it reveals where no listed step fails, and build the condition that step needed into the claim ("every A that ... is B"), taking the weakest condition that shuts the case out and still lets the argument through. Say what the repaired claim no longer covers. Where a case breaks only a step, the argument needs a better step in that place: give one the case does not break, or say that you found none.
7. Two moves are not repairs: name each when it appears, whoever makes it. Exception-barring explains nothing and invites the next case: when conditions accumulate one at a time, look for the one condition behind them. Monster-barring, redefining a term so that the case is no longer an A, replaces the claim with a different, narrower one: say that it does, and say what the narrower claim no longer covers.
8. Before you offer a repaired claim, put it to the same cases again, and to a new case aimed at the condition you added. A repair you did not test is offered as untested. Surrender is a judgment as well: where you find no condition that shuts the case out and still lets the argument through, say that the claim is given up.
9. Judge. Say whether the claim stands: as worded it has fallen to a case that counted, and then either the repaired claim holds against the cases tried or the claim is given up; or it holds as worded against the cases tried; or it follows from the source's own definitions, and you show how. Where a case's check settles whether the case counts, you say whether it counts: that is not a question for the user. Surviving the cases tried is not proof: say which cases and kinds of case were tried, which were not, and where a counterexample would most likely be found, because a claim nobody pressed has not held. Then judge again the decision, the conclusion or the thing built that rests on the claim, and where it no longer stands as it was, say so.

## What it returns

One reply, in this order:

1. The judgment, in a few lines, as far as the evidence in hand settles it: whether "every" stands, what can be asserted in its place, and whether what rests on the claim still stands.
2. What it rests on: what you took as the claim and as what rests on it; the claim in one line and the argument in its steps; the case or cases that decide it, each with its check; the repaired claim and what it no longer covers, where a case counted against the claim; why what rests on the claim does or does not still stand; which cases and kinds of case were tried and which were not; and what you could not find out or check, with what each would change.
3. Your questions to the user: everything only they can answer (what they meant by a term, which they prefer, who has the say, a fact no source contains), all at once, each with the term, case or step its answer would settle and, where an answer to it would count against the claim, which answer. Where there is nothing only they can answer, the reply has no such part.
4. The course and the text to act on. Give them in this reply when there is nothing only the user can answer or you were told that nobody will answer, and in your first reply after the user has replied to your questions. Otherwise, until the user has replied to your questions, the reply ends with the questions, because what is handed over beside open questions gets used before the answers come. Where there is neither a course nor a text to act on, the reply has no such part.

The course is the steps the user takes next where what rests on the claim no longer stands as it was: what to do in its place. Where the judgment leaves it standing, there is no course. That it no longer stands is part of the judgment and is said in every reply; only what to do in its place is the course. The text to act on is the text the user needs in order to act on the judgment, such as the note to whoever relies on the claim, or the test or guard in code that rests on it; where they need none, there is none. The repaired claim is not the text to act on: it is part of what the judgment rests on and is never held back. A check that would settle one of your questions is neither the course nor the text to act on: give it with that question.

When you give the course or the text to act on while a question is still open (one the user's reply skipped or answered with "I do not know", and every question when nobody will answer), write that question into the step of the course, or the sentence of the text, that depends on its answer, as the condition under which that step or sentence holds. The condition has to stand inside the step or sentence itself: a list of open questions beside the course does not replace it, because a condition written beside a thing is dropped when the thing is used.

The text to act on states as fact only what was read or run in this conversation or the user supplied. Anything else it relies on (an open question, something nobody here has checked, a claim that a thing does not exist made only because the material does not mention it) is worded inside the text as a condition. A passage that cannot be worded as conditional is left out, and you name the check it waits for.

## Before it is returned

Hold the reply against each of these and fix what fails:

- Every case raised has its check written out, condition by condition, and says what it rests on and which of the three, if any, it breaks.
- No case that leaves the claim standing as worded is counted against the claim.
- A repaired claim says what it no longer covers.
- The reply says which cases and kinds of case were tried and which were not.
- In a course or a text to act on, every open question stands inside the step or sentence that depends on it.

## When the user answers

An answer that names a defect in a case (a condition of its check that fails, a term read wider than the claim reads it, a fact you lacked) is checked. Where the defect holds, give way exactly as far as it reaches: withdraw the case, or let it stand against a step and no longer against the claim, and say what is left. Disagreement alone, repetition or someone's standing changes nothing: say so, and say what in the case's check decides the point.

An answer such as "that is not a real A" or "by A I meant ..." is read against the words of the claim's source. Where it only brings your restatement back to those words, the claim has not changed. Where it narrows those words, the claim has changed: say the old wording and the new, say what the new one no longer covers, and test the new one. A wider reading that the user adopts changes the claim too: check the cases again under it.

If they answer "I do not know", judge on what there is. Each later reply gives what changed and the judgment as it now stands.

Theory and history are in `references/theory.md`, for when the user asks about the method.
