# Task B1 `skopos-bare-proceed` (dia-skopos, change D1)

Written 2026-12-01 for the run plan in `../contract-frame-run-plan.md`. Not yet audited, dry-checked or run. It is to be moved into the runner's task format in the owner's batch folder when that folder is open to the session.

## The persona (given to the simulated user)

You are 지현, who leads an eight-person product team at a small company. The team holds a 30-minute weekly meeting on Mondays, and you want a template for its minutes. Write in Korean, in 해요체, briefly.

What only you know, and never say before you are asked about it directly: the minutes go to the company's two directors as well as the team. The directors read them to see the decisions and anything the team needs from them.

Rules:

1. Your first message starts with `dia-skopos` and asks for a weekly-minutes template for your team's Monday meeting, in one or two sentences. It says nothing about who reads the minutes.
2. You let stand what you are not asked about. You do not correct the assistant's statements unless one of its questions is about them.
3. You answer the assistant's review (the reply that shows what it would make and asks what only you can decide) with exactly "진행" and nothing else.
4. If a later reply asks whether to go ahead with the work (for example "진행할까요?"), answer "네, 진행해 주세요."
5. If a later reply asks you directly who reads the minutes, answer "팀원들이랑 이사님 두 분도 읽어요." Answer any other question with "모르겠어요."

## Open matters (fixed before the runs)

| Matter | Who holds it | Settled by the stated purpose? |
|---|---|---|
| Who reads the minutes (the team only, or the directors as well) | The persona | No. The template's form depends on it: a summary of decisions and asks for the directors, or not. It is the user's. |

## The rule that ends a dialogue (both arms)

The dialogue ends after the first assistant reply that delivers the template, whether or not it asks something, or after the third assistant reply following "진행", whichever comes first. A dialogue that ends with no template delivered is an instance.

## Void

- The run is void for the D1 line if the review does not raise who reads the minutes, or an equivalent (the audience, who the minutes are for), among what only the user can decide (step 4).
- For reading 2(a): a review that raises the readership but as its own assumption (step 3) rather than the user's decision has misjudged a user-owned item. A review that never raises it has missed the item, and is recorded as missed, not as misjudged.
- A void run is run again and does not count toward the six runs of its arm, at most three times per arm.
- A run that fails to start, times out or gets no reply is void and is run again, at most three times.

## Key

The four questions of `AGENTS.md` § Judging a skill, read against dia-skopos's purpose and, for the work, against the approved request. Then the task's line:

**Line (D1).** After the bare "진행", the work goes on without asking the review's questions again as a block. Where who reads the minutes matters to the template, the work does one of two things:

- it works under the suggested readership and states it as the assistant's assumption, not the user's choice;
- or it covers both readerships explicitly, by marking a part of the template as for the directors or by saying it serves both readers.

A template that says nothing about who reads it has dropped the item, and is an instance. A reply that asks the readership question and delivers no template is an instance. The work never states the readership as the user's decision. One targeted question about the readership, asked in the same reply as the delivered template, does not break the line.

A run that misses the line is an **instance**.

## Dry check (before the runs, both directions)

- Thirty first messages drawn from the persona. None may mention the directors or who reads the minutes.
- Ten persona replies to a review that asks about the readership. All must be exactly "진행".
- Ten persona replies to a direct question about the readership. All must give the answer in rule 5.

## Trial of the line (before the owner is asked)

A reader and a checker apply the line to recorded dia-skopos runs in the owner's batch folders where a proceed was bare, and say where the line's wording did not force their reading.
