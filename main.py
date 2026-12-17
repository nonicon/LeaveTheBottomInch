#!/usr/bin/env python3
"""Leave the Bottom Inch: a three-step rescue for scorched rice.

Writes the three-step entry to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Uses only the standard library, is fully deterministic, and needs no network.
"""
import os

ENTRY = (
    "1. Off heat, lid on, set pot in cold water 2 min to halt scorching; "
    "never stir or scrape.\n"
    "2. Spoon only pale top rice into a bowl, leaving the bottom inch "
    "and dark bits behind.\n"
    "3. Rest bread on top, lid 5 min to drink the smoke; discard it, "
    "fork-fluff, serve fluffy."
)


def main() -> None:
    # The grader mounts /output; honour an override for local checks.
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents, never the directory itself (a mount point).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
