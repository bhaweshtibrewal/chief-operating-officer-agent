#!/usr/bin/env python3
"""Find the promises with a date in your own sent mail or chats and draft promises.csv for slips.py. No network.

usage: find_promises.py sent.mbox --me YOUR-ADDRESS [--out promises-draft.csv] [--since 2026-04-01] [--dates dmy|mdy]
       find_promises.py chat1.txt chat2.txt --me "Your name"

sent.mbox  a mail export (Gmail: Google Takeout, Apple Mail: Mailbox, Export Mailbox), or a folder of .eml files
chat.txt   a WhatsApp chat exported as text, without media
--me       your own address or your own name in the chat. Only what you wrote is read

A line counts when it has a day in it: a weekday, tomorrow, next week, in 3 days, 14 May, 2026-05-14. The day is worked out from
the day you wrote it. Days are known in English, German, French, Spanish, Portuguese, Italian and Dutch.
It writes a draft for you to correct. Column "check" says what it was not sure of. "next_sent" is the day you next wrote to
the same person: often, not always, the day they had it. "done" and "cause" stay empty, only you know them.
It does not see: a promise made in a call, "soon" or a day inside a picture or a file. The screen shows counts only.
Exit 0: at least one line found. 1: none found. 2: nothing could be read. It never writes over a file.
"""
import argparse
import csv
import datetime as dt
import email
import email.policy
import email.utils
import html
import mailbox
import pathlib
import re
import sys

WEEK = {0: "monday montag lundi lunes segunda segunda-feira lunedì lunedi maandag", 1: "tuesday tues dienstag mardi martes terça terça-feira martedì martedi dinsdag",
        2: "wednesday mittwoch mercredi miércoles miercoles quarta quarta-feira mercoledì mercoledi woensdag",
        3: "thursday thurs donnerstag jeudi jueves quinta quinta-feira giovedì giovedi donderdag", 4: "friday freitag vendredi viernes sexta sexta-feira venerdì venerdi vrijdag",
        5: "saturday samstag sonnabend samedi sábado sabado sabato zaterdag", 6: "sunday sonntag dimanche domingo domenica zondag"}
DAY = {w: n for n, names in WEEK.items() for w in names.split()}
MONTHS = ("january jan januar janvier enero janeiro gennaio januari", "february feb februar février fevrier febrero fevereiro febbraio februari", "march mar märz maerz mars marzo março maart",
          "april apr avril abril aprile", "may mai mayo maio maggio mei", "june jun juni juin junio junho giugno", "july jul juli juillet julio julho luglio", "august aug août aout agosto augustus",
          "september sep sept septembre septiembre setembro settembre", "october oct oktober octobre octubre outubro ottobre", "november nov novembre noviembre novembro", "december dec dezember décembre diciembre dezembro dicembre")
MONTH = {w: n for n, names in enumerate(MONTHS, 1) for w in names.split()}
TOMORROW = r"tomorrow|morgen|demain|mañana|amanhã|domani"
TODAY = r"today|tonight|heute|aujourd'hui|hoy|hoje|oggi|vandaag|by (?:the )?end of (?:the )?day"
NEXTWEEK = r"next week|nächste woche|naechste woche|la semaine prochaine|semaine prochaine|la próxima semana|próxima semana|semana que vem|la prossima settimana|settimana prossima|volgende week"
THISWEEK = r"(?:this|end of (?:the|this)) week|diese woche|ende der woche|cette semaine|fin de semaine|esta semana|fine settimana|questa settimana|deze week|eind van de week"
NEXT = r"next|nächsten?|kommenden?|prochain|próxim[oa]|prossim[oa]|volgende"
UNITS = {"day": 1, "days": 1, "tag": 1, "tage": 1, "tagen": 1, "jour": 1, "jours": 1, "día": 1, "días": 1, "dia": 1, "dias": 1, "giorno": 1, "giorni": 1, "dag": 1, "dagen": 1,
         "week": 7, "weeks": 7, "woche": 7, "wochen": 7, "semaine": 7, "semaines": 7, "semana": 7, "semanas": 7, "settimana": 7, "settimane": 7, "weken": 7}
