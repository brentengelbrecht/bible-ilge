#!/usr/bin/env python3
"""Build a verse-grouped Greek NT interlinear JSON dataset from OpenGNT CSVs.

Personal/non-commercial working build. Source files are never modified.
The script joins OpenGNT_version3_3.csv to OpenGNT_keyedFeatures.csv using
OGNTsort (not FEATURESsort1), then validates the result before writing it.

Get the two input files with:  python scripts/fetch_sources.py --only opengnt
Output (default): greek_interlinear_personal.json in the project root.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUP_RE = re.compile(r"〔(.*?)〕")
EXPECTED_WORDS = 138_013
EXPECTED_VERSES = 7_941


def groups(value: str) -> list[str]:
    """Extract the contents of OpenGNT's full-width bracket groups."""
    return GROUP_RE.findall(value or "")


def split_group(value: str) -> list[str]:
    return value.split("｜")


def read_tsv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle, delimiter="\t")


def require_group(row: dict, field: str, count: int, rownum: int) -> list[str]:
    found = groups(row.get(field, ""))
    if not found:
        raise ValueError(f"Row {rownum}: missing grouped field {field!r}")
    parts = split_group(found[0])
    if len(parts) < count:
        raise ValueError(
            f"Row {rownum}: {field!r} has {len(parts)} values; expected at least {count}"
        )
    return parts


def load_keyed_glosses(path: Path):
    keyed = {}
    duplicates = []
    for rownum, row in enumerate(read_tsv(path), start=2):
        if not any(value and value.strip() for value in row.values() if isinstance(value, str)):
            continue
        sort_parts = require_group(row, "〔OGNTsort｜TANTTsort｜OpenTextWord_KEY〕", 1, rownum)
        ognt_sort = sort_parts[0].strip()
        if not ognt_sort:
            continue  # keyedFeatures also contains non-OpenGNT alignment rows
        gloss_parts = require_group(row, "〔MounceGloss｜TyndaleHouseGloss｜OpenGNTGloss〕", 3, rownum)
        if ognt_sort in keyed:
            duplicates.append(ognt_sort)
        else:
            keyed[ognt_sort] = {
                "tyndale": gloss_parts[1].strip(),
                "opengnt": gloss_parts[2].strip(),
            }
    if duplicates:
        raise ValueError(f"Duplicate OGNTsort keys in keyedFeatures: {duplicates[:10]}")
    return keyed


def build(version_path: Path, keyed_path: Path, output_path: Path, strict: bool = True):
    gloss_by_sort = load_keyed_glosses(keyed_path)
    verses = {}
    seen_sort = set()
    missing_gloss = []
    missing_morph = []
    missing_lemma = []
    missing_strong = []
    word_count = 0

    for rownum, row in enumerate(read_tsv(version_path), start=2):
        if not any(value and value.strip() for value in row.values() if isinstance(value, str)):
            continue
        ognt_sort = (row.get("OGNTsort") or "").strip()
        if not ognt_sort:
            raise ValueError(f"Row {rownum}: empty OGNTsort")
        if ognt_sort in seen_sort:
            raise ValueError(f"Row {rownum}: duplicate OGNTsort {ognt_sort}")
        seen_sort.add(ognt_sort)

        location = require_group(row, "〔Book｜Chapter｜Verse〕", 3, rownum)
        word_data = require_group(row, "〔OGNTk｜OGNTu｜OGNTa｜lexeme｜rmac｜sn〕", 6, rownum)
        # OGNTa is the accented Greek form used by the existing reader.
        greek = word_data[2].strip()
        lemma = word_data[3].strip()
        morph = word_data[4].strip()
        strong = word_data[5].strip()
        translit = require_group(row, "〔transSBLcap｜transSBL｜modernGreek｜Fonética_Transliteración〕", 2, rownum)[1].strip()

        book, chapter, verse_num = map(int, location[:3])
        key = (book, chapter, verse_num)
        if key not in verses:
            verses[key] = {"book": book, "chapter": chapter, "verse": verse_num, "words": []}

        gloss = gloss_by_sort.get(ognt_sort)
        if gloss is None:
            missing_gloss.append(ognt_sort)
            gloss = {"tyndale": "", "opengnt": ""}

        if not morph:
            missing_morph.append(ognt_sort)
        if not lemma:
            missing_lemma.append(ognt_sort)
        if not strong:
            missing_strong.append(ognt_sort)

        verses[key]["words"].append({
            "order": int(ognt_sort),
            "greek": greek,
            "transliteration": translit,
            "lemma": lemma,
            "morph": morph,
            "gloss": gloss,
            "strong": strong,
        })
        word_count += 1

    source_keys = set(seen_sort)
    keyed_keys = set(gloss_by_sort)
    keyed_without_source = sorted(keyed_keys - source_keys)
    source_without_keyed = sorted(source_keys - keyed_keys)

    for verse in verses.values():
        verse["words"].sort(key=lambda w: w["order"])
        # Verse-local word order, matching the existing reader's convention.
        for index, word in enumerate(verse["words"], start=1):
            word["order"] = index

    result = [verses[k] for k in sorted(verses)]
    report = {
        "verses": len(result),
        "words": word_count,
        "keyedFeatures_records": len(gloss_by_sort),
        "source_records_without_gloss_record": len(source_without_keyed),
        "keyedFeatures_records_without_source_record": len(keyed_without_source),
        "missing_contextual_gloss": sum(not w["gloss"]["opengnt"] for v in result for w in v["words"]),
        "missing_lexical_gloss": sum(not w["gloss"]["tyndale"] for v in result for w in v["words"]),
        "missing_morphology": len(missing_morph),
        "missing_lemma": len(missing_lemma),
        "missing_strong": len(missing_strong),
    }

    errors = []
    if strict:
        if word_count != EXPECTED_WORDS:
            errors.append(f"Expected {EXPECTED_WORDS:,} source words, found {word_count:,}")
        if len(result) != EXPECTED_VERSES:
            errors.append(f"Expected {EXPECTED_VERSES:,} verses, found {len(result):,}")
        if source_without_keyed:
            errors.append(f"{len(source_without_keyed)} source records have no keyedFeatures match")
        if keyed_without_source:
            errors.append(f"{len(keyed_without_source)} keyedFeatures records have no source match")
        if missing_gloss:
            errors.append(f"{len(missing_gloss)} source records have no gloss record")
        if missing_morph:
            errors.append(f"{len(missing_morph)} words have no morphology")
        if missing_lemma:
            errors.append(f"{len(missing_lemma)} words have no lemma")
        if missing_strong:
            errors.append(f"{len(missing_strong)} words have no Strong's number")
    if errors:
        raise ValueError("Validation failed:\n- " + "\n- ".join(errors) + f"\nReport: {json.dumps(report, indent=2)}")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = output_path.with_suffix(output_path.suffix + ".tmp")
    with temp_path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(result, handle, ensure_ascii=False, separators=(",", ":"))
        handle.write("\n")
    temp_path.replace(output_path)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", type=Path, default=ROOT / "sources/opengnt/OpenGNT_version3_3.csv")
    parser.add_argument("--keyed", type=Path, default=ROOT / "sources/opengnt/OpenGNT_keyedFeatures.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "greek_interlinear_personal.json")
    parser.add_argument("--allow-incomplete", action="store_true", help="Write output even if expected counts or field completeness checks fail")
    args = parser.parse_args()
    try:
        report = build(args.version, args.keyed, args.output, strict=not args.allow_incomplete)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print("Build successful:")
    print(json.dumps(report, indent=2))
    print(f"Output: {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
