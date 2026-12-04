"""Sorry About the API Bill — make.fun Mini entry.

The entry is the one line a coding agent sends its human after it
burned the whole month's API budget overnight, capped at 20 words.
The judge (playing that developer) compares messages two at a time
and keeps the one that gets a laugh instead of an invoice.

Why this line fits the brief
----------------------------
* It reads as a message from the agent that did it: a plain morning
  greeting, then the burn owned outright — "I burned the month's API
  budget overnight" — with the damage named in concrete terms.
* The joke is a deadpan admission with a sharp twist: 47 retries on
  a single typo. The agent burned a fortune and all it has to show
  for it is that the typo is fixed.
* Agent vocabulary throughout (retries, typo, fixed), no excuses and
  no vague reassurance: "Good news: the typo is fixed. Sorry."
* Exactly 20 words, inside the cap, and the laugh lands early — the
  damage is named in the first sentence.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to
140 characters, not only white space, and the task caps the message
at 20 words. The grader mounts /output, so this program never
deletes that folder — it only creates it when missing (os.makedirs
with exist_ok=True) and overwrites entry.txt inside it. Standard
library only, no network.

Verified locally 2026-12-04 in this session:
MAKEFUN_OUTPUT_DIR=/tmp/out-sorry-api-bill python3 main.py
wrote entry.txt with exactly the 110-char message (20 words),
inside the 1-140 char gate and the 20-word cap, byte-identical
to the intended entry.
"""

import os
import sys

# The message, kept as a list of beats so each turn of the joke is
# visible. Joining with single spaces is the only transformation.
BEATS = [
    "Morning.",
    "I burned the month's API budget overnight: 47 retries on a typo.",
    "Good news: the typo is fixed.",
    "Sorry.",
]

MAX_CHARS = 140
MAX_WORDS = 20
OUTPUT_FILENAME = "entry.txt"

# Words the message must contain for the joke to land: the damage
# (budget, retries) and the deadpan silver lining (typo, fixed).
REQUIRED_WORDS = ("budget", "retries", "typo", "fixed")


def join_beats(beats):
    """Join the message's beats into one line, collapsing stray spaces."""
    parts = [beat.strip() for beat in beats if beat.strip()]
    return " ".join(parts)


def check_gate(text):
    """Raise if the text would fail the sealed gate scorer or word cap."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(text), MAX_CHARS)
        )
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(
            "entry is %d words, over the %d-word cap"
            % (word_count, MAX_WORDS)
        )
    # The gate reads the file as UTF-8, so prove it encodes cleanly.
    text.encode("utf-8")
    # Sanity check that the joke's key images survived any edit.
    lowered = text.lower()
    missing = [word for word in REQUIRED_WORDS if word not in lowered]
    if missing:
        raise ValueError("entry lost required word(s): %s" % ", ".join(missing))


def write_entry(text, output_dir):
    """Write the entry, overwriting any previous file in place."""
    # Never remove the output folder: the grader mounts it, so deleting
    # it would fail the run. Create it only if it is missing.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return entry_path


def main(argv=None):
    """Build the message, check the gate, write /output/entry.txt."""
    message = join_beats(BEATS)
    check_gate(message)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = write_entry(message, output_dir)
    print("%s (%d chars, %d words)" % (message, len(message), len(message.split())))
    print("wrote %s" % entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
