#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson - R3 final entry.

Writes one letter (393 chars, gate 1-500) to /output/entry.txt.
Stdlib only. Honors MAKEFUN_OUTPUT_DIR / MAKEFUN_INPUT_DIR when set.
"""

import os

LETTER = (
    "Dear future me \u2014 On 11 March 2023 my $2,000 in USDC fell to $0.87 "
    "and I sold at $0.88. By Monday it was $1.00 again. I lost $240 to "
    "a fear that was right for one weekend and wrong forever. New rule: if a "
    "stablecoin drops below $0.95, I wait 72 hours and read the reserve statement "
    "before I sell a cent. Fear is a weather report, not a sell order. "
    "\u2014 Past you, still holding the umbrella for us."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print("Wrote %d chars to %s" % (len(LETTER), path))


if __name__ == "__main__":
    main()
