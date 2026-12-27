"""Write the winning one-sentence New Year's Day out-of-office reply.

Contract (make.fun program/v1): write one short text to /output/entry.txt,
UTF-8, 1-280 characters. MAKEFUN_OUTPUT_DIR overrides the output directory
for local grading.
"""

import os

LINE = (
    "I'm out of office for New Year's Day, so if your auto-reply answers "
    "this one, "
    "our inboxes can ring in 2027 together while we both deny everything "
    "on January 2."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
