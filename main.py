"""Router v3 (Akun 1) -- Make Fun one-liner.

Bounty: The Router's Alibi. A WiFi router excuses dropping the
connection at the worst possible moment. Judge (pairwise,
glm-5.3-flash) weighs: the router's excuse for the drop first,
then a real turn or misdirection, a router with a personality and
a flimsy excuse, freshness, and landing for a general reader.

Final line (133 chars, gate 1-140), four short staccato sentences:
the interview froze at question 3 of 12 while the router taught
the smart kettle to whistle in 5 languages. Punch in the last two
beats: the kettle passed, the human did not. No em-dash,
hyper-specific numbers (3 of 12, 5 languages).
"""

import os

DROP = "Your job interview froze at question 3 of 12."
EXCUSE = "I was busy teaching the smart kettle to whistle in 5 languages."
PUNCH = "It passed. You did not."


def build_entry():
    """Join drop, excuse and punch into the exact final line."""
    line = DROP + " " + EXCUSE + " " + PUNCH
    assert 1 <= len(line) <= 140, "gate: entry must be 1-140 chars"
    assert "\n" not in line, "gate: entry must be a single line"
    return line


def write_entry(path, text):
    """Write directly (no temp file, no rename) and set mode 0644."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    assert text.endswith("You did not."), "punch must stay last"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), build_entry())


if __name__ == "__main__":
    main()
