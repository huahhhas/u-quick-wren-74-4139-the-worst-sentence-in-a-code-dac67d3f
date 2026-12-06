"""Write the single most painful sentence you could hear in a code review.

Stdlib only, deterministic, no network, no secrets, reads nothing outside
the repo. Writes exactly one line (1-280 chars) to /output/entry.txt,
or to $ENTRY_OUTPUT when set (for local testing).
"""

import os

# The entry: one sentence a reviewer might actually say, 119 chars,
# inside the gate's 1-280 char limit. Do not change the wording.
ENTRY = "I approved this PR after reading twelve lines, and now I'm just hoping nobody asks me what `finalData2` actually holds."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 chars"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
