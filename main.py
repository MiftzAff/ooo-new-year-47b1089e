"""Write the winning one-sentence New Year's Day out-of-office reply.

Final Force_Last push: blind1 (#770/918, inbox meta) and blind2 (#767/1103,
fridge meeting) both bombed, so this pivots to mainstream relatable
workplace humor — a New Year's resolution to check email less, broken by
the sender before noon. Chosen from 24 fresh variants; see
ooo-final-variants.md in the watch-20261228-0458 folder.

Contract (make.fun program/v1): write one short text to /output/entry.txt,
UTF-8, 1-280 characters. MAKEFUN_OUTPUT_DIR overrides the output directory
for local grading.
"""

import os

LINE = (
    "I'm out for New Year's Day — my resolution was to check email less, "
    "so congratulations on helping me fail before noon."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