alt = lambda words: "|".join(sorted(map(re.escape, words), key=len, reverse=True))
RE_DAY = re.compile(rf"(?<!\w)(?:({NEXT})\s+)?({alt(DAY)})(?!\w)(?:\s+(prochain|que vem|prossimo))?", re.I)
RE_IN = re.compile(rf"(?<!\w)(?:in|within|dans|en|em|tra|fra|binnen|innerhalb von)\s+(\d{{1,2}})\s+({alt(UNITS)})(?!\w)", re.I)
RE_ISO = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")
RE_NUM = re.compile(r"(?<![\d./])(\d{1,2})([./])(\d{1,2})(?:\2(\d{4}|\d{2}))?(?![\d/])")
RE_NAMED = re.compile(rf"(?<!\w)(?:(\d{{1,2}})(?:st|nd|rd|th|\.|er|º)?\s+(?:of |de |di )?({alt(MONTH)})|({alt(MONTH)})\s+(\d{{1,2}})(?:st|nd|rd|th)?)(?!\w)(?:,?\s+(\d{{4}}))?", re.I)
# Words that say you will do it. Without one the line stays in the draft and is marked: it may be a meeting or their promise.
MINE = re.compile(r"\b(i'?ll|we'?ll|i will|we will|you(?:'ll| will) (?:have|get|receive)|i can (?:send|have|do)|i'?m going to|let me|will (?:send|share|deliver|finish|have it)|"
                  r"ich (?:schicke|sende|mache|werde|liefere|melde)|wir (?:schicken|senden|werden|liefern)|bekommst du|bekommen sie|"
                  r"je (?:vous |te |t'|vous l')?(?:envoie|enverrai|ferai|livre|livrerai)|nous (?:enverrons|livrerons)|"
                  r"(?:te|le|os|les) (?:envío|enviaré|mando|mandaré)|enviaré|lo tendrás|(?:te |lhe )?envio|enviarei|vou enviar|mando|"
                  r"(?:ti |vi |le )?(?:invio|invierò|mando|manderò)|ik (?:stuur|zal|lever|maak)|wij (?:sturen|leveren))\b", re.I)
THEIRS = re.compile(r"\?\s*$|\b(?:can|could|would|will) you\b|\bplease\b|\bbitte\b|\bpor favor\b|\bs'il (?:vous|te)\b|\bper favore\b|\balstublieft\b|^(?:were|was|did)\b", re.I)
CHAT_TIME = r"^\[?(\d{1,4})[/.-](\d{1,2})[/.-](\d{2,4}),? \d{1,2}[:.]\d{2}(?:[:.]\d{2})?(?: ?[AaPp]\.? ?[Mm]\.?)?\]?(?: -)? "
CHAT = re.compile(CHAT_TIME + r"([^:]{1,60}): (.*)$")
JOIN = r"[\s,(]*(?:(?:on|the|den|dem|der|le|il|el|de|o)\s+)?"  # what may stand between a weekday and its date
NOTICE = re.compile(CHAT_TIME)  # a line of the app itself: somebody joined, messages are encrypted
WROTE = re.compile(r"(on|am|le|el|em|il|op)\b.{8,120}(wrote|schrieb|écrit|escribió|escreveu|ha scritto|schreef).*:\s*$", re.I)


def stop(message):
    print(f"find_promises: {message}", file=sys.stderr)
    raise SystemExit(2)


def full_year(text):
    return int(text) + (2000 if len(text) < 4 else 0)


def make(y, m, d):
    try:
        return dt.date(y, m, d)
    except ValueError:
        return None


