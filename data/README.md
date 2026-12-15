# Data setup

The reader needs several data files. This page lists them, says which ones come with the project and which you build yourself from the upstream sources, and gives one command that does it all. Each subfolder has its own README with the full step-by-step details.

## Quick start

Requirements: Python 3.9 or newer (standard library only; tested with 3.12), an internet connection, and about 140 MB of free disk space (roughly 107 MB of downloads in `sources/` plus the generated files).

From the project root:

```bash
python3 scripts/build_all.py        # on Windows: py scripts\build_all.py
python3 -m http.server 8000
```

Then open <http://localhost:8000/interlinear_bible_reader.html>. Open it through `http://localhost`, not by double-clicking the HTML file: the reader loads its data with `fetch()`, which browsers block for `file://` pages.

The build took about 7 seconds on a normal connection. It is safe to run again: files that are already downloaded are checked by checksum and skipped.

## What the reader loads

| File | What it is | How you get it | Details |
|---|---|---|---|
| `greek_interlinear_personal.json` (project root) | Greek text, lemma, morphology code, transliteration, Strong's number and English glosses for every word, grouped by verse | Generated from OpenGNT | [Main dataset](#the-main-greek-dataset) below |
| `data/lexicon/tbesg.txt` | Strong's lexicon shown in the Strong's popup | Downloaded from STEPBible | [lexicon/README.md](lexicon/README.md) |
| `data/alignment/nt_alignment_v1.json` | 41 reviewed OpenGNT–MACULA token alignments | Generated from your review file, OpenGNT and MACULA | [alignment/README.md](alignment/README.md) |
| `data/glosses/contextual_glosses_v1.json` | Contextual English glosses for John 1 | Generated from OpenGNT plus your editorial edits | [glosses/README.md](glosses/README.md) |
| `data/readings/` | Verse-level contextual English readings, one file per book | Included in the project | [readings/README.md](readings/README.md) |
| `data/reference/morphology.json` | Plain-English meanings of the morphology codes | Included in the project | [reference/README.md](reference/README.md) |
| `data/metadata/books.json` | Book numbers and names | Included in the project | [metadata/README.md](metadata/README.md) |

The reader needs the Greek dataset, `books.json`, `morphology.json`, the alignment file and the contextual glosses at start-up, and shows an error if one is missing. The lexicon and the readings load separately: the reader still opens without them and tells you what is missing when you use the feature.

## Included files and generated files

The files marked "Included" are the project's own work (judgments, wording, editorial edits). They contain no upstream data tables, so they live in the repository and can be used freely.

The files marked "Generated" or "Downloaded" are built from third-party data and are not stored in the repository, for three reasons:

- **Licences.** OpenGNT is licensed CC BY-NC-SA 4.0 (non-commercial, share-alike), so anything derived from it carries those terms. STEPBible asks that its lexicon file not be redistributed and that people be pointed to its GitHub instead.
- **Size.** The main dataset is about 23 MB.
- **Reproducibility.** Every download is pinned to an exact upstream commit or tag and checked against a SHA-256 checksum, so everyone gets identical files.

`.gitignore` lists the generated files so they are not committed by accident. Delete a line there if you decide to publish that file.

## The build steps

`python3 scripts/build_all.py` runs these four scripts in order. Each one also works on its own.

| Step | Script | Reads | Writes |
|---|---|---|---|
| 1 | `scripts/fetch_sources.py` | the internet | `sources/opengnt/*.csv`, `sources/macula/*.tsv`, `data/lexicon/tbesg.txt` |
| 2 | `scripts/build_greek_interlinear.py` | `sources/opengnt/*.csv` | `greek_interlinear_personal.json` |
| 3 | `scripts/build_contextual_glosses.py` | `greek_interlinear_personal.json`, `data/glosses/contextual_gloss_edits_v1.json` | `data/glosses/contextual_glosses_v1.json` |
| 4 | `scripts/build_alignment.py` | `greek_interlinear_personal.json`, `sources/macula/*.tsv`, `data/alignment/alignment_review_v1.json` | `data/alignment/nt_alignment_v1.json` |

Steps 3 and 4 need the output of step 2. Use `python3 scripts/build_all.py --skip-fetch` if the sources are already in place, and `python3 scripts/fetch_sources.py --only opengnt` (or `macula`, `tbesg`) to fetch just one group.

### The main Greek dataset

`greek_interlinear_personal.json` is the core of the reader. To build it by hand:

