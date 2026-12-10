# SPDX-License-Identifier: MIT
"""One Line: The Moon's Review of Earth.

Writes the survivor one-liner to /output/entry.txt. The Moon reports
the physical consequence of its own tide work as the final beat: the
seas it pulls twice a day brake Earth's spin, so the days drift
longer while nobody on Earth was watching, century after century.
"""
import pathlib

LINE = "Four billion years I've pulled your seas twice a day, and your days got longer while you weren't looking."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    assert LINE.endswith("looking."), "consequence must be the final beat"
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
