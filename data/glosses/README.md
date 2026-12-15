# data/glosses: contextual English glosses

| File | What it is | In the repository? |
|---|---|---|
| `contextual_gloss_edits_v1.json` | **Your editorial edits**: 126 token glosses that differ from OpenGNT's | Yes (original work) |
| `contextual_glosses_v1.json` | **Generated** file the reader loads: a gloss for every word of John 1 (829 tokens) | No: you build it |

The reader shows these as the **Contextual word gloss** choice in the Gloss dropdown. For any word without an entry, it falls back to the original OpenGNT gloss. The editorial principles behind the edits are in [docs/CONTEXTUAL_GLOSSES.md](../../docs/CONTEXTUAL_GLOSSES.md).

## How the generated file is made

For every word in the covered chapter (John 1), `scripts/build_contextual_glosses.py` takes the OpenGNT gloss from `greek_interlinear_personal.json`. If the edits file has an entry for that word, the edit replaces the OpenGNT gloss. The result: 703 words keep their OpenGNT gloss and 126 carry your edit, for example "to be" becomes "was" and "all" becomes "all things".

Keeping only the edits in the repository means the repository holds your original wording and no OpenGNT text. The OpenGNT part is filled in on each user's machine.

## Step by step

1. **Build the main Greek dataset first.** Follow [the main dataset steps](../README.md#the-main-greek-dataset), or run `python3 scripts/build_all.py` and skip the rest of this list.
2. **Build the glosses:**
   ```bash
   python3 scripts/build_contextual_glosses.py
   ```
   Expected output: `829 token glosses: 126 edited, 703 taken unchanged from OpenGNT`.
3. **Check the file.** Its SHA-256 should be `5bd965f7c89c21a11b66b04a50ef85036c56f5a3190a8b2944a8df96cebe6613`. If you changed the edits file, the checksum will of course differ.

Options: `--dataset`, `--edits` and `--output` change the input and output locations.

The script stops with an error, without writing anything, if an edit refers to a word that does not exist, if the token count does not match `coverage.greek_token_positions`, or if any word would end up with an empty gloss.

## The edits file

`contextual_gloss_edits_v1.json` has a `description`, an `output` block (metadata copied into the generated file: dataset id, editorial status, description, the default note and provenance text, and the `coverage` of the chapter) and the `edits`:

```json
"edits": {
  "43:1:1:3": { "gloss": "was" },
  "43:1:4:2": {
    "gloss": "him",
    "note": "With ἐν, the dative pronoun is rendered 'him' in the phrase 'in him'; it is not shifted or expanded into another token."
  }
}
```

- The key is `book:chapter:verse:word_order`. `word_order` is the word's number within its verse, which is the `#` column in the reader. Book 43 is John.
- `gloss` is the English to show for that word. `note` is optional; without it the default note is used.
- A word that is not listed keeps its OpenGNT gloss.

### Adding or changing an edit

1. Open the verse in the reader, choose **Contextual word gloss**, and note the word's `#`.
2. Add `"43:1:12:5": { "gloss": "your wording" }` to `edits` (use the real verse and word number).
3. Run `python3 scripts/build_contextual_glosses.py` and reload the reader.

### Covering another chapter

The script builds one chapter, taken from `output.coverage.book` and `output.coverage.chapter`, and checks the word count against `coverage.greek_token_positions`. To produce another chapter, change those three values and add edits for it. Covering several chapters at once would need a small change to the script.

## Licensing

`contextual_glosses_v1.json` contains OpenGNT glosses, so it carries OpenGNT's CC BY-NC-SA 4.0 terms (non-commercial, share-alike, attribution). It is not stored in the repository. The edits file contains only your own wording and may be licensed as you wish. See [NOTICE.md](../../NOTICE.md).
