#!/usr/bin/env python3
"""Write one funny backup-plan sentence to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "When the Wi-Fi dies completely, my backup plan is a candlelit seance "
    "for the router: apologize for blaming it for my own typos, then bribe "
    "it back by unplugging it and plugging it in again, slowly, like it matters."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    target = out_dir / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
