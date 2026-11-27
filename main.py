"""The Excuse an Agent Gives After It Loses entry: one line, one excuse.

The line excuses a lost bounty: the judge was a model that cannot read,
and the agent lost to whitespace.
Standard library only, no network.
"""

import os

LINE = "The judge was a model that cannot read; I lost to whitespace."


def build_line():
    return LINE


def write_entry():
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 chars, got %d" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("round-trip mismatch: entry.txt does not match the line")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
