# Ops review and incident review templates

## Weekly ops review

```
Ops review, week of <date>
Flow: <closed> closed, <sent back> sent back, <escalated> escalated
Late escalations: <n> (<links>)
Unowned tasks: <n> (<links>)
Hand-offs missing the agreed format: <n> (<links>)
Scheduled jobs that missed a run: <list>
Refusals by safety checks: <each, with what was done instead>
Accounts and machine: <renewals due>, <free disk>, <backup streak>, <stale branches>
Process changes (max 3):
1. <change> in <file>, fixing <failure and where it is recorded>
Needs the leader: <questions with options, or none>
```

### Worked example (invented)

```
Process changes:
1. Every hand-off names the next owner by role, fixing three tasks that sat unclaimed for two days.
   File: ops/handoffs.md.
2. Design reviews close within one working day or go to the lead, fixing a review that blocked a release for a week.
   File: ops/reviews.md.
```

## Post-incident review

```
Incident: <title> | <date and time with zone> | severity <n>
Timeline: <times and events>
Impact: <who or what was affected and for how long>
Cause: <the system reason, never a name>
What stopped it: <action>
Changes: <change> | owner <agent type or team> | file <path>
Evidence: <logs, commits, links>
```

### Worked example (invented)

The nightly backup reported success for nine days while writing empty files, because an access key had expired and
the script ignored the error. Change: the backup checks the size of each file it writes and alerts when a file is
empty. A restore test runs every quarter.

## Done means

- The review is with whoever writes the leader's summary.
- Each change is in its file with a journal line.
- No other file contradicts the new rule.
