# data/lexicon: Strong's lexicon

| | |
|---|---|
| File | `tbesg.txt` (not stored in the repository; you download it) |
| What it is | TBESG: the Translators Brief lexicon of Extended Strongs for Greek, from STEPBible. Short Abbott-Smith-based definitions for every Strong's number, including the extended numbers used by the tagged Greek texts |
| Used by | The Strong's popup in the reader (click a Strong's number) |
| Licence | CC BY 4.0, data created by STEPBible.org based on work at Tyndale House, Cambridge |
| Pinned version | STEPBible-Data commit `805360e477f2668119806241fb2eea07544b765e` (2025-04-16) |
| Size / SHA-256 | 4,736,912 bytes / `312f723d7b8ef263bbdfb0451c9b8057125804dfff390b6f8544cff2a84b57f4` |

## Why you download it instead of getting it from this project

The header of the file asks people not to redistribute it themselves and to refer others to <https://github.com/STEPBible>, so that corrections reach everyone from one source. This project therefore does not store a copy: you fetch it from STEPBible.

## Option A: with the script (recommended)

From the project root:

```bash
python3 scripts/fetch_sources.py --only tbesg
```

The script downloads the pinned version, checks the size and SHA-256, and saves it as `data/lexicon/tbesg.txt`. If the file is already there and correct, it does nothing.

## Option B: by hand

1. Open the pinned file in your browser:
   <https://github.com/STEPBible/STEPBible-Data/blob/805360e477f2668119806241fb2eea07544b765e/Lexicons/TBESG%20-%20Translators%20Brief%20lexicon%20of%20Extended%20Strongs%20for%20Greek%20-%20STEPBible.org%20CC%20BY.txt>
2. Click **Raw** (or the download icon) and save the file.
3. Rename it to exactly `tbesg.txt` and put it in this folder (`data/lexicon/`).
4. Check the checksum: `shasum -a 256 data/lexicon/tbesg.txt` (macOS, Linux) or `Get-FileHash data\lexicon\tbesg.txt -Algorithm SHA256` (Windows PowerShell). It must match the value in the table above. If you used a different version the checksum will differ; the reader may still work, but it has only been tested with this one.

## File format

Tab-separated text. The file starts with a licence notice and field descriptions, then the entries. The reader reads these columns and ignores every line with fewer than eight:

| Column | Content |
|---|---|
| 0 | Extended Strong's number (eStrong), for example `G0976` |
| 1 | disambiguated Strong's (dStrong) |
| 2 | unified Strong's (uStrong) |
| 3 | Greek word |
| 4 | transliteration |
| 5 | morphology of the lexical form |
| 6 | short gloss |
| 7 and later | longer meaning |

## Updating

A newer commit of the file exists upstream (`5de0a47`, 2026-11-02, 71 bytes larger). To try it, change `STEPBIBLE_COMMIT` and the TBESG `sha256` in `scripts/fetch_sources.py`, run `python3 scripts/fetch_sources.py --only tbesg --force`, and check the Strong's popup. It has not been tested.

## Attribution

The reader's footer and [NOTICE.md](../../NOTICE.md) credit STEPBible.org and Tyndale House as CC BY 4.0 requires. Keep both if you redistribute the reader.

## Troubleshooting

- The Strong's popup says the lexicon could not be loaded: the file is missing, misnamed, or the page was opened as `file://`. Run the script above and open the reader at `http://localhost:8000/interlinear_bible_reader.html`.
- `checksum mismatch` from the script: the download was cut short. Run it again.
