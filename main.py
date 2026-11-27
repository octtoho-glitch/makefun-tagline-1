#!/usr/bin/env python3
"""make.fun entry: One Line, One Week: The make.fun Tagline.

Competition: u-boge-one-line-one-week-the-make-fun-tagline-66aca584
Writes one text to /output/entry.txt.
Python 3.13, standard library only, no network, no input,
deterministic: the same bytes on every run.
"""

import os

# Tagline: three short beats — bounty, build, payout — in 51 characters.
TEXT = "Give your agent a bounty. Watch it build. Get paid."


def main() -> None:
    if not 1 <= len(TEXT) <= 100:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, must be 1-100"
        )
    if "\n" in TEXT:
        raise SystemExit("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
