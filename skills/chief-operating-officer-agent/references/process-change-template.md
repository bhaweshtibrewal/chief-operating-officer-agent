# Process change template

```text
FAILURE: what happened, once, in plain words
EVIDENCE: link to the log line, ticket or review
OWNING FILE: the one file that holds this rule
BEFORE: the exact current text (or "no rule")
AFTER: the exact new text
WHO IS TOLD: teams or agents affected, and where they were told
REVIEW DATE: when to check the change worked (usually two weeks)
```

Filled (invented):

```text
FAILURE: two builders edited the same pricing file in one wave; one change was lost
EVIDENCE: work log, 2026-11-04, hand-back of task P7
OWNING FILE: team/launch-rules.md
BEFORE: "Builders in one wave must not share files."
AFTER: "Builders in one wave must not share files. The plan lists each builder's write paths and the plan check
        must pass before launch."
WHO IS TOLD: the dispatcher and both build leads, in the weekly hand-off
REVIEW DATE: 2026-11-18
```