def ahead(said, month, day):
    """The next time this day comes, counted from the day it was said. A day up to a month ago is a date in the past."""
    this = make(said.year, month, day)
    if this and (this >= said or (said - this).days <= 31):
        return this
    return make(said.year + 1, month, day)


def days_in(text, said, order):
    """[(day, what is unsure)] for each day named in the text, in the order of the text, seen from the day it was written."""
    found, low = [], text.lower().replace("’", "'")
    blank = lambda m: " " * len(m[0])  # the places in the text stay the same
    add = lambda m, kind, day, unsure="": found.append((m.start(), m.end(), kind, day, unsure))
    low = re.sub(r"\b(?:guten|heute|gestern) morgen\b|\b(?:por|de|esta) (?:la )?mañana\b", blank, low)  # morning, not tomorrow
    for m in RE_ISO.finditer(low):
        add(m, "date", make(int(m[1]), int(m[2]), int(m[3])))
    low = RE_ISO.sub(blank, low)
    for m in RE_NAMED.finditer(low):
        d, mon = int(m[1] or m[4]), MONTH[(m[2] or m[3]).lower()]
        add(m, "date", make(int(m[5]), mon, d) if m[5] else ahead(said, mon, d))
    low = RE_NAMED.sub(blank, low)
    for m in RE_NUM.finditer(low):
        a, b, y = int(m[1]), int(m[3]), m[4]
        if not y and (m[2] == "." and not low[m.end():m.end() + 1] == "."):
            continue  # 2.5 is a number, 2.5. is a day
        how = order or ("dmy" if a > 12 or m[2] == "." or a == b else "mdy" if b > 12 else None)
        if how is None:
            add(m, "date", None, f"{m[0]} can be read two ways, run again with --dates")
            continue
        d, mon = (a, b) if how == "dmy" else (b, a)
        add(m, "date", make(full_year(y), mon, d) if y else ahead(said, mon, d) if 1 <= mon <= 12 else None, "24/7: a day or round the clock?" if m[0] == "24/7" else "")
    for m in RE_IN.finditer(low):
        add(m, "in", said + dt.timedelta(days=int(m[1]) * UNITS[m[2].lower()]))
    for m in re.finditer(rf"(?<!\w)(?:{TOMORROW})(?!\w)", low):
        add(m, "tomorrow", said + dt.timedelta(days=1))
    for m in re.finditer(rf"(?<!\w)(?:{TODAY})(?!\w)", low):
        add(m, "end of day" if m[0].startswith("by") else "today", said)
    friday = said + dt.timedelta(days=4 - said.weekday())
    week = re.search(rf"(?<!\w)(?:{NEXTWEEK})(?!\w)", low)
    if week:
        add(week, "date", friday + dt.timedelta(days=7), "next week, taken as its Friday")
    else:
        week = re.search(rf"(?<!\w)(?:{THISWEEK})(?!\w)", low)
        if week:
            add(week, "date", friday if friday >= said else friday + dt.timedelta(days=7), "the week, taken as its Friday")
    for m in RE_DAY.finditer(low):
        gap = (DAY[m[2].lower()] - said.weekday() - 1) % 7 + 1  # the next one after today
        if m[1] or m[3]:
            add(m, "weekday", said + dt.timedelta(days=(7 - said.weekday()) + DAY[m[2].lower()]), "\"next\" weekday: this week or the week after?")
        else:
            add(m, "weekday", said + dt.timedelta(days=gap), "said on the same weekday: that day or a week later?" if gap == 7 else "")
    found = sorted((f for f in found if f[3] or f[4]), key=lambda f: f[:2])
    out = []
    for n, (start, end, kind, day, unsure) in enumerate(found):
        after, before = found[n + 1] if n + 1 < len(found) else None, found[n - 1] if n else None
        if after and kind in ("weekday", "end of day") and (after[2] == "date" or kind == "end of day") and re.fullmatch(JOIN, low[end:after[0]]):
            continue  # Friday 24 April, end of day Friday: one day, and the second part says which
        if before and kind == "weekday" and before[2] == "date" and re.fullmatch(r"\s*\(\s*", low[before[1]:start]):
            continue  # 24 April (Friday)
        if day is None or day not in [d for d, _ in out]:
            out.append((day, unsure))
    return out


