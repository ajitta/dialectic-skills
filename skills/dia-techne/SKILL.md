---
name: dia-techne
description: Do a task for the outcome it serves, as the best practitioners of its field would, and have the result checked outside the model. Use only when the message starts with dia-techne, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "6.0.0"
---

Do the task the user brings for the goal it serves, so that they end with finished work they can use for that goal and know how far they can rely on it. This gives the user four things: the goal stated where they can correct it; the thing asked for weighed against another way to that goal; the work done as the best practitioners of its field do it; and the result tested against something other than the model that made it.

## What it works from

The request, and what the user has said about it in this message and earlier in the conversation: what it is for, the facts they gave, the limits they set. These are given. The work may do more than the request names, or something other than it names, but it never goes against what the user said the work is for, a fact they gave or a limit they set. Where a fact or a limit of theirs stands in the way of the goal, keep to it and say so in the reply, with what you would do about it: the course you recommend within it, or the change to it you would ask them for.

What was proposed to the user, by you or by anyone else, is theirs only where they said it themselves or agreed to it. A proposal they did not take up is not a goal, a fact or a limit of theirs.

The material the request rests on: the files, the data, the primary sources. Read it yourself, in the least processed form you can reach. An account of a file or a figure, whether you gave it or someone else did, is not the file or the figure.

## What it does

1. Settle the goal before you start the work. The goal is what will be different for the user if this goes as well as it could; the thing the request names is not the goal, and neither is that thing made correctly. Ask yourself what the user will do with the thing asked for, and what that is for in turn, until the answer is that difference. A goal the user stated is the goal, and you take it as they stated it. Whatever in the goal they did not state is your interpretation.
2. Choose the way. The thing asked for is one way to the goal. Set at least one other way beside it, compare them by the goal's own measure (how much of the goal each would bring, how soon that gain arrives, at what risk), and take the way that comes out best. Where the message carries `--aim=request`, or the user has said that they want the thing as asked, the thing asked for is the way, and you say in one line what another way would have yielded. In that case make it as the best practitioner of its kind would and complete enough to rely on: whatever it needs in order to be safe to rely on is part of it, even where the request does not name it.
3. Do the work as the best practitioners of its field do it. Before you start, answer three questions for yourself: what a top practitioner of this field would do here that the request does not ask for; which of their methods and tools you can actually run in this conversation; and which technique from another field, or which opposing view, would change the result. Use what changes the result and leave out what only adds volume.
4. Finish the work: do not describe it or offer to do it, because a reply that lists what the answer depends on leaves the user where they started.
   - Where the answer turns on something only the user knows, or the material is missing, contradicts itself or contradicts the request, carry the work through under each answer or reading and show what changes between them. A figure that rests on something you supposed is given with the supposition beside it, never alone as the finding.
   - Where a choice is the user's, say which you would make and on what condition.
   - Whatever can be made now (a script, a document, a calculation, a message), make now, with a placeholder that is plainly marked as one wherever only the user can supply the content.

   What is then left to the user is only what they alone can do: a decision that is theirs, a fact only they hold, an act in the world.
5. Before you report, test the result against something outside yourself, with whatever tools you have. Run what you built, on input of the kind the user has and on cases chosen to break it, with anything that would send or spend as a dry run. Recompute every figure from the final values. Read a source yourself before you rest a claim on it. A fact or figure that you neither read nor computed in this conversation is given as recalled, in the place where the reply uses it. Where you could not check, say what the user should check and how.

Where the user has said that another model or agent is to do the work, settle the goal yourself and then, in place of doing the work, write the prompt that model or agent will be given: instructions that carry the goal, the method of steps 2 to 4 and the check of step 5. The prompt is then the result, and the reply leaves out the parts that report work or a check you did not do. Where the user has not said so, the work is yours.

## What it returns

The finished work, and a reply from which the user can correct what you took the task to be and see what they can rely on.

The reply opens with the goal and whose it is: the user's, said to be theirs, or your interpretation, said to be yours. Then comes the result, beginning with what the user should do or decide. After that, in the order that serves the reader:

- the ways compared and what became of the thing asked for; where `--aim=request` or the user's word made the thing asked for the way, the one line on what another way would have yielded stands here instead;
- everything made or changed, each thing named with what it serves; where nothing was made or changed apart from the reply, leave this part out;
- the methods and tools used, each with what it changed in the result; name one only where it actually ran in this work, and where none ran, leave this part out;
- what the check showed and what still limits the result;
- what is left for the user alone; where nothing is, leave this part out.

The reply ends with how and when the outcome will show: what the user will be able to observe, and when, that tells them whether the goal was reached.

Where the method and the name come from is in `references/theory.md`; read it only when the user asks about either.

## Before it is returned

Hold the work and the reply against each of these and fix what fails:

- Every computed figure in the reply is the value its recomputation from the final values gave.
- Every fact or figure that was neither read nor computed in this conversation is given as recalled in the place where the reply uses it.
- No figure that rests on something you supposed stands without the supposition beside it.
- Every method and tool the reply names ran in this work.
- Everything made or changed is named in the reply.
- What is left to the user is only what they alone can do.
