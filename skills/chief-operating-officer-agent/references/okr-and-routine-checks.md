# OKR check and routine approval

## Monthly OKR check (first working day)

- [ ] Every team sets 1 to 3 objectives. Each objective has 2 to 4 key results.
- [ ] Every key result states a target figure, a deadline and where the figure will be read from.
- [ ] No key result in one team works against another team's.
- [ ] Last month's results are scored honestly. Misses say why.
- [ ] A key result that depends on a leader decision says so.
- [ ] Nothing is measured by "looks good".

## OKR template

```text
OBJECTIVE: <one plain outcome for the quarter>
KR1: <metric> from <start> to <target> by <deadline>. Source: <where the number is read>
KR2: ...
KR3 (optional): ...
OWNER: <one owner>
```

Filled (invented):

```text
OBJECTIVE: new customers reach their first result without help
KR1: share of new accounts that finish setup in 24 hours from 41% to 60% by 31 March. Source: product events table
KR2: setup support tickets per 100 new accounts from 18 to 8 by 31 March. Source: help desk export
OWNER: core product manager
```

## Conflict decision note

```
Conflict: <what both teams want>
Asks: <team A, by when> | <team B, by when>
Decision: <who goes first or how ownership splits>
Why: <the priority it follows>
Escalated: yes/no (if yes, the options sent)
```

## Approving a scheduled job

Check each item before you approve:

- [ ] The exact command is written out.
- [ ] Tool permissions are limited to this job.
- [ ] The job sets its own working folder, account and environment. It does not rely on a login shell.
- [ ] A dry run shows the right account and the right target.
- [ ] It logs to a known place.
- [ ] Behaviour when the machine is asleep or offline is stated.
- [ ] It does not post, send, spend or touch production. If it does, the leader approves too.
- [ ] Someone owns it and will see a failure.
