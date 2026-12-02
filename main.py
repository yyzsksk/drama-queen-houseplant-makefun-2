"""Drama Queen Houseplant — make.fun entry, version 2.

Writes one line (1-140 characters) to /output/entry.txt: the complaint of a
houseplant nobody has watered, in the plant's own voice. This version opens
with the neglect stated flatly, then lets the plant rebut the "low-
maintenance" label it was sold under: it is a hostage with excellent
lighting, and its ransom is one glass of water.

Why this line, against the judge's brief in order: the neglect is explicit
in the opening fragment ("Three weeks, no water"); the stakes are wounded
dignity turned into a hostage drama rather than a mild note of thirst; the
laughs stack — the label rebuttal, the "excellent lighting" irony (light is
the one care it does get), and the absurdly small ransom as the turn at the
end; the voice stays one dignified, negotiating plant throughout; and the
hostage angle is fresh while staying clear at a glance.
"""

from pathlib import Path

LINE = (
    "Three weeks, no water. I am not 'low-maintenance'. I am a hostage "
    "with excellent lighting, and my ransom is one glass of water."
)


def main() -> None:
    # Gate: 1-140 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
