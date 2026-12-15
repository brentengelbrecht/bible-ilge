#!/usr/bin/env python3
"""Build data/alignment/nt_alignment_v1.json.

Joins the curated review judgments in data/alignment/alignment_review_v1.json with the
OpenGNT token data (greek_interlinear_personal.json) and the MACULA Greek SBLGNT TSV.
Judgments (which tokens pair up, status, confidence, rationale) come from the review
file; token text, lemmas, glosses, positions, contexts and agreement checks are
recomputed from the sources every time.

Needs: python scripts/fetch_sources.py --only macula
       python scripts/build_greek_interlinear.py
Optional: pip install jsonschema   (validates the result against the schema)
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTEXT_RADIUS = 3
GLOSS_PROVENANCE = "OpenGNT gloss selected for display; source-specific gloss values retained separately."


def normalize(text: str) -> str:
    """Lower-case, accent-free Greek with final sigma folded to sigma."""
    decomposed = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return unicodedata.normalize("NFC", stripped).lower().replace("ς", "σ")


def yes_no(value: bool) -> str:
    return "yes" if value else "no"


def occurrence_rank(tokens: list[str], index: int) -> int:
    return sum(1 for t in tokens[: index + 1] if t == tokens[index])


def load_macula(path: Path):
    by_id, by_verse = {}, defaultdict(list)
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            by_id[row["xml:id"]] = row
            by_verse[row["ref"].split("!")[0]].append(row)
    return by_id, by_verse


def build(dataset_path: Path, macula_path: Path, review_path: Path, output_path: Path) -> dict:
    review = json.loads(review_path.read_text(encoding="utf-8"))
    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))
    verses = {(v["book"], v["chapter"], v["verse"]): v["words"] for v in dataset}
    macula_by_id, macula_by_verse = load_macula(macula_path)

    records = []
    for case in review["cases"]:
        book, chapter, verse, ognt_pos1 = map(int, case["opengnt_token_id"].split("-"))
        words = verses[(book, chapter, verse)]
        word = words[ognt_pos1 - 1]
        row = macula_by_id[case["macula_token_id"]]
        verse_ref, mac_pos1 = row["ref"].split("!")
        mac_pos1 = int(mac_pos1)
        abbreviation, chapter_verse = verse_ref.split(" ")
        if chapter_verse != f"{chapter}:{verse}":
            raise ValueError(f"{case['opengnt_token_id']} and {case['macula_token_id']} are in different verses")
        mac_tokens = macula_by_verse[verse_ref]
        if mac_tokens[mac_pos1 - 1]["xml:id"] != row["xml:id"]:
            raise ValueError(f"{row['xml:id']}: MACULA word order does not match its reference {row['ref']}")

        ref_compact = f"{abbreviation}{chapter_verse}"
        ognt_surfaces = [w["greek"] for w in words]
        mac_surfaces = [t["text"] for t in mac_tokens]
        ognt_i, mac_i = ognt_pos1 - 1, mac_pos1 - 1
        ognt_strong = word["strong"] if word["strong"].startswith("G") else "G" + word["strong"]
        ognt_gloss = word["gloss"]["opengnt"]

        def context(surfaces, i):
            return " ".join(surfaces[max(0, i - CONTEXT_RADIUS): i + CONTEXT_RADIUS + 1])

        ognt_context, mac_context = context(ognt_surfaces, ognt_i), context(mac_surfaces, mac_i)
        evidence = [
            f"Strong’s agreement: {yes_no(ognt_strong.lstrip('G') == row['strong'])}",
            f"lemma agreement: {yes_no(word['lemma'] == row['lemma'])}",
            f"morphology agreement: {yes_no(word['morph'] == row['morph'])}",
            f"same occurrence rank: {yes_no(occurrence_rank([w['lemma'] for w in words], ognt_i) == occurrence_rank([t['lemma'] for t in mac_tokens], mac_i))}",
            f"same absolute position: {yes_no(ognt_i == mac_i)}",
            f"OpenGNT context: {ognt_context}",
            f"MACULA context: {mac_context}",
        ]
        source = case["source"]
        notes = {
            "source_mapping_status": source["mapping_status"],
            "source_review_status": source["review_status"],
            "source_proposed_alignment": f"OpenGNT {ognt_pos1} ↔ MACULA {mac_pos1} ({row['xml:id']})",
            "source_adjudication_text": source["adjudication_text"],
            "source_confidence": source["confidence"],
            "source_original_confidence": source["original_confidence"],
            "opengnt_context": ognt_context,
            "macula_context": mac_context,
            "opengnt_verse_token_count": len(words),
            "macula_verse_token_count": len(mac_tokens),
            "source_gloss_alternatives": {
                "tyndale": word["gloss"]["tyndale"],
                "macula_cherith_english": row["english"],
                "macula_berean_gloss": row["gloss"],
            },
            "opengnt_transliteration": word["transliteration"],
            "macula_english": row["english"],
            "macula_raw_tsv_record": dict(row),
        }
        records.append({
            "case_id": f"{abbreviation}_{chapter_verse}_{ognt_pos1}_{mac_pos1}",
            "reference": verse_ref,
            "opengnt": {
                "token_id": case["opengnt_token_id"], "reference": ref_compact, "position": ognt_i,
                "surface": word["greek"], "normalized": normalize(word["greek"]), "lemma": word["lemma"],
                "strongs": ognt_strong, "morphology": word["morph"], "gloss": ognt_gloss,
                "context_before": None, "context_after": None,
            },
            "macula": {
                "token_id": row["xml:id"], "reference": ref_compact, "position": mac_i,
                "surface": row["text"], "normalized": normalize(row["normalized"]), "lemma": row["lemma"],
                "strongs": row["strong"], "morphology": row["morph"], "gloss": row["gloss"],
                "context_before": None, "context_after": None,
            },
            "alignment_status": case["alignment_status"],
            "review": {**case["review"], "evidence": evidence},
            "display": {
                "preferred_gloss_source": "opengnt", "preferred_gloss": ognt_gloss,
                "opengnt_gloss": ognt_gloss, "macula_gloss": row["gloss"], "gloss_provenance": GLOSS_PROVENANCE,
            },
            "notes": json.dumps(notes, ensure_ascii=False, separators=(",", ":")),
        })

    ids = [r["case_id"] for r in records]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate case ids")
    meta = review["output"]
    result = {
        "schema_version": meta["schema_version"], "dataset_id": meta["dataset_id"],
        "created_at": meta["created_at"], "sources": meta["sources"], "alignment_records": records,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    counts = defaultdict(int)
    for r in records:
        counts[r["alignment_status"]] += 1
    return {"records": len(records), "status": dict(counts)}


def validate(output_path: Path, schema_path: Path) -> str:
    try:
        import jsonschema
    except ImportError:
        return "skipped (install it with: pip install jsonschema)"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    data = json.loads(output_path.read_text(encoding="utf-8"))
    validator = jsonschema.validators.validator_for(schema)
    errors = list(validator(schema).iter_errors(data))
    return "0 errors" if not errors else f"{len(errors)} error(s), first: {errors[0].message}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dataset", type=Path, default=ROOT / "greek_interlinear_personal.json")
    parser.add_argument("--macula", type=Path, default=ROOT / "sources/macula/macula-greek-SBLGNT.tsv")
    parser.add_argument("--review", type=Path, default=ROOT / "data/alignment/alignment_review_v1.json")
    parser.add_argument("--schema", type=Path, default=ROOT / "data/alignment/nt_alignment_v1.schema.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/alignment/nt_alignment_v1.json")
    args = parser.parse_args()
    try:
        report = build(args.dataset, args.macula, args.review, args.output)
    except Exception as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Wrote {args.output}\n  {report['records']} records {report['status']}\n  schema validation: {validate(args.output, args.schema)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
