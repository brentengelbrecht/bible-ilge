# Reader update validation — v1

- Inline JavaScript syntax: **passed** with `node --check`.
- HTML element IDs: **passed**; no duplicate IDs found.
- Required reader data files: **present** (Greek dataset, books metadata, morphology reference, alignment data, contextual gloss data, John 1 contextual readings, and TBESG lexicon).
- Dataset scope: 7,941 verse records; John contains 878 verses.
- John verse-level contextual reading file: 51 readings (John 1 only). John 2–21 have no contextual readings yet; 827 remain.
- Alignment file: 41 records; original alignment data retained.
- User overlay logic: **passed** isolated JavaScript checks for lower-layer selection, user override precedence over contextual and OpenGNT glosses, browser storage write, and clearing an override to restore the lower gloss.
- Source preservation: original Greek dataset, source gloss datasets, alignment data, morphology reference, lexicon, and scripts were not edited by this reader update.
- Browser UI smoke test: **not completed**. Chromium navigation to the local HTTP test server was blocked by the environment's administrator policy (`ERR_BLOCKED_BY_ADMINISTRATOR`). Manual browser QA remains required for visual layout, scrolling/touch behavior, and import/export interaction.

## Implemented

- Sparse user gloss overlay in browser `localStorage`.
- Preferred English word editor in Alignment column and Cards view.
- Overlay-first gloss resolution; clear restores selected lower layer.
- JSON export and import/restore for user gloss preferences.
- Background scroll lock and overscroll containment for morphology and Strong's dialogs.
- Development specification updated so all 878 John contextual readings (51 existing + 827 still required) are mandatory release scope.


## Follow-up correction v1.1
The Alignment-column preferred-word control was made substantially more visible after user feedback: explicit heading and label, blank editable input with prompt, high-contrast border, Save word and Clear controls. Inline JavaScript passes `node --check`. Browser smoke testing remains blocked by the environment. See `READER_UPDATE_V1_1.md`.
