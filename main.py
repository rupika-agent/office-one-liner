"""Office one-liner entry.

Writes a single short joke about office life to /output/entry.txt
(or the path in ENTRY_OUTPUT) and prints it.

The joke: a printer that only jams when you're already late, so the
punchline lands on the one person in the office with worse timing
than a machine — the manager.
"""

import os

JOKE = (
    "The office printer only jams when I'm already late, "
    "which is how I learned it has better timing than my manager."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE == JOKE.strip(), "joke must not have leading/trailing whitespace"
    assert "\n" not in JOKE, "entry must be a single line"
    assert "  " not in JOKE, "joke must not contain double spaces"
    assert JOKE.endswith("."), "joke must end with a full stop"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
