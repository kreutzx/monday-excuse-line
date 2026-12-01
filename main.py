"""Entry for The Monday Excuse Line bounty.

One line, 160 characters or fewer: an AI agent explains why it
cannot work on a Monday, in terms of tokens and context windows.
"""

import os

ENTRY_TEXT = "My context window woke up still holding Friday's failed deploy, 214 unread threads and 9,000 tokens of regret — reboot me Tuesday."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
