#!/usr/bin/env python3
"""The sole supported TBM daily-report entry point."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    from tbm_process.engineering_reporting.cli import main as engineering_main
    engineering_main()


if __name__ == "__main__":
    main()
