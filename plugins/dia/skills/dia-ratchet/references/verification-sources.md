# Outside checks by kind of content

For when no check comes to mind. An outside check rests on something other than your memory or a second look at your own reasoning: a file, a record, the primary source, the run of a tool, a sum worked from the figures in those, or what the user says about their own affairs.

| Kind of content | What checks it |
|---|---|
| Calculations, figures, totals, unit conversions | Take the figures from the file, the record or the source and work the sum again, in code where you can run it. A sum that comes out is settled. A sum worked from figures you remember is not |
| Code | A run, tests, type checking, a linter. Tests you write yourself share your blind spots: prefer existing or user-supplied tests, and say which kind ran |
| Library APIs, versions, config keys | The official documentation, through a lookup tool or fetched |
| Facts, dates, a person's current position, recent events | A web search, then the primary source it leads to |
| Quotations, citations, paper titles and authors | The original, or a bibliographic record (publisher, DOI or library catalogue page). An exact title or number is not checked by how surely it comes to mind |
| Statements about the user's system, code or situation | The files and logs, and what the user said in the conversation |
| Missing requirements | The user's latest instructions |
| Logical leaps | A counterexample built as concrete input and put to a calculation or a run. One you cannot run is no ground for a change: name the leap as open, with the counterexample |
| Style, concision, tone | Criteria the user supplied. Without them it is a matter of taste, and stays as it stands |
| What the user says about their own affairs: requirements, scope, audience, facts about their system or situation that only they can know | It is a check in itself. Where a file, a log or a document in the conversation says otherwise, show both |
| What the user says about the world ("I remember it was from 3.6") | Not a check in itself: look it up as its kind of content asks. A primary source settles it, for the target or against it, and a different primary source from the user is new evidence |

What none of these settles stays as it was and is named, with who or what would settle it.
