#!/usr/bin/env python3
"""Download the third-party source files that the reader's data is built from.

Every download is pinned to an exact upstream commit or tag and checked against a
SHA-256 checksum, so everyone who runs this gets byte-identical files.

  OpenGNT (CC BY-NC-SA 4.0)      -> sources/opengnt/
  MACULA Greek SBLGNT (CC BY 4.0) -> sources/macula/
  TBESG lexicon (CC BY 4.0)       -> data/lexicon/tbesg.txt

Usage:
  python scripts/fetch_sources.py              # fetch everything that is missing
  python scripts/fetch_sources.py --only tbesg # one group: opengnt, macula or tbesg
  python scripts/fetch_sources.py --force      # download again even if present

Standard library only. Needs an internet connection.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import sys
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# To move to a newer upstream version: change a pin and its checksum below, then re-run
# the build scripts and read the "Updating" section of data/README.md.
OPENGNT_COMMIT = "0029589cccd50bd48b1941aa041a956de6c29ac4"   # eliranwong/OpenGNT, last commit 2022-04-21
STEPBIBLE_COMMIT = "805360e477f2668119806241fb2eea07544b765e"  # STEPBible/STEPBible-Data, 2025-04-16
MACULA_TAG = "24.06.17"                                         # Clear-Bible/macula-greek release tag

OPENGNT_BASE = f"https://raw.githubusercontent.com/eliranwong/OpenGNT/{OPENGNT_COMMIT}/"
TBESG_NAME = "TBESG - Translators Brief lexicon of Extended Strongs for Greek - STEPBible.org CC BY.txt"

SOURCES = [
    {
        "group": "opengnt",
        "label": "OpenGNT base text",
        "url": OPENGNT_BASE + "OpenGNT_BASE_TEXT.zip",
        "member": "OpenGNT_version3_3.csv",
        "dest": "sources/opengnt/OpenGNT_version3_3.csv",
        "sha256": "d2853da46d1f3942c5155a7017b4f8c90906c7ba34c2373f5f4e1e39d7fea721",
    },
    {
        "group": "opengnt",
        "label": "OpenGNT keyed features",
        "url": OPENGNT_BASE + "OpenGNT_keyedFeatures.csv.zip",
        "member": "OpenGNT_keyedFeatures.csv",
        "dest": "sources/opengnt/OpenGNT_keyedFeatures.csv",
        "sha256": "bd8813b2380c74ce5d7de693079e4f715cc452736ae430124f40058ef3bd36cf",
    },
    {
        "group": "macula",
        "label": f"MACULA Greek SBLGNT (tag {MACULA_TAG})",
        "url": f"https://raw.githubusercontent.com/Clear-Bible/macula-greek/{MACULA_TAG}/SBLGNT/tsv/macula-greek-SBLGNT.tsv",
        "member": None,
        "dest": "sources/macula/macula-greek-SBLGNT.tsv",
        "sha256": "3885a41da3e2cafd3353f4b5d7b5c4be57fc02282a755fe65a94e73387b2e695",
    },
    {
        "group": "tbesg",
        "label": "STEPBible TBESG Greek lexicon",
        "url": ("https://raw.githubusercontent.com/STEPBible/STEPBible-Data/"
                f"{STEPBIBLE_COMMIT}/Lexicons/{urllib.parse.quote(TBESG_NAME)}"),
        "member": None,
        "dest": "data/lexicon/tbesg.txt",
        "sha256": "312f723d7b8ef263bbdfb0451c9b8057125804dfff390b6f8544cff2a84b57f4",
    },
]


def sha256_of(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "bible-ilge-fetch/1.0"})
    last_error = None
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except Exception as error:  # network hiccup: try again
            last_error = error
            print(f"    attempt {attempt} failed: {error}")
    raise RuntimeError(f"Could not download {url}: {last_error}")


def fetch(item: dict, force: bool) -> bool:
    dest = ROOT / item["dest"]
    if dest.exists() and not force:
        if sha256_file(dest) == item["sha256"]:
            print(f"  already present and verified: {item['dest']}")
            return True
        print(f"  {item['dest']} exists but its checksum differs; downloading it again")
    print(f"  downloading {item['label']}\n    {item['url']}")
    data = download(item["url"])
    if item["member"]:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            names = [n for n in archive.namelist()
                     if Path(n).name == item["member"] and not n.startswith("__MACOSX")]
            if not names:
                print(f"  ERROR: {item['member']} not found inside the downloaded zip")
                return False
            data = archive.read(names[0])
    actual = sha256_of(data)
    if actual != item["sha256"]:
        print(f"  ERROR: checksum mismatch for {item['dest']}\n    expected {item['sha256']}\n    got      {actual}\n"
              "    The upstream file may have changed, or the download was cut short. Nothing was written.")
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"  saved {item['dest']} ({len(data):,} bytes, checksum OK)")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", choices=["opengnt", "macula", "tbesg"], help="fetch just one group")
    parser.add_argument("--force", action="store_true", help="download again even if the file is already present")
    args = parser.parse_args()
    ok = True
    for item in SOURCES:
        if args.only and item["group"] != args.only:
            continue
        ok = fetch(item, args.force) and ok
    print("Done." if ok else "Finished with errors.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
