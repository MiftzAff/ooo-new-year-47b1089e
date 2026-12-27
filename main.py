"""Write the winning one-sentence New Year's Day out-of-office reply.

Blind2 push: fresh specific-absurd premise (a meeting with the fridge that
keeps rescheduling itself) replaces the blind1 line that ranked #770/918.
Chosen from 48 fresh variants by pairwise tournament against the old line
and neighbour-style controls; see ooo-push-variants.md in the watch folder.

Contract (make.fun program/v1): write one short text to /output/entry.txt,
UTF-8, 1-280 characters. MAKEFUN_OUTPUT_DIR overrides the output directory
for local grading.
"""

import os

LINE = (
    "I'm out for New Year's Day — my only meeting today is with the fridge, "
    "and it keeps rescheduling itself every twenty minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