1. Download two files from the [OpenGNT repository](https://github.com/eliranwong/OpenGNT/tree/0029589cccd50bd48b1941aa041a956de6c29ac4), the version the project is pinned to:
   - `OpenGNT_BASE_TEXT.zip`
   - `OpenGNT_keyedFeatures.csv.zip`
2. Unzip them. You get `OpenGNT_version3_3.csv` and `OpenGNT_keyedFeatures.csv`.
3. Put both in `sources/opengnt/` (create the folders if needed). `fetch_sources.py` does steps 1 to 3 for you.
4. Run `python3 scripts/build_greek_interlinear.py`.
5. The script joins the two files on the OpenGNT word number and checks the result. Expected: 7,941 verses, 138,013 words, no missing lemmas, morphology or Strong's numbers, and `missing_contextual_gloss` of 2 (two words have no OpenGNT contextual gloss in the source; this is normal). If a check fails, the script stops without writing the file.

You can point the script at other locations with `--version`, `--keyed` and `--output`.

## Expected checksums

If your files match these SHA-256 values, they are byte-identical to the ones the reader was developed and tested with. Check one with `shasum -a 256 <file>` (macOS, Linux) or `Get-FileHash <file> -Algorithm SHA256` (Windows PowerShell).

| File | SHA-256 |
|---|---|
| `sources/opengnt/OpenGNT_version3_3.csv` | `d2853da46d1f3942c5155a7017b4f8c90906c7ba34c2373f5f4e1e39d7fea721` |
| `sources/opengnt/OpenGNT_keyedFeatures.csv` | `bd8813b2380c74ce5d7de693079e4f715cc452736ae430124f40058ef3bd36cf` |
| `sources/macula/macula-greek-SBLGNT.tsv` | `3885a41da3e2cafd3353f4b5d7b5c4be57fc02282a755fe65a94e73387b2e695` |
| `data/lexicon/tbesg.txt` | `312f723d7b8ef263bbdfb0451c9b8057125804dfff390b6f8544cff2a84b57f4` |
| `greek_interlinear_personal.json` | `0fd3744a1e49affb213a21d3b8185e0ec70c2c11ba5693fcd53013fed2772227` |
| `data/glosses/contextual_glosses_v1.json` | `5bd965f7c89c21a11b66b04a50ef85036c56f5a3190a8b2944a8df96cebe6613` |
| `data/alignment/nt_alignment_v1.json` | `d03922b491da6de3a4eabad492d6020e141f389af78469333ee3409f5fb1a9ca` |

## Sources and licences

| Source | Used for | Licence | Pinned version |
|---|---|---|---|
| [OpenGNT](https://github.com/eliranwong/OpenGNT) (Eliran Wong) | Greek text, morphology, glosses | CC BY-NC-SA 4.0, **non-commercial only** | commit `0029589` (2022-04-21) |
| [MACULA Greek](https://github.com/Clear-Bible/macula-greek) (Clear Bible), SBLGNT edition | Alignment comparison tokens | CC BY 4.0 | tag `24.06.17` |
| [STEPBible TBESG](https://github.com/STEPBible/STEPBible-Data) (Tyndale House) | Strong's lexicon | CC BY 4.0 | commit `805360e` (2025-04-16) |

Because OpenGNT is non-commercial, the generated Greek data may be used for non-commercial purposes only. The credits the reader must show, and which files each licence covers, are in [NOTICE.md](../NOTICE.md).

## Updating to newer upstream data

The pinned versions and checksums are at the top of `scripts/fetch_sources.py`. To try a newer version:

1. Change the pin (commit or tag) and the `sha256` value for that source.
2. Delete the old copy under `sources/` (or run `fetch_sources.py --force`), then run `python3 scripts/build_all.py`.
3. The main build script checks the expected word and verse counts and stops with a clear message if the upstream structure has changed.
4. Open the reader and spot-check it. Update the checksum tables in this page and the subfolder READMEs.

A newer STEPBible TBESG commit exists (`5de0a47`, 2026-11-02, 71 bytes larger than the pinned file). It has not been tested with the reader.

## Troubleshooting

- **`checksum mismatch` when downloading.** The download was cut off or the upstream file changed. Run the command again; if it keeps failing, see "Updating" above.
- **The download is blocked (firewall, proxy, offline).** Download the files by hand using the steps in each subfolder's README, put them where the table in [Quick start](#quick-start) says, and run `python3 scripts/build_all.py --skip-fetch`. If you already have the OpenGNT CSV files, copy them into `sources/opengnt/` with their original names; the fetch script verifies them and keeps them.
- **`python3: command not found`.** On Windows use `py` instead of `python3`. Install Python 3.9 or newer from python.org if neither works.
- **The reader shows an error naming a data file.** That file is missing or empty. Run `python3 scripts/build_all.py`. Check that you opened the page through `http://localhost:8000`.
