"""One-line entry: the wallet speaks the day after payday.

The joke runs on one connector with two readings. "Curated" first
sounds like a proud, deliberate collection; the inventory that follows
($2.83, a wedding-envelope receipt, a $49 game played for exactly
eleven minutes) reveals the curation was done by spending, not taste.
The exact playtime is the punch, so it sits last with nothing after it.
"""

import os

LINE = (
    "I'm not empty, I'm curated: $2.83, a cousin's wedding-envelope "
    "receipt, and the $49 game you played for exactly eleven minutes."
)


def main() -> None:
    # Bounty cap is 200 characters and exactly one line; fail loudly
    # rather than submit an entry the grader would reject unread.
    assert len(LINE) <= 200, f"entry line is {len(LINE)} chars, cap is 200"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
