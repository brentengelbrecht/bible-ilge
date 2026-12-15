# data/reference: morphology reference

| File | What it is |
|---|---|
| `morphology.json` | Plain-English meanings of the morphology codes used in the Greek dataset |

Nothing is downloaded: the file is AI-generated and based on the RMAC methodology/meanings.

## What it is used for

When you click a morphology code in the reader (for example `V-2AAI-3S`), the popup splits the code into its markers and explains each one using this file. The letters are read by position, so the same letter can mean different things: `N` is Noun as the first marker, Nominative as a case and Neuter as a gender. A marker that this file does not explain is shown as "Not covered by the morphology reference data" rather than guessed.

The codes follow the RMAC system (Robinson's Morphological Analysis Codes), which is what OpenGNT uses. The wording of the descriptions is the project's own; no text is copied from another resource.

## File structure

| Key | Contents |
|---|---|
| `schemaVersion`, `source`, `generalNote` | Version, a note on the wording, and the note shown at the bottom of the popup |
| `partsOfSpeech` | One-letter parts of speech: `N` Noun, `V` Verb, `A` Adjective, `T` Article, `P` Personal pronoun, and so on |
| `otherPartsOfSpeech` | Word classes written out in full: `CONJ`, `PREP`, `ADV`, `PRT`, `INJ`, `COND`, `HEB`, `ARAM` |
| `cases`, `numbers`, `genders` | `N G D A V`; `S P`; `M F N` |
| `tenses`, `voices`, `moods` | Verb tense (`P I F A R L`), voice and mood letters |
| `persons` | `1`, `2`, `3` |
| `additionalMarkers` | Suffixes after the main code: `P` proper name, `L` location, `T` title, `C` comparative, `S` superlative, `K` crasis, `N` negative, `I` interrogative, `NUI`, `LI`, `PG`, `LG`, `PRI`, `ABB`, `ATT` |

How a code is read:

- Most words: `POS-CNG[-extra]`, for example `N-ASF` = Noun, Accusative, Singular, Feminine.
- Verbs: `V-TVM-PN`, for example `V-PAI-3S` = Verb, Present, Active, Indicative, Third person, Singular. A leading `2` on the tense means second form (`V-2AAI-3S` is second aorist). Participles end in case, number and gender (`V-PAP-NSM`); infinitives have no ending (`V-PAN`).
- Pronouns: personal `P-1GS` (person, case, number) or `P-GSM`; reflexive `F-3ASM`; possessive `S-1SASF` (person, possessor number, case, number, gender).
- Word classes such as `CONJ-N` (negative conjunction) or `PRT-I` (interrogative particle) take a suffix from `additionalMarkers`.

## Adding or correcting a meaning

Edit the relevant object in `morphology.json` and reload the reader. For example, to explain a new suffix, add it to `additionalMarkers`:

```json
"OI": "Other indeclinable"
```

The reader has been checked against all 1,111 distinct codes in the current dataset, and each one is fully explained. If you build the dataset from a different OpenGNT version, click through new codes and add anything that appears as "Not covered".

## Licensing

Original to this project, so you may license it as you wish. The RMAC code system itself is Maurice Robinson's work; this file describes it in the project's own words and does not contain his tables.
