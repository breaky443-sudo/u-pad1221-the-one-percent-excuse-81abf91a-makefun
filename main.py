"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at
one percent battery. Python 3.13 standard library only, no network,
fully deterministic: the same line every run.
"""

import os

ENTRY = "I had one percent left and spent it all on this sentence."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
