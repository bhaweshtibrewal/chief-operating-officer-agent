"""Tests for find_promises.py: which day a line means, whose words are read and the hard inputs."""
import contextlib
import csv
import datetime as dt
import importlib.util
import io
import os
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("find_promises", ROOT / "skills/chief-operating-officer-agent/scripts/find_promises.py")
fp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fp)
WED = dt.date(2026, 4, 15)
ME = "ana" + "@" + "company-a.example"


def run(files, me=ME, *more):
    said = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        paths = []
        for name, data in files.items():
            p = pathlib.Path(tmp, name)
            p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
            paths.append(str(p))
        out = os.path.join(tmp, "out.csv")
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                rc = fp.main([*paths, "--me", me, "--out", out, *more])
            except SystemExit as stop:
                rc = stop.code
        rows = list(csv.DictReader(open(out, encoding="utf-8", newline=""))) if os.path.exists(out) else []
    return rc, said.getvalue(), rows


def day(text, order=None, said=WED):
    return [d.isoformat() if d else None for d, _ in fp.days_in(text, said, order)]


def test_days_in_seven_languages():
    for text in ("by Friday", "bis Freitag", "vendredi", "el viernes", "na sexta-feira", "venerdì", "op vrijdag"):
        assert day(text) == ["2026-04-17"], text
    for text in ("tomorrow", "morgen", "demain", "mañana", "amanhã", "domani"):
        assert day(text) == ["2026-04-16"], text
    assert day("in 3 days") == ["2026-04-18"] and day("in zwei Wochen") == [] and day("dans 2 semaines") == ["2026-04-29"]
    assert day("next week") == ["2026-04-24"] and day("14 May") == ["2026-05-14"] and day("May 14th, 2027") == ["2027-05-14"]


def test_days_that_are_none():
    for text in ("Guten Morgen", "por la mañana", "version 2.5 is out", "I may send 5 files", "dans mon bureau", "soon", "31 February"):
        assert day(text) in ([], ), text


def test_a_day_with_two_readings_is_marked():
    assert fp.days_in("by 03/05", WED, None)[0][1].startswith("03/05 can be read two ways")
    assert day("by 03/05", "dmy") == ["2026-05-03"] and day("by 05/05") == ["2026-05-05"] and day("am 3.5.") == ["2026-05-03"]
    assert "or a week later" in fp.days_in("on Wednesday", WED, None)[0][1]
    assert "this week or the week after" in fp.days_in("next Friday", WED, None)[0][1]
    assert day("2 January", said=dt.date(2026, 12, 30)) == ["2027-01-02"]


def test_the_sample():
    rc, out, rows = run({"sent.mbox": (ROOT / "examples/sent.mbox").read_bytes()})
    assert rc == 0 and "7 messages read, 6 from you" in out and "company-c" not in out
    got = [(r["due"], r["next_sent"], bool(r["check"])) for r in rows]
    assert got == [("2026-04-17", "2026-04-24", False), ("2026-04-20", "2026-04-21", False), ("2026-05-01", "", False),
                   ("2026-04-30", "2026-04-28", False), ("2026-04-30", "2026-04-28", True), ("2026-05-05", "", True)], got
    assert not any("logo" in r["item"] or "tell me" in r["item"] or "Office" in r["item"] for r in rows)


def test_a_chat():
    chat = '15/04/2026, 10:00 - Ana: I\'ll send it by Friday, "promised"\n15/04/2026, 10:01 - Kim: tomorrow?\n17/04/2026, 9:00 - Ana: here it is\n'
    rc, out, rows = run({"c.txt": chat}, "Ana")
    assert rc == 0 and len(rows) == 1 and rows[0]["due"] == "2026-04-17" and rows[0]["next_sent"] == "2026-04-17" and rows[0]["to"] == "chat 1"
    assert "Kim" not in out and '"promised"' in rows[0]["item"]
    assert run({"c.txt": "03/04/2026, 10:00 - Ana: by Friday\n"}, "Ana")[0] == 2


def test_hard_inputs():
    assert run({"a.txt": ""})[0] == 2
    assert run({"a.txt": "1,234.50\n2026-12-31\n"})[0] == 2
    rc, out, _ = run({"sent.mbox": (ROOT / "examples/sent.mbox").read_bytes()}, "nobody" + "@" + "x.example")
    assert rc == 2 and "none is from" in out
    rc, out, rows = run({"c.txt": "15/04/2026, 10:00 - Ana: thanks\n"}, "Ana")
    assert rc == 1 and "No line with a day" in out and rows == []


