#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry.

Gate: one sentence, at most 280 characters (aim <=160), written to
$OUTPUT_DIR/entry.txt (default /output/entry.txt). Print is not delivery.
"""
import os

LINE = (
    "The fridge hum stopped when I opened it at midnight, so I ate three "
    "spoonfuls of Mum's Sunday trifle in the light and smoothed the cream "
    "flat again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"gate: 1-280 chars, got {len(LINE)}"
    assert len(LINE) <= 160, f"aim: <=160 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-empty line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "gate: one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {path}: {len(LINE)}/280 chars")


if __name__ == "__main__":
    main()
