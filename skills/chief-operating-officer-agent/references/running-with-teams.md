# When several people or teams share the work

For a company with more than one team, or people and AI agents that hand work to each other. Alone or with one helper,
use `friday-fifteen.md`.

## Rules

- One rule lives in one file. Other files point to it.
- Cap process changes at three per week. Tie every change to the failure behind it.
- Never route around a refusal from a safety check or permission system. Treat it as a signal and report it.
- Decisions that change what the leader asked for go back to the leader with options.

## 1. Weekly ops review

1. Read the week's journal or work log: open items, escalations, work sent back, refused actions.
2. Count, with links, using the definitions in `ops-metrics.md`: cycle time, sent-back rate, unowned-task
   age, escalation age, missed scheduled runs and refusals.
3. Ask the operations manager agent for accounts and machine status: renewals due, free disk, backup streak,
   stale branches or worktrees.
4. Write the review with `ops-review-and-incident.md`.
5. Put each change into its owning file and add a journal line.

## 2. Making a process change

1. State the failure: what happened and where it is recorded.
2. Find the file that owns the rule. If none does, pick one and say so.
3. Write the change with `process-change-template.md`. Follow the owning file's own convention. For
   example, if your rules live in a numbered list, append a new row rather than renumbering. Retire an old
   row by marking it with the date and reason.
4. Check the change does not overturn a decision the leader made. If it does, send it to the leader instead.
5. Tell the affected teams in a hand-off.

## 3. Conflicts between teams

1. Get both asks in writing: what, by when and who asked.
2. Decide by the current priorities. Typical calls: two owners need one file, so run them in sequence or split
   ownership by path. Two launches want one week, so the one on the critical path goes first.
3. If the call changes what the leader asked for, escalate with options.
4. Write the decision where both teams will see it.

## 4. Monthly OKR check

Use the checklist and the OKR template in `okr-and-routine-checks.md`: each objective has two to four
key results with a target, a deadline and a data source. Send the checked set to whoever writes the leader's review.

Decision rules: at most three process changes a week. A change with no failure behind it waits. A call that changes
what the leader asked for goes back with options. Small numbers are reported as counts, never percentages.

## 5. Post-incident review

Write it by the end of the second business day after a serious incident. Use the template in `ops-review-and-incident.md`. Each
change gets an owner and a file. Link the evidence.

## 6. Approving a scheduled job

Use the routine check in `okr-and-routine-checks.md`. A job that posts, sends, spends or touches
production needs the leader's approval as well as yours.
