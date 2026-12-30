# Worked example (invented)

A small software company: six people and about twenty AI agents.

## Weekly ops review (week 45)

Counts from the work log, using `ops-metrics.md`:

| Metric | This week | Last week |
|---|---|---|
| Cycle time (median) | 1.6 days | 2.1 days |
| Sent back | 4 of 19 | 3 of 17 |
| Unowned tasks | 2 (oldest 5 days) | 1 (3 days) |
| Escalations past due | 1 (oldest 4 days) | 0 |
| Missed scheduled runs | 3 (nightly backup report) | 0 |
| Refusals | 2 | 1 |

## Changes (three at most)

1. Nightly backup report missed three runs. Its log says "access denied" since the credentials rotation. Owning file: the scheduled jobs list. After
   text: "A credentials rotation lists every job that uses the credential and reruns each one." Review on day 14.
2. Two unowned tasks came from a meeting with no owner column. Owning file: the meeting notes template. After text adds
   an owner column.
3. One escalation went past due because its owner was away. Owning file: the escalation rules. After text names a
   backup owner.

## Conflict

Marketing and engineering both want release week 47. The pricing page change is on the critical path for the launch,
so engineering goes first; marketing's campaign moves to week 48. This changes no request from the leader, so no
escalation. The decision note goes in both teams' channels.

## Hand-offs

- Operations Manager Agent: add the backup job to the morning check.
- Chief Of Staff Agent: brief the dispatcher on the new rotation rule.
