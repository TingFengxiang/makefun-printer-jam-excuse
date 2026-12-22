"""One-line excuse entry: the printer jammed again.

Writes the judged line to /output/entry.txt.
"""
import os

GRIEVANCE = (
    "I jammed on page 2 of your visa form because page 1 called my cyan "
    "'low' for the ninth month, "
)
MOTIVE = "and I wanted you to feel a deadline panic too."
LINE = GRIEVANCE + MOTIVE


def emit_entry() -> None:
    """Write LINE to the judged sink and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    emit_entry()
