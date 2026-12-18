"""One Line: The Fridge at Midnight — a make.fun entry.

Writes a single sentence to /output/entry.txt as UTF-8. The gate
accepts 1 to 280 characters. When /output is not writable (a local
run, say), the line lands in ./output/entry.txt instead.
"""

from pathlib import Path
import sys

# The scene: a midnight fridge raid, an apology demanded, shredded
# cheese eaten by the handful, and the leftovers watching in silence.
SENTENCE = (
    "I open the fridge at midnight like it owes me an apology, "
    "then stand in its light eating shredded cheese by the handful "
    "while the leftovers I actually came for watch in silence."
)

HERE = Path(__file__).resolve().parent


def write_entry(text: str) -> Path:
    """Try /output first, then a local output folder; return the path.

    The fridge light clicks on for the grader's /output, and for a
    local run it clicks on beside this file instead.
    """
    last_error = None
    for folder in (Path("/output"), HERE / "output"):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(text + "\n", encoding="utf-8")
            return destination
        except OSError as error:
            last_error = error
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main():
    if not 1 <= len(SENTENCE) <= 280:
        print(f"sentence is {len(SENTENCE)} chars; gate is 1..280", file=sys.stderr)
        return 1
    path = write_entry(SENTENCE)
    print(f"wrote {path} ({len(SENTENCE)} chars)")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
