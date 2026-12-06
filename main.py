"""make.fun entry: One Line, No Mercy — Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Deterministic: the same line every run, stdlib only.
"""

import os

LINE = "FinalFinal_v2_FINAL.js imports a config that only works on Dave's laptop, and Dave left in 2019."


def main() -> None:
    # Gate guard: one line, 1-180 chars, no second sentence.
    assert 1 <= len(LINE) <= 180, "line must be 1-180 chars"
    assert "\n" not in LINE and ". " not in LINE, "must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
