"""Write the alarm clock's one-line text after the fifth snooze."""

from pathlib import Path

ENTRY = (
    "Snooze five. Last night: 'No excuses.' This morning: "
    "surrendering to a blanket, fearing the cold floor, "
    "dodging a 9 a.m. meeting."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    # The gate accepts one line of 1-139 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 139
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
