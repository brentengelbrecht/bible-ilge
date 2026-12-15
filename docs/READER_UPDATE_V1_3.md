# Reader update v1.3 — make gloss editing discoverable

This update addresses the report that the preferred-word editor was not apparent in the page.

- Moved the Alignment / edit English word column directly beside English gloss, before Morphology.
- Added a visible instruction above the table explaining where to enter a preferred gloss and how Save word / Clear work.
- Highlighted the edit column and retained the per-token input, Save word, and Clear controls.
- Added an explicit editing label in Cards view.
- Retained sparse user-overlay precedence and browser storage/import/export behavior.

Validation: inline JavaScript syntax checked with `node --check`. This is a source/layout validation; a live browser interaction test has not been completed.
