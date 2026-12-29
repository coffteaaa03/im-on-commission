"""Keys-locked-inside one-sentence excuse entry for make.fun.

The bounty asks for exactly one sentence: the excuse the keys
themselves would make for locking themselves inside and stranding
their owner at the door, judged on comic voice, concrete everyday
specificity, and whether the joke lands in one line.

The frozen line gives the keys a corrupt motive instead of a mood.
A named locksmith on 5th Street pays a $20 commission per door,
the owner has already paid for a third $95 callout this year, and
the confession lands on the final word. Every specific is causal:
delete the $20 and there is no motive, delete the third $95
callout and the betrayal has no accumulated cost, delete 5th
Street and the kickback has no accomplice. The arithmetic is
coherent: a $20 commission inside a $95 callout fee is a plausible
cut, and three callouts make the owner the repeat victim who
funded the scheme.

Running this file writes the entry verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.
"""

import hashlib
import os

ENTRY = (
    "The locksmith on 5th Street pays me $20 a door, and after "
    "your third $95 callout this year, I finally admit I'm not "
    "careless \u2014 I'm on commission."
)
MAX_ENTRY_CHARS = 200  # bounty gate: entry.txt holds 1-200 characters
# SHA-256 of the frozen judged line (145 characters, 147 bytes),
# checked on every run so an accidental edit fails loudly instead
# of shipping a different, unjudged sentence to the harness.
ENTRY_SHA256 = "a8b539dc73e7368c1bfee27e80edec09beabae9110559d3041ded32316b1bcff"
DEFAULT_OUTPUT_DIR = "/output"


def check_entry() -> None:
    """Fail loudly if a future edit breaks the frozen entry's gate.

    Length, single-line shape, one terminal period, and the
    SHA-256 pin are checked before anything is written, so drift
    from the judged wording stops the run instead of silently
    shipping a variant.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_ENTRY_CHARS}")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one trimmed line")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in ENTRY for mark in "!?"):
        raise ValueError("entry must not hide a second sentence")
    if len(ENTRY.encode("utf-8")) > MAX_ENTRY_CHARS:
        raise ValueError("entry bytes exceed the bounty gate")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        raise ValueError("entry bytes drifted from the frozen judged line")


def main() -> None:
    """Validate the frozen line, then write it to entry.txt.

    The write goes to a temp file in the output directory and is
    renamed over entry.txt, so the harness can never read a
    half-written entry if the run is interrupted mid-write.
    """
    check_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
