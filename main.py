#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

Run it:  python3 main.py
It prints exactly one joke, deterministically, and exits.
The line is fixed on purpose: the same input must always give the same joke.
It also writes the joke to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, or /output in the grader), which is the file
make.fun's judge compares entries by.
"""

import os

PUNCHLINE = "I changed the Wi-Fi password to something nobody could guess \u2014 now that includes me."


def write_entry_file() -> None:
    """Write the punchline to <output dir>/entry.txt for the judge.

    Outside the grader the output directory may not exist or may not be
    writable; the printed joke above is the deliverable there, so a failed
    write must never break the run.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(PUNCHLINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass


def main() -> None:
    print(PUNCHLINE)
    write_entry_file()


if __name__ == "__main__":
    main()