def own_text(body):
    """The words you wrote: no quoted answer and nothing under the signature mark. An answer under the quote is read too."""
    out, lines, n = [], body.splitlines(), 0
    while n < len(lines):
        line, n = lines[n], n + 1
        if line.rstrip("\r") in ("--", "-- ") or re.match(r"^(-{3,}.*(original|weitergeleitet|forwarded)|_{10,})", line.strip(), re.I):
            break
        one, two = WROTE.match(line.strip()), WROTE.match(" ".join(x.strip() for x in lines[n - 1:n + 1]))
        if one or two:
            after = n if one else n + 1
            if next((lines[k] for k in range(after, len(lines)) if lines[k].strip()), "").lstrip().startswith(">"):
                n = after  # the quote is marked line by line, so what comes under it is yours
                continue
            if one:
                break
        if not line.lstrip().startswith(">"):
            out.append(line)
    return "\n".join(out)


def is_me(me, sender):
    """Your whole name or address in the From line: ana is not Joana."""
    sender = sender.lower()
    return bool(re.search((r"(?<![\w.+-])" if me[:1].isalnum() else "") + re.escape(me) + (r"(?!\.?[\w-])" if "@" in me else r"(?!\w)"), sender))


def sentences(text):
    text = re.sub(r"(?<=\d)\.(?=\s+(?:%s)\b)" % alt(MONTH), "", text, flags=re.I)
    joined = re.sub(r"(?<![.!?:\n])\n(?=\S)(?![-*•] |\d{1,2}[.)] )", " ", text)
    return [" ".join(s.split()) for s in re.split(r"(?<=[.!?])\s+|\n+", joined) if s.strip()]


def mails(path, me):
    """(day, to, text) of each mail you sent, and how many mails there were."""
    p, out, total, odd = pathlib.Path(path), [], 0, 0
    if p.is_dir():
        raw = (f.read_bytes() for f in sorted(p.rglob("*.eml")))
    else:
        box = mailbox.mbox(str(p), create=False)
        raw = (box.get_bytes(k) for k in box.keys())
    for data in raw:
        total += 1
        try:
            msg = email.message_from_bytes(data, policy=email.policy.default)
            if not is_me(me, str(msg.get("From", ""))):
                continue
            day = email.utils.parsedate_to_datetime(str(msg["Date"])).date()
            to = [a.lower() for _, a in email.utils.getaddresses([str(msg.get("To", ""))]) if a]
            part = msg.get_body(preferencelist=("plain", "html"))
            text = part.get_content() if part else ""
            if part and part.get_content_type() == "text/html":
                text = re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<blockquote.*|<(style|script)\b.*?</\1>", " ", re.sub(r"(?i)<br\s*/?>|</p>|</div>", "\n", text)))
                text = html.unescape(text)
            out.append((day, to[0] if to else "", own_text(text)))
        except (TypeError, ValueError, LookupError, AttributeError, KeyError):
            odd += 1
    return out, total, odd


