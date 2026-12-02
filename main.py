"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (90 characters, within the 1-200 gate).

The line: the phone takes the 6 a.m. alarm down with it, and its last
words are that it never got to sleep in. Chosen from six candidates
scored against every criterion in the judge rubric (see CANDIDATES.md):
phone's own voice, real punchline, fresh angle, true phone detail,
tight ending.
"""

import os

ENTRY = "I'm at 1%, and your 6 a.m. alarm dies with me. Sleep in, you've earned it. I never got to."


def output_path():
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
