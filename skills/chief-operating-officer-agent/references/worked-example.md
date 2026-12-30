# Worked example: six weeks of promises

Invented company and people. Company A is a founder and a part-time developer. The rows are in `examples/promises.csv`
and `examples/fixes.csv` in the repo.

`python3 -I scripts/slips.py promises.csv --fixes fixes.csv --today 2026-05-08` prints:

```text
Promises due 2026-03-28 to 2026-05-08: 20. Kept on the day: 11. Late: 9
WEEKS     03-30 1/3  04-06 1/3  04-13 1/3  04-20 3/4  04-27 2/4  05-04 3/3
OPEN      API sample for Company C: 7 days late and not finished. New day or smaller piece, today
AGAIN     Company C: 4 promises late in 6 weeks. They have noticed. Say so before they do
AGAIN     Company E: 2 promises late in 6 weeks. They have noticed. Say so before they do
CAUSE     waiting: 4 of 9 late, 24 days lost
CAUSE     guess: 3 of 9 late, 21 days lost
CAUSE     forgot: 2 of 9 late, 3 days lost
HELPS     waiting, fixed 2026-04-18 with "Ask on day one, name the default": 3 of 9 promises before, 1 of 11 since. Looks better, which is not proof. Keep it and look again in a month
TOO EARLY forgot, fixed 2026-04-27 with "One list read every morning": 2 of 13 promises before, 0 of 7 since. Wait for 8 on each side
ONE FIX   guess: write down the guess and the real time; quote the real one from the last job like it
```

## What it changed

She would have said "we are always waiting for others". Four late promises did wait and they cost 24 days. But that
has a fix since 18 April: 3 of 9 before, 1 of 11 since. The next one is not waiting. It is her own guesses: three jobs,
seven days late each, all of them code for Company C.

**The one change.** The quote template got a line: "Last job like this took: ___ days". She looks it up before she
types a date. In `fixes.csv`:

```csv
guess,The quote shows how long the last job like it took,2026-05-08
```

**What she did not do.** No fix for "forgot" on top of the one from 27 April. Seven promises since then are too few to
judge.

**The message, the same day.**

```text
DRAFT, not sent
Hi, the API sample was due on 1 May and is not finished. That is the fourth date we missed with you in six weeks.
The reason is on our side: we guessed how long code takes. From now on each date comes from the last job like it.
On that basis you will have the sample on Wednesday 13 May. If you need a part of it sooner, tell me which.
```
