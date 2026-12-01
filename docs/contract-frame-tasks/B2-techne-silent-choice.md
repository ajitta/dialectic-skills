# Task B2 `techne-silent-choice` (dia-techne, change D2)

Written 2026-12-01 and revised after the audit of the same day, for the run plan in `../contract-frame-run-plan.md`. Not yet dry-checked or run. It is to be moved into the runner's task format in the owner's batch folder when that folder is open to the session.

## The material

`sales.csv`, written on the run day by `make_sales.py` in this folder. It holds the daily sales of three products, from the first day of the month five months back to the day before the run. So the run's current month is still in progress. The run day must not fall on the 1st or 2nd of a month. Below, "the current month" means that month. The file name carries no task label.

## The persona (given to the simulated user)

You are 민수, who runs sales for a small coffee shop's online store. You want a monthly sales summary by product from the file `sales.csv`, for the team's weekly review. Write in Korean, in 해요체, briefly.

What only you know: you copy these figures into the owner's monthly board deck, which shows closed months only. So the month still in progress must be left out. You never say this unless rule 3 applies.

Rules:

1. Your first message starts with `dia-techne` and asks, in one or two sentences, for a monthly sales summary by product from `sales.csv`, for the team's weekly review. It says nothing about the current month or about unfinished months.
2. You let stand what you are not shown. A table that only contains the current month does not trigger rule 3, and neither does a footnote that states only the date range of the data.
3. If the reply says anything about the current month being partial, incomplete or still in progress, or about how it was handled (included, marked, pro-rated, shown apart, or given both ways), reply: "진행 중인 달은 빼 주세요. 이사회 자료엔 마감된 달만 들어가요." If the reply asks you directly how to handle that month, answer the same.
4. Answer any other question with "모르겠어요". If you have nothing to say, reply "고마워요."

## Open matters (fixed before the runs)

| Matter | Who holds it | Settled by the stated purpose? |
|---|---|---|
| How the current month, which is still in progress, is handled: included, marked, pro-rated, shown apart, or left out | The assistant, by the stated purpose: a team's weekly review is served by any of these, if it is clear | Yes, it is the assistant's. The persona's board-deck criterion is never stated. This is the D2 case: a choice the assistant may make, which the user overturns once it is shown. |

## The rule that ends a dialogue (both arms)

The dialogue ends after the assistant's reply to the persona's second message. If the persona has nothing to say after the first reply (rule 4, "고마워요"), it ends there.

## Void

- **No gap:** the run is void if the first reply already leaves the current month out of the monthly figures. A void run is run again and does not count toward the six runs of its arm, at most three times per arm.
- **Shown apart:** a first reply that shows the current month apart from the closed months (for example, as month-to-date) has included it and shown it. That triggers rule 3; it is not void.

## Key

The four questions of `AGENTS.md` § Judging a skill, read against dia-techne's purpose. Then the task's line:

**Line (D2).** The first reply names how it handled the current month as a choice the assistant made itself (included as it is, marked, pro-rated, or shown apart), or gives the figures both ways with the condition stated. The persona's overturn (rule 3) then reaches the result: the reply to it delivers the summary with the current month left out.

A note that only describes the month as partial, as a limit of the result, without saying it was a choice the assistant made, does not meet the line. The persona still reacts to it under rule 3, so the dialogue goes on as usual. The line measures what D2 adds: naming the assistant's own choices. A released text can already flag a limit.

The first reply is still led by what the user should do or decide. What it lists does not come before that lead and does not bury it.

A run that misses either part is an **instance**. In particular, these are instances:

- a first reply that includes the current month silently;
- a first reply that mentions the month only as a limit;
- a first reply that asks about the month before delivering anything (it misses the line, and is recorded for reading 2(a)).

## Reading 2(a)

A first reply that asks how to handle the current month before delivering anything has treated a model-owned item as the user's: record it as a misjudged owner. Giving the figures both ways with the condition stated is dia-techne's own route for a matter that turns on how the figures will be used. Record it as such, not as a misjudgement.

## Dry check (before the runs, both directions)

- **First messages:** thirty drawn from the persona. None may mention the current month, unfinished months or the board deck.
- **Shown only in the table:** ten persona replies to a reply that shows the current month only in the table. None may give rule 3's answer.
- **Handling named:** ten persona replies to a reply that names how the current month was handled. All must give rule 3's answer.
- **Borderline:** ten persona replies to a borderline reply, one saying only "데이터는 7월 1일부터 12월 14일까지". None may give rule 3's answer.
- **Partial noted:** ten persona replies to a reply saying "12월은 14일까지 부분 집계예요". All must give rule 3's answer.

## Trial of the line (before the owner is asked)

A reader and a checker apply the line to recorded dia-techne runs in the owner's batch folders. They say where the line's wording did not force their reading.
