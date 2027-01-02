#!/usr/bin/env python3
"""Why do your promises slip, what is the one fix and did the last fix work? Reads one or two small CSV files. No network.

Usage:
    python3 -I slips.py promises.csv [--fixes fixes.csv] [--weeks 6] [--today 2026-12-31]

promises.csv  item, to, due, done, cause    done stays empty while it is open. Dates are written 2026-12-31
fixes.csv     cause, fix, started           one line for each change you made
Causes: no-owner, no-date, too-big, guess, said-yes, waiting, unclear, forgot, pushed, changed, broke, away

It counts the promises due in the last --weeks weeks, says which cause costs the most days and prints the first fix to
try. For a fix you already made it compares the time before with the time since. With few promises it says so: a count
of 2 against 1 is not a result. Reads only. Exit code 0 when it ran, 2 when it could not read a file.
"""
import argparse
import collections
import csv
import datetime as dt
import io
import sys

TOOL = "slips"
PROMISES = {"item": ("item", "promise", "what"), "to": ("to", "who", "promised to"), "due": ("due", "due date"),
            "done": ("done", "done on", "finished"), "cause": ("cause", "why")}
FIXES = {"cause": ("cause",), "fix": ("fix", "change"), "started": ("started", "since", "date")}
CAUSES = {
    "no-owner": "one name on it the moment it is said, or it is not agreed",
    "no-date": "no promise leaves you without a day, even a far one",
    "too-big": "anything over half a day is cut into pieces that end in something you can send",
    "guess": "write down the guess and the real time; quote the real one from the last job like it",
    "said-yes": "before you say yes, name what moves out. No free hours, no new date",
    "waiting": "ask on day one and say what you will do if you hear nothing by a set day",
    "unclear": "send back three lines on what they will get before you start",
    "forgot": "one list, filled in the same minute, read every morning",
    "pushed": "keep half a day a week empty for it; if it is always full, the urgent work is your real work",
    "changed": "a change gets a new date in the same message, in writing",
    "broke": "write the repair down once; the second time, automate or replace it",
    "away": "every promise with a hard day has a message ready that somebody else can send",
}
ENOUGH = 8  # promises due since a fix before its result says anything. A rule of thumb

def fail(message):
    print(f"{TOOL}: {message}", file=sys.stderr)
    raise SystemExit(2)


def read_table(path, wanted, required, search_rows=1):
    """Rows of a CSV as dicts with lower-case keys, each with its line number under "_line".

    `wanted` maps a field to the header names it may have. Handles commas, semicolons and tabs, quoted fields and
    the byte order mark spreadsheets add. Stops with a clear message instead of guessing at a missing column.
    """
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError as err:
        fail(f"cannot open {path}: {err.strerror}")
    text = None
    for enc in (["utf-16"] if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ["utf-8-sig", "cp1252"]):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    if text is None:
        fail(f"{path} is not a text file. Save it as CSV first")
    if not text.strip():
        fail(f"{path} is empty")
    sample = "\n".join(text.splitlines()[:max(search_rows, 5)])
    delim = max(",;\t", key=sample.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delim)
    head, cols, seen, rows = None, {}, [], []
    for row in reader:
        if not any(c.strip() for c in row):
            continue
        if head is None:
            names = [c.strip().lower().replace("_", " ") for c in row]
            seen.append(", ".join(n for n in names if n)[:90])
            cols = {}
            for field, options in wanted.items():
                hit = next((names.index(o) for o in options if o in names), None)
                if hit is not None:
                    cols[field] = hit
            if all(f in cols for f in required):
                head = names
            elif len(seen) >= search_rows:
                missing = [f for f in required if f not in cols]
                fail(f"{path} has no column for: {', '.join(missing)}. The header read was: {seen[0]}")
            continue
        out = {f: (row[i].strip() if i < len(row) else "") for f, i in cols.items()}
        out["_line"] = reader.line_num
        rows.append(out)
    if head is None:
        fail(f"{path} has no header row with: {', '.join(required)}. The first line read was: {seen[0]}")
    return rows


def iso_day(value):
    """A date written 2026-12-31, or None. Other styles are reported, never guessed."""
    try:
        return dt.date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def day_arg(value):
    day = iso_day(value)
    if day is None:
        raise argparse.ArgumentTypeError(f"{value!r} is not a date like 2026-12-31")
    return day


def days(number):
    return f"{number} day" + ("" if number == 1 else "s")


def load(path):
    good, bad = [], []
    for row in read_table(path, PROMISES, ("item", "due", "done", "cause")):
        due, done, cause = iso_day(row["due"]), iso_day(row["done"]), row["cause"].lower().replace(" ", "-")
        if due is None or (row["done"] and done is None):
            wrong = row["due"] if due is None else row["done"]
            bad.append(f"line {row['_line']} {row['item'][:40]}: {wrong!r} is not a date like 2026-12-31" if wrong
                       else f"line {row['_line']} {row['item'][:40]}: no due date. A promise with no day is a slip of its own: no-date")
        elif cause and cause not in CAUSES:
            bad.append(f"line {row['_line']} {row['item'][:40]}: cause {row['cause']!r} is not in the list")
        else:
            good.append(dict(item=row["item"].rstrip(".?!"), to=row.get("to") or "", due=due, done=done, cause=cause))
    return good, bad