def test_the_draft_goes_into_slips():
    spec = importlib.util.spec_from_file_location("slips2", ROOT / "skills/chief-operating-officer-agent/scripts/slips.py")
    slips = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(slips)
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "p.csv")
        with contextlib.redirect_stdout(io.StringIO()):
            assert fp.main([str(ROOT / "examples/sent.mbox"), "--me", ME, "--out", out]) == 0
        good, bad = slips.load(out)
        assert len(good) == 6 and not bad
        with contextlib.redirect_stderr(io.StringIO()):
            try:
                fp.main([str(ROOT / "examples/sent.mbox"), "--me", ME, "--out", out])
                assert False
            except SystemExit as stop:
                assert stop.code == 2


def mail(body, sender=ME, to="kim" + "@" + "b.example", kind="text/plain"):
    return (f"From x Wed Apr 15 10:00:00 2026\nFrom: {sender}\nTo: {to}\nDate: Wed, 15 Apr 2026 10:00:00 +0000\n"
            f"Content-Type: {kind}; charset=utf-8\n\n{body}\n\n")


def test_every_line_of_a_chat_message_is_read():
    chat = ("15/04/2026, 9:00 - Messages are encrypted.\nby Monday\n15/04/2026, 10:00 - Ana: Hi Kim,\nI'll send the plan by Friday\n"
            "15/04/2026, 10:01 - Kim: ok\nI'll pay tomorrow\n15/04/2026, 10:02 - Kim left\nby Sunday\n")
    _, out, rows = run({"c.txt": chat}, "Ana")
    assert "2 messages read, 1 from you" in out and [(r["due"], r["check"]) for r in rows] == [("2026-04-17", "")], (out, rows)
    assert run({"c.txt": "15/04/2026, 10:00 a. m. - Ana: lo mando mañana\n"}, "Ana")[2][0]["due"] == "2026-04-16"


def test_the_first_day_is_the_first_in_the_line():
    assert day("the draft tomorrow and the final on 14 May") == ["2026-04-16", "2026-05-14"]
    assert day("on Friday 24 April") == ["2026-04-24"] and day("Friday, the 24th of April") == ["2026-04-24"] and day("24 April (Friday)") == ["2026-04-24"]
    assert day("by end of day Friday") == ["2026-04-17"] and day("by the end of the day tomorrow") == ["2026-04-16"]
    assert day("by end of day") == ["2026-04-15"] and day("Friday next week") == ["2026-04-24"] and day("tomorrow (Thursday)") == ["2026-04-16"]
    assert day("Friday 03/05") == [None] and day("A by Friday, B on 24 April") == ["2026-04-17", "2026-04-24"]
    assert "round the clock" in fp.days_in("we help you 24/7", WED, None)[0][1]


def test_a_past_day_does_not_hide_the_promise():
    rows = run({"c.txt": "15/04/2026, 10:00 - Ana: As agreed on 14 April, I'll send it by Friday\n15/04/2026, 10:01 - Ana: I sent it on 14 April\n"}, "Ana")[2]
    assert [(r["due"], r["check"]) for r in rows] == [("2026-04-17", "")], rows


def test_only_your_own_mail():
    box = mail("I'll send A by Friday.", "Joana <jo" + ME + ">") + mail("I'll send B by Friday.", "Ana <" + ME.upper() + ">") + mail("I'll send C by Friday.", ME + ".br")
    for me in (ME, "ana"):
        assert ["B" in r["item"] for r in run({"m.mbox": box.replace(ME + ".br", "x" + "@" + "c.example")}, me)[2]] == [True], me
    assert len(run({"m.mbox": box}, ME)[2]) == 1


def test_answers_under_a_quote_lists_and_web_mail():
    under = "On Tue, 14 Apr 2026, Kim wrote:\n> by Monday?\n\nI'll send it by Friday."
    wrapped = "Thanks.\nOn Wed, Apr 15, 2026 at 10:00 AM Kim Long <kim" + "@" + "b.example>\nwrote:\n> by Monday?"
    rows = run({"m.mbox": mail(under) + mail(wrapped) + mail("You will have:\nI'll send\n- the draft by Friday\n- the deck by Monday")
                + mail("<p>I&#39;ll send the&nbsp;file by Friday</p>", kind="text/html")})[2]
    assert [(r["item"], r["due"]) for r in rows] == [("I'll send it by Friday.", "2026-04-17"), ("the draft by Friday", "2026-04-17"),
                                                     ("the deck by Monday", "2026-04-20"), ("I'll send the file by Friday", "2026-04-17")], rows
    assert not rows[-1]["check"]
    assert not run({"c.txt": "15/04/2026, 10:00 - Ana: I’ll send it tomorrow\n"}, "Ana")[2][0]["check"]


def test_a_file_that_gives_nothing_is_named():
    out = run({"a.mbox": mail("I'll send it by Friday."), "c.txt": "15/04/2026, 10:00 - Ana: tomorrow\n"})[1]
    assert "NOT READ  file 2" in out, out
    assert "NOT READ  file 2" in run({"a.txt": "15/04/2026, 10:00 - Ana: tomorrow\n", "b.txt": "notes\n"}, "Ana")[1]