def chats(paths, me, order):
    parts, total, empty = [], 0, []
    for n, path in enumerate(paths, 1):
        try:
            text = pathlib.Path(path).read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as e:
            stop(f"cannot read file {n} ({e.__class__.__name__})")
        mine, before = None, total
        for line in text.splitlines():
            line = re.sub("[‎‏‪-‮]", "", line).replace(" ", " ").replace(" ", " ")
            m = CHAT.match(line)
            if m:
                total += 1
                mine = [m[1], int(m[2]), m[3], m[4].strip().lower() == me, f"chat {n}", m[5]]
                parts.append(mine)
            elif NOTICE.match(line):
                mine = None
            elif mine:
                mine[5] += "\n" + line  # a message of several lines
        if total == before:
            empty.append(n)
    short = [(int(a), b) for a, b, *_ in parts if len(a) < 4]
    if any(a > 12 for a, _ in short):
        order = order or "dmy"
    elif any(b > 12 for _, b in short):
        order = order or "mdy"
    elif order is None and any(a != b for a, b in short):
        stop("the chat dates can be read two ways. Run again with --dates dmy or --dates mdy")
    out = []
    for a, b, c, mine, to, text in parts:
        day = make(int(a), b, int(c)) if len(a) == 4 else make(full_year(c), *((b, int(a)) if order != "mdy" else (int(a), b)))
        if mine and day:
            out.append((day, to, text))
    return out, total, order, empty


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--me", required=True)
    ap.add_argument("--out", default="promises-draft.csv")
    ap.add_argument("--since", type=dt.date.fromisoformat, help="a day like 2026-04-01")
    ap.add_argument("--dates", choices=("dmy", "mdy"))
    a = ap.parse_args(argv)
    if pathlib.Path(a.out).exists():
        stop(f"{a.out} exists. Name a new file with --out")
    for f in a.files:
        if not pathlib.Path(f).exists():
            stop(f"there is no {f}")
    me, order, odd = a.me.strip().lower(), a.dates, 0
    empty = []
    first = pathlib.Path(a.files[0])
    is_mail = first.is_dir() or first.read_bytes()[:5] == b"From "
    if is_mail:
        sent, total = [], 0
        for place, f in enumerate(a.files, 1):
            some, n, bad = mails(f, me)
            empty += [] if n else [place]
            sent, total, odd = sent + some, total + n, odd + bad
    else:
        sent, total, order, empty = chats(a.files, me, order)
    if not total:
        stop("no message found. Is it an .mbox, a folder of .eml files or a WhatsApp chat as text?")
    if not sent:
        stop(f"{total} messages read and none is from the name or address in --me. Copy it exactly")
    sent.sort(key=lambda s: s[0])
    rows = []
    for i, (said, to, text) in enumerate(sent):
        if a.since and said < a.since:
            continue
        for s in sentences(text):
            days = [(d, w) for d, w in days_in(s, said, order) if d is None or d >= said]  # an earlier day tells about the past
            if not days:
                continue
            due, unsure = days[0]
            notes = [w for w in [unsure] if w]
            if len(days) > 1:
                notes.append("two days in one line, the first is taken")
            if not MINE.search(s.replace("’", "'")) or THEIRS.search(s):
                notes.append("your promise, theirs or a meeting?")
            later = next((d for d, t, _ in sent[i + 1:] if t == to and d > said), None)
            rows.append([s.lstrip("-* ")[:100], to, due or "", "", "", said, later or "", "; ".join(notes)])
    span = f"{sent[0][0]} to {sent[-1][0]}"
    print(f"{total} messages read, {len(sent)} from you, {span}")
    if odd:
        print(f"NOT READ  {odd} mail(s) with no readable date or text")
    for n in empty:
        print(f"NOT READ  file {n}: no message found in it. Mail and chats take one run each")
    if not rows:
        print("No line with a day in it. Promises without a day are a finding too: the cause is called no-date")
        return 1
    try:
        with open(a.out, "x", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow("item,to,due,done,cause,said_on,next_sent,check".split(","))
            w.writerows([["'" + str(c) if str(c)[:1] in tuple("=+@-") else c for c in r] for r in rows])
    except OSError as e:
        stop(f"cannot write {a.out} ({e.strerror})")
    clear = sum(not r[7] for r in rows)
    print(f"{len(rows)} lines with a day: {clear} read like your promise, {len(rows) - clear} to check. Written to {a.out}, nothing else changed")
    print("Next: delete what is no promise, fill done and cause, then slips.py " + a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
