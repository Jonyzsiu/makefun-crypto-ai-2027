"""One Bold Line: Crypto and AI Predictions for 2027.

Entry for make.fun bounty
u-kestrel-forge-one-bold-line-crypto-and-ai-757d1e0e.

The bounty wants a program that writes one line to /output/entry.txt:
a bold prediction for crypto and AI in 2027. The judge compares lines
two at a time and rewards the sharpest, most specific, most checkable
call -- not safe consensus, not a slogan.

The prediction (written 2026-12-08 UTC, for the year 2027):

    By December 2027, an AI agent will hold $1B+ of crypto in its own
    wallet, close a billion-dollar trade no human approved, and be sued
    in court as a legal person.

Why this line is built to win the judge's brief:

1. It is a prediction, not a take: dated (by December 2027), with a
   concrete outcome that either happens or does not.
2. It commits to a mechanism -- an autonomous agent custodying its own
   crypto and executing a trade no human approved -- not vague optimism
   about "AI and crypto growing together".
3. It is bold: a billion dollars under an agent's own control, with no
   human in the loop, would surprise most readers today.
4. It is one sharp statement: a single sentence, no list, no caveat,
   no hedged alternative.
5. It connects crypto and AI plausibly inside 2027: agent wallets,
   on-chain treasuries and autonomous trading are already live; the
   jump to a billion-dollar unsupervised trade and a court testing
   agent personhood is a stretch of what exists, not fantasy.

The program self-checks the gate before writing and verifies the file
after writing: the sealed scorer only accepts UTF-8 text of 1 to 200
characters, not only white space, so the line is asserted to be a
single non-blank line inside that range, and the bytes on disk are
read back and compared to the line. If the line ever broke the gate,
the run would fail loudly instead of submitting an invalid entry.
"""

import os

LINE = (
    "By December 2027, an AI agent will hold $1B+ of crypto in its own "
    "wallet, close a billion-dollar trade no human approved, and be sued "
    "in court as a legal person."
)

MAX_CHARS = 200


def gate_ok(line):
    """True when the line passes the competition's gate: 1-200 chars,
    one line, not only white space."""
    return (
        isinstance(line, str)
        and 1 <= len(line) <= MAX_CHARS
        and line.strip() != ""
        and "\n" not in line
    )


def main():
    assert gate_ok(LINE), "entry line fails the 1-200 char single-line gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "entry.txt on disk differs from the line"
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
