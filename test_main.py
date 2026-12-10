import pathlib
import subprocess
import sys

import main as entry

LINE = entry.LINE


def test_gate_chars_and_single_line():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE


def test_moon_voice_and_tide_mechanism():
    low = LINE.lower()
    assert "i've pulled" in low or "i pull" in low
    assert "seas" in low or "tides" in low or "tide" in low
    assert "longer" in low, "consequence (lengthened days) must be named"


def test_consequence_is_final_beat_no_tail():
    assert LINE.endswith("looking."), LINE
    assert "retroreflector" not in LINE.lower()
    assert "credit" not in LINE.lower()
    assert "rent" not in LINE.lower()
    assert "crater" not in LINE.lower()
    assert "leaving" not in LINE.lower(), "farewell-hardware cluster forbidden in redo4"


def test_program_writes_output_file():
    probe = pathlib.Path("/output/entry.txt")
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = probe.read_text(encoding="utf-8")
    assert got.strip() == LINE
    assert got.count(chr(10)) == 1 and got.endswith(chr(10))


if __name__ == "__main__":
    test_gate_chars_and_single_line()
    test_moon_voice_and_tide_mechanism()
    test_consequence_is_final_beat_no_tail()
    test_program_writes_output_file()
    print("all checks passed", len(LINE), "chars")