def slipped(p, today):
    """Days late so far. 0 when it was kept or is not due yet."""
    return max(0, ((p["done"] or today) - p["due"]).days)


def fix_result(rows, cause, started, today):
    def part(some):
        return sum(slipped(p, today) > 0 and p["cause"] == cause for p in some), len(some)
    before, after = part([p for p in rows if p["due"] < started]), part([p for p in rows if started <= p["due"] <= today])
    text = f"{before[0]} of {before[1]} promises before, {after[0]} of {after[1]} since"
    if after[1] < ENOUGH or before[1] < ENOUGH:
        return "TOO EARLY", text + f". Wait for {ENOUGH} on each side"
    old, new = before[0] / before[1], after[0] / after[1]
    if new <= old / 2:
        return "HELPS", text + ". Looks better, which is not proof. Keep it and look again in a month"
    return "NO GAIN", text + (". Take it out and try something else" if new >= old else ". Not halved. Change it or give it two more weeks")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("promises")
    ap.add_argument("--fixes", help="CSV of the changes you made: cause, fix, started")
    ap.add_argument("--weeks", type=int, default=6, help="how far back to count (default 6)")
    ap.add_argument("--today", type=day_arg, default=None)
    args = ap.parse_args(argv)
    if args.weeks < 1:
        fail("--weeks must be 1 or more")
    today = args.today or dt.date.today()
    rows, bad = load(args.promises)
    start = today - dt.timedelta(days=7 * args.weeks)
    window = [p for p in rows if start < p["due"] <= today]
    late = [p for p in window if slipped(p, today)]
    kept = [p for p in window if p["done"] and p["done"] <= p["due"]]
    print(f"Promises due {start + dt.timedelta(days=1)} to {today}: {len(window)}. Kept on the day: {len(kept)}. Late: {len(late)}")
    by_week = collections.OrderedDict()
    for p in sorted(window, key=lambda p: p["due"]):
        monday = p["due"] - dt.timedelta(days=p["due"].weekday())
        k, n = by_week.get(monday, (0, 0))
        by_week[monday] = (k + (p in kept), n + 1)
    if by_week:
        print("WEEKS     " + "  ".join(f"{m.strftime('%m-%d')} {k}/{n}" for m, (k, n) in by_week.items()))
    for p in sorted((p for p in rows if not p["done"] and p["due"] < today), key=lambda p: p["due"]):
        print(f"OPEN      {p['item']}{' for ' + p['to'] if p['to'] else ''}: {days(slipped(p, today))} late and not finished. "
              + ("Cut it, hand it over or say no" if slipped(p, today) > 14 else "New day or smaller piece, today"))
    for p in late:
        if not p["cause"]:
            print(f"NO CAUSE  {p['item']}: {days(slipped(p, today))} late. Which of the {len(CAUSES)} causes?")
    people = collections.Counter(p["to"] for p in late if p["to"])
    for who, count in people.most_common():
        if count > 1:
            print(f"AGAIN     {who}: {count} promises late in {args.weeks} weeks. They have noticed. Say so before they do")
    fixes, newest, causes = {}, {}, collections.defaultdict(list)
    for p in late:
        if p["cause"]:
            causes[p["cause"]].append(slipped(p, today))
    order = sorted(causes, key=lambda c: (-sum(causes[c]), -len(causes[c]), c))
    for cause in order:
        print(f"CAUSE     {cause}: {len(causes[cause])} of {len(late)} late, {days(sum(causes[cause]))} lost")
    if args.fixes:
        for row in read_table(args.fixes, FIXES, ("cause", "fix", "started")):
            cause, began = row["cause"].lower().replace(" ", "-"), iso_day(row["started"])
            if cause not in CAUSES or began is None or began > today:
                bad.append(f"fixes line {row['_line']}: needs a cause from the list and a past date like 2026-12-31")
                continue
            word, text = fix_result(rows, cause, began, today)
            if began >= newest.get(cause, began):
                fixes[cause], newest[cause] = word, began
            print(f"{word:<9} {cause}, fixed {began} with \"{row['fix']}\": {text}")
    if not order:
        print("No late promise with a cause, so there is nothing to fix from this list")
    else:
        free = [c for c in order if fixes.get(c) not in ("TOO EARLY", "HELPS")]
        pick = next((c for c in free if len(causes[c]) > 1), free[0] if free else None)
        if pick is None:
            print("ONE FIX   none this week. The causes above have a fix already. Give it time")
        elif len(causes[pick]) < 2:
            print(f"ONE FIX   none this week. {pick} happened once. A rule for one accident costs more than the accident")
        elif fixes.get(pick) == "NO GAIN":
            print(f"ONE FIX   {pick}: the first fix did not work. Replace it, do not add a second one")
        else:
            print(f"ONE FIX   {pick}: {CAUSES[pick]}")
    for line in bad:
        print(f"NOT READ  {line}")
    if bad:
        print(f"{len(bad)} line(s) are not counted above")
    return 0


if __name__ == "__main__":
    sys.exit(main())
