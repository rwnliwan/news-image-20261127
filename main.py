#!/usr/bin/env python3
"""news-image-20261127 entry: copy the bundled front-page image to the output dir.

The entry image is a newspaper front page summing up Friday 27 November
2026 in six panels (New Zealand hung parliament, Mecca defence pact,
155 drones over Ukraine, Karachi rescue after 54 hours, Spain's campaign
close, Black Friday power outages in the US). This program simply copies
that image verbatim to $MAKEFUN_OUTPUT_DIR/entry.png, so both runs produce
byte-identical output.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing bundled image: {source}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    copied_bytes = os.path.getsize(target)
    print(f"copied entry.png -> {target} ({copied_bytes} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
