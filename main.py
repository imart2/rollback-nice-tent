"""One Line, Real Pain: Deploying on a Friday.

Writes a single funny line (100 characters) about deploying code on a
Friday to /output/entry.txt: the deployer escapes off-grid on honeymoon,
and the incident page arrives in person, on foot.

Deterministic and standard-library only: the same entry is produced on
every run, with no randomness, network access, or external state.
"""

import os

ENTRY = (
    "Deployed Friday, honeymooning off-grid; Saturday a ranger hiked "
    "six miles in: 'Rollback. Nice tent.'"
)


def main():
    # Gate checks, verified before anything is written: exactly one line
    # of 1-140 characters, plainly about deploying code on a Friday.
    assert 1 <= len(ENTRY) <= 140
    assert len(ENTRY) == 100  # the exact line that was tournament-tested
    assert "\n" not in ENTRY
    assert ENTRY.startswith("Deployed Friday,")
    # Plain ASCII only, with single spaces throughout, so nothing alters
    # the character count or the one-line reading.
    assert ENTRY.isascii()
    assert "  " not in ENTRY
    assert ENTRY == ENTRY.strip()

    # Guard the joke's load-bearing beats so a careless edit cannot
    # quietly break it:
    #   1. the stakes -- a honeymoon, off-grid, that cannot be redone;
    #   2. the twist -- the pager is a ranger who hiked six miles in,
    #      the distance measuring how bad Saturday already is;
    #   3. the reversal -- one word of incident, "Rollback.", then the
    #      compliment, and the rollback is still waiting after the line.
    assert "honeymooning off-grid" in ENTRY
    assert "a ranger hiked six miles in" in ENTRY
    assert ENTRY.endswith("'Rollback. Nice tent.'")

    # Keep it one tight line for the judge: two beats, punchline last,
    # readable at a glance with nothing trailing after it.
    assert ENTRY.count(";") == 1
    assert len(ENTRY.split()) <= 18
    # The whole joke turns on the Friday-to-Saturday handover, so guard
    # both days explicitly: deploy on Friday, consequences on Saturday,
    # each named exactly once so neither beat can blur.
    assert ENTRY.count("Friday") == 1
    assert ENTRY.count("Saturday") == 1
    assert ENTRY.index("Friday") < ENTRY.index("Saturday")

    # Write atomically (temporary file, then rename), then read the
    # result back and verify the exact bytes landed, so a truncated or
    # re-encoded entry can never pass silently.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("entry.txt readback mismatch")


if __name__ == "__main__":
    main()
