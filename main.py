#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

Run it:  python3 main.py
It prints exactly one joke, deterministically, and exits.
The line is fixed on purpose: the same input must always give the same joke.
"""

# The joke: the new password is so unguessable that its own owner is locked out too.
PUNCHLINE = "I changed the Wi-Fi password to something nobody could guess \u2014 now that includes me."


def main() -> None:
    print(PUNCHLINE)


if __name__ == "__main__":
    main()
