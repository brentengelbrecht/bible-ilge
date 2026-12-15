# Bible-Ilge — Greek-English Interlinear Reader

## Purpose

This application is not meant to be a scholarly investigation or study tool.
It's meant to provide easy access to New Testament Greek text and a simplistic association with an English translation.
It is meant to be self-contained and work offline with no/minimal Internet access.

## Set up the data

The reader needs data files that are built from third-party sources (the Greek text, the lexicon, the alignment and contextual gloss files). They are not stored in the repository. Build them with one command:

```bash
python3 scripts/build_all.py        # on Windows: py scripts\build_all.py
```

It downloads the pinned, checksummed sources and generates every file the reader needs (about 10 seconds; Python 3.9+, no extra packages). Step-by-step instructions, manual alternatives and the expected checksums are in [data/README.md](data/README.md), with a README in each data subfolder.

## Run the reader

Serve this directory over HTTP (the reader uses `fetch()` for its local data files):

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/interlinear_bible_reader.html>. The reader uses CDN-hosted Tailwind CSS, Font Awesome, and Google Fonts.

## Reader updates in this package

- **Sparse user gloss overlay:** a preferred English word is the top-level display layer and overrides the selected lower gloss for that token only. Tokens without an override continue to use the selected contextual/OpenGNT gloss. Original source and editorial glosses remain unchanged. Clearing an override restores the lower gloss automatically.
- **My gloss column:** an always-visible, narrow **My gloss** box sits beside the English gloss (the alignment status is no longer shown in the table or cards; the 41 reviewed alignment records are still loaded). Click it and type; it saves on Enter, Tab or click-away (Tab moves to the next word, Esc cancels). Faint grey text shows the underlying gloss; typing that same gloss is not stored as an override. Edited words are marked in the English gloss column, a **×** button removes an override, and an Undo toast follows every change. The alignment dataset itself is not changed.
- **Local persistence and backup:** preferences are saved in this browser's `localStorage`. Use **Export my glosses** to create a JSON backup and **Import backup** to restore one. Import replaces the current local overlay.
- **Modal scrolling:** morphology and Strong's lookup dialogs contain their own scrolling and lock the dimmed page while open.

User preferences are browser-local; they are not written into the Greek dataset, source glosses, contextual gloss data, or alignment records. Back up preferences before clearing browser site data or moving to another device.

## Sources and alignment

The project builds the OpenGNT-based Greek dataset, the contextual gloss file and the 41 reviewed OpenGNT–MACULA alignment records from their sources (see [data/README.md](data/README.md)), and includes the John contextual-reading files and the morphology reference data. Alignment statuses remain unchanged. Tokens outside the reviewed alignment sample are labelled **Not reviewed**; this does not mean they are unaligned.

OpenGNT source glosses and the contextual gloss layer remain lower display layers. User preferences are a sparse overlay only.

## Contextual English coverage

Contextual readings are stored one file per book in `data/readings/` (currently `43_john_contextual_readings_v1.json`, holding **John 1:1–51 and John 2:1–25, 76 verses**), with `data/readings/index.json` listing which books have a file. The reader loads a book's file when that book is selected in the book dropdown and unloads it when you switch to another book; books without a file simply show no contextual reading. To add a book, create `<book number>_<name>_contextual_readings_v1.json` with a `chapters` object (see the John file) and add its number and file name to `index.json`. John 2 is a first editorial draft and requires review against the Greek before publication. John 3–21 remain outstanding: 802 additional readings are required to complete the Gospel of John (878 verses total).

## Verse links and notes

- The link button beside the verse selector copies a link to the current verse, for example `…/interlinear_bible_reader.html#43:1:1` (book, chapter, verse). Opening that link, or pasting it into the address bar, sets the book, chapter and verse dropdowns. The address bar follows the verse you are reading. Clipboard copying needs `http://localhost` or HTTPS; elsewhere the reader shows the link in a prompt to copy by hand.
- **My notes** (a text area above the credits) holds the note for the verse you are viewing; every note is keyed to a verse (`book:chapter:verse`). It saves automatically, shows again whenever you reopen that verse, and a row of chips lists the other verses that have notes. Verse links pasted into a note show as clickable chips under the box; Ctrl/Cmd+click on a link inside the box works too.
- Notes are stored with the glosses (`verse_notes` in the same saved object), and **Export my glosses / Import backup** include them. A single note saved by the first version of this feature is moved to the verse in view the first time the page loads.

## Credits and licensing

The Greek text, morphology and glosses come from the Open Greek New Testament Project (Eliran Wong, <https://github.com/eliranwong/OpenGNT/>), licensed CC BY-NC-SA 4.0: **non-commercial use only**, with attribution and share-alike. The lexicon is from STEPBible / Tyndale House (CC BY 4.0), and the alignment comparison data from MACULA Greek (CC BY 4.0). Full credits, links and the list of files each applies to are in [NOTICE.md](NOTICE.md); the reader also shows them in its footer.

## Package contents

- `interlinear_bible_reader.html` — updated reader
- `greek_interlinear_personal.json` — Greek interlinear dataset (generated by `scripts/build_greek_interlinear.py`)
- `data/` — metadata, morphology, readings, gloss, alignment and lexicon data; see [data/README.md](data/README.md)
- `sources/` — raw third-party downloads (created by `scripts/fetch_sources.py`, not committed)
- `NOTICE.md` — credits and licensing
- `docs/` — project specification and implementation notes
- `scripts/` — download and build scripts: `build_all.py` runs `fetch_sources.py`, `build_greek_interlinear.py`, `build_contextual_glosses.py` and `build_alignment.py` in order. (`run.py` is an older, superseded first version of the main build and is not used.)
