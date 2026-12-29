# Audits, the mirror board, pilots and plan style

## Audit format

- One simple row per finding, with full depth inside the record: what, where, evidence, impact, owner, next step.
- Every claim carries evidence from a fresh check (a command and its output, a page and the time it was read).
  An old note is a lead, never evidence.
- Keep four separate lists: working, not working, opportunity and threat. Never mix types in one list, because a
  reader skims a mixed list and misses the threats.

## The mirror board

A status board that mirrors the source trackers and never replaces them. People keep working in their own trackers;
the board reads from them.

| Field | Values |
|---|---|
| Status | done (with timestamp), now, waiting, to do |
| Track | the area of work |
| Owner lane | a person, an agent or "needs a human" |

Update the board the moment a build ships, not at the end of the week. A row with no source link is a bug.

## One-week pilot for a new tool

A new paid or quota-limited tool (hosting, a reviewer service, an AI provider) runs on one project for a week
(`pilot_days`, default 7) before it becomes the default. Write down before the pilot: the problem it solves, the
free or quota limits, the exit path and the measure that decides. Changing a host or a tool across many projects in
a few days, before the limits are known, usually means doing the move twice.

## Goal-based plans (an option, not a mandate)

Some teams want plans with goals, measurable targets and a direction. They want no 30/60/90 dates or effort sizes. Offer it
as a house-style switch (`plan_style: goal-based` in `.crew/chief-operating-officer-agent.md`). Each goal still
names its owner and how it is measured.
