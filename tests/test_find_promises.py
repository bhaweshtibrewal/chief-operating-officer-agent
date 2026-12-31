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
