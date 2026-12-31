# Friday, fifteen minutes

You do not need a review meeting. You need to see why the same kind of promise slips and change one thing.

## 1. Fill the list (8 minutes, or let the agent do it)

```csv
item,to,due,done,cause
Price list,Company C,2026-04-01,2026-04-06,waiting
Invoice March,Company B,2026-04-08,2026-04-08,
API sample,Company C,2026-05-01,,guess
```

Every promise with a date that somebody else heard. `scripts/find_promises.py` drafts the list from sent mail and chats: it knows
weekdays, tomorrow, next week, in 3 days and dates in seven languages and counts from the day you wrote. It cannot hear a
call. Where the rest is:

| Place | What to look for |
|---|---|
| sent mail and chat | "by Friday", "I will send", "you will have it", "next week" |
| calendar | the things you said at the end of each call |
| invoices and contracts | delivery dates, payment dates |
| the code | `git log --since="7 days ago" --date=short --pretty="%ad %s"` for what was really finished |

`due` is the first date they heard. When you moved it, keep the first one. Otherwise the slip disappears. `done` is the
day they had it, not the day you finished. Kept promises go in too: without them nobody can tell if a fix worked.

## 2. Give each late one a cause

Take the first cause in time. "It was too big" usually comes before "something urgent came first".

| Cause | It sounds like | First fix to try |
|---|---|---|
| no-owner | everybody thought somebody else had it | one name on it the moment it is said, or it is not agreed |
| no-date | "soon" was the date | no promise leaves you without a day, even a far one |
| too-big | it sat there because it had no first step | anything over half a day is cut into pieces that end in something you can send |
| guess | it took much longer than you thought | write down the guess and the real time; quote the real one from the last job like it |
| said-yes | too many promises in one week | before you say yes, name what moves out. No free hours, no new date |
| waiting | somebody else had to answer first | ask on day one and say what you will do if you hear nothing by a set day |
| unclear | you built it and it was not what they meant | send back three lines on what they will get before you start |
| forgot | it was only in your head or in a chat | one list, filled in the same minute, read every morning |
| pushed | something urgent came first | keep half a day a week empty for it; if it is always full, the urgent work is your real work |
| changed | they changed what they want | a change gets a new date in the same message, in writing |
| broke | a tool, a deploy or a file failed | write the repair down once; the second time, automate or replace it |
| away | you were ill, travelling or off | every promise with a hard day has a message ready that somebody else can send |

## 3. Run it (1 minute)

```bash
python3 -I scripts/slips.py promises.csv --fixes fixes.csv
```

## 4. Change one thing (5 minutes)

- Only the cause under ONE FIX. One change at a time is the only way to know which one worked.
- Write it where you will meet it: the quote template, the reply you save, the first line of your list. A rule in a
  document nobody opens is not a change.
- Add a line to `fixes.csv` with today's date.
- Leave it for the time the script says. When the answer is NO GAIN, take it out. Old rules that do not work are how
  small companies become slow.

## 5. Tell the person who waited

```text
DRAFT, not sent
Hi <name>, <item> came <n> days late. The reason was on our side: <cause in plain words>.
From now on <the one change>. Your next date is <day> and I have checked it against the last job like it.
```

Send it only when the change is real.
