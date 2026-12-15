#!/usr/bin/env python3
"""Download the sources and build every generated data file, in order.

  python scripts/build_all.py               # everything
  python scripts/build_all.py --skip-fetch  # sources are already in sources/ and data/lexicon/

Steps (each one is also a script you can run on its own):
  1. fetch_sources.py             -> sources/opengnt/, sources/macula/, data/lexicon/tbesg.txt
  2. build_greek_interlinear.py   -> greek_interlinear_personal.json
  3. build_contextual_glosses.py  -> data/glosses/contextual_glosses_v1.json
  4. build_alignment.py           -> data/alignment/nt_alignment_v1.json
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [
    ("Fetching source files", "fetch_sources.py"),
    ("Building the main Greek dataset", "build_greek_interlinear.py"),
    ("Building the contextual glosses", "build_contextual_glosses.py"),
    ("Building the alignment records", "build_alignment.py"),
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--skip-fetch", action="store_true", help="do not download anything")
    args = parser.parse_args()
    for number, (title, script) in enumerate(STEPS, start=1):
        if args.skip_fetch and script == "fetch_sources.py":
            continue
        print(f"\n[{number}/{len(STEPS)}] {title}")
        if subprocess.call([sys.executable, str(HERE / script)]) != 0:
            print(f"\nStopped: {script} failed. Fix the problem above and run this command again.", file=sys.stderr)
            return 1
    print("\nAll data files are ready. Start the reader with:  python3 -m http.server 8000")
    return 0


if __name__ == "__main__":
    sys.exit(main())
