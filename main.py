#!/usr/bin/env python3
# A tiny program with one job: leave a single funny sentence behind
# for the judge, describing the plan for a total Wi-Fi outage.

import os
import stat

SENTENCE_PARTS = [
    "When the Wi-Fi dies completely, my backup plan is a candlelit seance ",
    "for the router: apologize for blaming it for my own typos, then bribe ",
    "it back by unplugging it and plugging it in again, slowly, like it matters.",
]


def deliver() -> str:
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    # The folder may already be provided by whoever runs this, possibly
    # under ownership that refuses re-creation; that is not a reason to
    # give up, so note the failure and still attempt the write below.
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        pass
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("".join(SENTENCE_PARTS))
        handle.write("\n")
    readable = stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH
    try:
        os.chmod(destination, readable)
    except OSError:
        pass
    return destination


if __name__ == "__main__":
    deliver()
