#!/usr/bin/env python3
"""Write the make.fun entry text to the output folder."""

import os
import sys
from pathlib import Path

TEXT = "A folded index card makes a funnel into the 10 ml bottle. Orange 6, bergamot 4, rose 6, jasmine 3, lychee 3, patchouli 5, vetiver 3, vanilla 2, musk 2 drops. Alcohol to 10 ml. Two days in a drawer. The card goes in the bin still smelling of orange."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry length must be between 1 and 280"
    output_dir_name = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir = Path(output_dir_name)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
