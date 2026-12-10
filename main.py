#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes one line about an expired session to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): a single line, 1-199 characters.

The line: the expired-session notice itself, followed by the system's
cruel comfort — "Don't panic: your unsaved work is safe exactly where
you left it — nowhere." The reassurance is the setup and the rug-pull
is the punchline: the work is safe precisely where the user left it,
which is nowhere, because they never saved it. The joke lands on its
final word, and the sting is that the user is complicit — the system
didn't lose the work, the user never saved it.
"""

import os

LINE = (
    "Your session has expired. Please log in again. "
    "Don't panic: your unsaved work is safe exactly where "
    "you left it \u2014 nowhere."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace: wasted characters")
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: one line,
    # 1-199 characters, not only white space. Fail loudly here rather
    # than shipping an entry the scorer would refuse.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 199 or not written.strip():
        raise SystemExit("entry.txt fails the gate: must be one line of 1..199 chars")


if __name__ == "__main__":
    main()
