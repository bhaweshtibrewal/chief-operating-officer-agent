# Ops metrics

Six numbers for the weekly review. Each has a formula and a place to read it. With fewer than ten items in a week,
report counts ("2 of 7"), not percentages.

| Metric | Formula | Where to read it |
|---|---|---|
| Cycle time | median of (closed time minus opened time) for tasks closed this week | task log: opened and closed columns |
| Sent-back rate | tasks returned by a reviewer at least once, divided by tasks reviewed | review log or task state history |
| Unowned-task age | for each open task with no owner, now minus opened; report the oldest and the count | task log: owner column empty |
| Escalation age | for each open escalation, now minus escalated; report the oldest and how many are past due | escalation list |
| Missed scheduled runs | expected runs minus runs that logged a start, per job | the scheduler's run history |
| Refusal count | actions refused by a safety check or permission system | the journal or agent hand-back notes |

Rules:

- A number with no link to its source is not reported.
- A refusal is a signal, never a target to push down by routing around it.
- Compare with last week only when the definition did not change.
