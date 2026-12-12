"""Session-expired one-line entry for make.fun.

Writes the single entry line (UTF-8, one line, under 199 characters)
to /output/entry.txt, falling back to ./entry.txt when /output is
not writable (for local testing).
"""

import os

ENTRY = "Your session expired. Log in again: everything you typed in the last hour was treated as a security threat and deleted."


def write_entry(path):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main():
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("entry.txt")


if __name__ == "__main__":
    main()
