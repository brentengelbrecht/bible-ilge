# Reader updates v1

## User gloss overlay

The user's preferred English words form a sparse overlay. The precedence is:

1. User preferred gloss for this exact token, if present.
2. The selected lower gloss layer (contextual word gloss or OpenGNT source gloss).
3. Existing source fallback (OpenGNT, then Tyndale).

Removing an override exposes the lower layer again. The overlay is stored separately in browser `localStorage` under `bible-ilge.user-gloss-overrides.v1`; it does not mutate any source or editorial dataset.

Token keys use `book:chapter:verse:word-order`, with Greek and Strong's metadata checked before applying a saved override so a changed token is not silently assigned an old preference.

## Backup format

JSON backups use schema identifier `bible-ilge-user-glosses-v1` and contain an `overrides` object keyed by token identity. Import validates the schema and token-key format, then replaces the current local overlay. Export before moving browsers/devices or clearing site data.

## Alignment column

The Alignment column continues to show the reviewed alignment status and adjudication metadata. Its preferred-word editor writes only to the sparse user gloss overlay. It does not change alignment records or alignment status.

## Modal scrolling

Morphology and Strong's dialogs lock the background page, contain overscroll within their backdrops/content, and restore the prior inline scroll styles when the final open dialog closes.

## Verification

The updated inline JavaScript passes `node --check`. Browser automation could not be completed in this environment because Chromium navigation to the local test server was blocked by the environment's administrator policy. Manual verification in a normal browser remains part of release QA.
