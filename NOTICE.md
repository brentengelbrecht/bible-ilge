# Credits and licensing

This project is a personal, **non-commercial** Greek–English interlinear reader. It uses the following third-party data.

## Open Greek New Testament Project (OpenGNT)

**Open Greek New Testament Project**
Developer: Eliran Wong [BibleBento.com](https://biblebento.com/); [Contact](https://biblebento.com/contact/contactform.php)
Source at <https://github.com/eliranwong/OpenGNT/>

Licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-nc-sa/4.0/). Permissions beyond the scope of this license may be available via the [OpenGNT contact form](https://biblebento.com/contact/contactform.php). Commercial use is not granted by that license.

Other credits requested by OpenGNT: TANTT data from Tyndale House, Cambridge (https://www.tyndalehouse.com/) and STEP Bible (https://www.stepbible.org/).

**Files that contain or are derived from OpenGNT** (and so carry the same CC BY-NC-SA 4.0 terms). None of them is stored in the repository; `scripts/build_all.py` creates them (see [data/README.md](data/README.md)):

- `sources/opengnt/OpenGNT_version3_3.csv` and `sources/opengnt/OpenGNT_keyedFeatures.csv` (unmodified downloads)
- `greek_interlinear_personal.json` (compiled into a verse-grouped structure by `scripts/build_greek_interlinear.py`)
- `data/glosses/contextual_glosses_v1.json` (OpenGNT token glosses with the project's editorial edits applied)
- `data/alignment/nt_alignment_v1.json` (contains OpenGNT token data alongside MACULA data)

## STEPBible / Tyndale House: TBESG lexicon

`data/lexicon/tbesg.txt`: Translators Brief lexicon of Extended Strongs for Greek, data created by [STEPBible.org](https://www.stepbible.org/) based on work at Tyndale House Cambridge, licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The file's own header asks that people do not redistribute it themselves and instead refer others to <https://github.com/STEPBible>, so this project downloads it with `scripts/fetch_sources.py` and does not store a copy.

## MACULA Greek and SBLGNT

Comparison tokens in `data/alignment/nt_alignment_v1.json` come from MACULA Greek by Clear Bible, Inc. (https://github.com/Clear-Bible/macula-greek), built on the SBL Greek New Testament by the Society of Biblical Literature and Logos Bible Software (https://sblgnt.com/). Both are licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The MACULA repository notes that copyright statements for its individual sources are in its own license file.

## Morphology codes

`data/reference/morphology.json` describes the RMAC (Robinson's Morphological Analysis Codes) parsing system in the project's own wording.

## Original to this project

The following are original to this project and contain no third-party data tables: the contextual English readings in `data/readings/`, `data/glosses/contextual_gloss_edits_v1.json` (editorial edits), `data/alignment/alignment_review_v1.json` (review judgments), `data/reference/morphology.json`, `data/metadata/books.json`, the reader (`interlinear_bible_reader.html`), the scripts, the docs, and the user-entered glosses and notes. The project's code is open source; no separate licence has yet been declared for these data files.

## Notes

- Credit wording for OpenGNT is taken from its README; check <https://github.com/eliranwong/OpenGNT/> for the current text before redistributing.
- This is a summary of upstream terms, not legal advice. For any use beyond personal, non-commercial study, confirm with the original licensors.
