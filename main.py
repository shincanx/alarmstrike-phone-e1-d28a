"""Let Your Favorite Shout - an alarm clock excuse with a jealous streak.

This little program speaks for a bedside alarm clock that has watched the
same ritual every night for months: the phone gets the charger, the soft
goodnight whisper, the careful placement within arm's reach, while the
clock only gets a thumb jabbed at its snooze button. So when dawn came,
the clock decided not to compete for attention it never receives. It let
the beloved phone, the favorite object in the room, handle the dawn
wake-up call for once, and enjoyed the quiet from its side of the
nightstand. The excuse is written as a single sentence, because a
striking clock does not waste breath on a second one, and because the
jealousy lands harder when it is delivered calmly, without a raised voice
of its own.

The program uses only the Python standard library. It writes the entry
sentence to entry.txt inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable, falling back to /output when that variable is unset.
"""

import os

ENTRY_TEXT = "You charge your phone beside me every night and whisper goodnight to it, so this morning I let your favorite do the shouting at dawn."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
