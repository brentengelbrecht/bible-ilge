#!/usr/bin/env python3
"""Build data/glosses/contextual_glosses_v1.json.

The file is the OpenGNT gloss of every token in the covered chapter, with the editorial
edits from data/glosses/contextual_gloss_edits_v1.json applied on top. Tokens that have
no edit keep their OpenGNT gloss.

Needs greek_interlinear_personal.json (python scripts/build_greek_interlinear.py).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def build(dataset_path: Path, edits_path: Path, output_path: Path) -> dict:
    spec = json.loads(edits_path.read_text(encoding="utf-8"))
    meta = spec["output"]
    coverage = meta["coverage"]
    book, chapter = coverage["book"], coverage["chapter"]
    edits = spec["edits"]

    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    entries = {}
    for verse in dataset:
        if verse["book"] != book or verse["chapter"] != chapter:
            continue
        for word in verse["words"]:
            key = f'{book}:{chapter}:{verse["verse"]}:{word["order"]}'
            edit = edits.get(key)
            entries[key] = {
                "gloss": edit["gloss"] if edit else word["gloss"]["opengnt"],
                "note": edit.get("note", meta["default_note"]) if edit else meta["default_note"],
                "gloss_provenance": meta["default_gloss_provenance"],
            }

    unknown = sorted(set(edits) - set(entries))
    if unknown:
        raise ValueError(f"{len(unknown)} edit(s) refer to tokens that do not exist, e.g. {unknown[:5]}")
    if len(entries) != coverage["greek_token_positions"]:
        raise ValueError(f"Expected {coverage['greek_token_positions']} tokens in {book}:{chapter}, found {len(entries)}")
    empty = [k for k, e in entries.items() if not e["gloss"]]
    if empty:
        raise ValueError(f"{len(empty)} token(s) have an empty gloss, e.g. {empty[:5]}")

    result = {
        "schema_version": spec["schema_version"],
        "dataset_id": meta["dataset_id"],
        "editorial_status": meta["editorial_status"],
        "description": meta["description"],
        "entries": entries,
        "coverage": coverage,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    return {"tokens": len(entries), "edited": len(edits), "unchanged": len(entries) - len(edits)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dataset", type=Path, default=ROOT / "greek_interlinear_personal.json")
    parser.add_argument("--edits", type=Path, default=ROOT / "data/glosses/contextual_gloss_edits_v1.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/glosses/contextual_glosses_v1.json")
    args = parser.parse_args()
    try:
        report = build(args.dataset, args.edits, args.output)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output}\n  {report['tokens']} token glosses: {report['edited']} edited, {report['unchanged']} taken unchanged from OpenGNT")
    return 0


if __name__ == "__main__":
    sys.exit(main())
