"""Tests for slips.py: the count, the one fix, the check of a fix and the hard inputs. Standard library only."""
import contextlib
import importlib.util
import io
import os
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/chief-operating-officer-agent"
SPEC = importlib.util.spec_from_file_location("slips", SKILL / "scripts/slips.py")
slips = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(slips)
HEAD = "item,to,due,done,cause\n"


def run(text, fixes=None, *extra):
    with tempfile.TemporaryDirectory() as tmp:
        path, args = os.path.join(tmp, "p.csv"), []
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
        if fixes is not None:
            args = ["--fixes", os.path.join(tmp, "f.csv")]
            with open(args[1], "w", encoding="utf-8", newline="") as fh:
                fh.write("cause,fix,started\n" + fixes)
        out, err, code = io.StringIO(), io.StringIO(), 0
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = slips.main([path, "--today", "2026-05-08", *args, *extra])
            except SystemExit as stop:
                code = stop.code
        return code, out.getvalue(), err.getvalue()


def test_example_files():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert slips.main([str(ROOT / "examples/promises.csv"), "--fixes", str(ROOT / "examples/fixes.csv"), "--today", "2026-05-08"]) == 0
    text = out.getvalue()
    for part in ("20. Kept on the day: 11. Late: 9", "waiting: 4 of 9 late, 24 days lost", "3 of 9 promises before, 1 of 11 since",
                 "TOO EARLY forgot", "ONE FIX   guess", "Company C: 4 promises late"):
        assert part in text, part


def test_reference_table_and_script_agree():
    text = (SKILL / "references/friday-fifteen.md").read_text(encoding="utf-8")
    assert len(slips.CAUSES) == 12
    for cause, fix in slips.CAUSES.items():
        assert f"| {cause} |" in text and f"| {fix} |" in text, cause


def test_empty_header_only_and_missing_column():
    assert run("")[0] == 2 and "empty" in run("")[2]
    code, out, _ = run(HEAD)
    assert code == 0 and ": 0. Kept" in out and "nothing to fix" in out
    code, _, err = run("item,due\nx,2026-05-01\n")
    assert code == 2 and "done, cause" in err


def test_one_accident_gets_no_rule():
    code, out, _ = run(HEAD + "A,B,2026-05-01,2026-05-03,broke\n")
    assert code == 0 and "ONE FIX   none this week. broke happened once" in out


def test_comma_quote_and_money_in_a_field():
    out = run(HEAD + '"Quote, 1,234.50, ""final""","B, Inc",2026-05-01,,guess\n')[1]
    assert 'Quote, 1,234.50, "final" for B, Inc: 7 days late' in out


def test_bad_dates_and_causes_are_named():
    code, out, _ = run(HEAD + "A,B,01/05/2026,,guess\nC,D,,,guess\nE,F,2026-05-01,2026-05-02,lazy\n")
    assert code == 0 and out.count("NOT READ  line") == 3 and "3 line(s) are not counted" in out and "no-date" in out


def test_late_without_a_cause_is_asked_for():
    assert "NO CAUSE  A: 1 day late" in run(HEAD + "A,B,2026-05-01,2026-05-02,\n")[1]


def test_a_fix_that_does_nothing_is_called_out():
    before = "".join(f"a{i},B,2026-04-{i:02d},2026-04-{i + 2:02d},guess\n" for i in range(1, 9))
    after = "".join(f"b{i},B,2026-04-{i:02d},2026-04-{i + 2:02d},guess\n" for i in range(20, 28))
    out = run(HEAD + before + after, "guess,Try harder,2026-04-19\n")[1]
    assert "NO GAIN" in out and "Replace it" in out
    assert "needs a cause from the list and a past date" in run(HEAD + before, "guess,x,2027-01-01\n")[1]


def test_one_accident_does_not_hide_a_cause_that_comes_back():
    rows = "D,z,2026-04-10,2026-05-05,broke\n" + "".join(f"{i},x,2026-05-01,2026-05-05,guess\n" for i in "ABC")
    out = run(HEAD + rows)[1]
    assert "CAUSE     broke: 1 of 4 late, 25 days lost" in out and "ONE FIX   guess: " in out, out


def test_the_newest_fix_decides_in_any_order():
    rows = "".join(f"a{i},B,2026-04-{i:02d},2026-04-{i + 2:02d},guess\n" for i in range(1, 28))
    old, new = "guess,Try harder,2026-04-12\n", "guess,Quote the real time,2026-04-26\n"
    for fixes in (old + new, new + old):
        out = run(HEAD + rows, fixes)[1]
        assert "TOO EARLY guess" in out and "ONE FIX   none this week. The causes above" in out, out
