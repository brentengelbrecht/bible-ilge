# Reader update v1.1 — visible preferred-gloss editor

## User-reported issue
The preferred-word editor in v1 was too easy to miss in the Alignment column. It was presented as a small field pre-populated with the currently displayed lower-layer gloss, which could look like ordinary read-only text rather than an editable control.

## Correction
- Renamed the column heading to **Alignment / your English word**.
- Gave the editor a visibly bordered, tinted panel in each token's Alignment cell.
- Added the explicit label **Your English word**.
- The input now starts blank when no user override exists and shows the prompt **Type your preferred word**. This makes it clear that the field is for entering an exception, not merely displaying the lower-layer gloss.
- Added a larger, higher-contrast input and clearly labelled **Save word** and **Clear** controls.
- Kept the reviewed alignment status visible above the editor.

## Behaviour
Enter the preferred English word in the Alignment column and select **Save word** (or press Enter while in the field). The reader applies that value to the corresponding token's English Gloss display. **Clear** removes the user override and restores the selected lower gloss layer. The sparse overlay remains separate from source and editorial gloss datasets.

## Validation
- Inline JavaScript extracted from the HTML passes `node --check`.
- The existing Playwright smoke test was attempted, but browser navigation was blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). Manual browser verification remains required.
