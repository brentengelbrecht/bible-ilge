# BIBLE_ILGE — Historical Project Context

**Filename:** `BIBLE_ILGE_HISTORICAL_CONTEXT.md`  
**Project:** `bible-ilge` — Greek Interlinear Bible Reader  
**Prepared:** 20 December 2026  
**Purpose:** Comprehensive historical handover for a future AI or human development agent.

> **Evidence and status note:** This document consolidates the project context recoverable from prior conversations, uploaded files, Library artifacts and recorded decisions. It intentionally distinguishes user decisions, inspected source facts, prior assistant-reported results, proposals and unfinished work. Historical figures and generated-file claims are not treated as freshly verified merely because they appeared in an earlier conversation. When a claim is labelled *historical/unverified*, re-run the relevant inspection before relying on it.

---

## Contents

1. [Executive summary](#1-executive-summary)
2. [Project purpose and audience](#2-project-purpose-and-audience)
3. [Chronology and development history](#3-chronology-and-development-history)
4. [Existing application and versions](#4-existing-application-and-versions)
5. [New Testament source data](#5-new-testament-source-data)
6. [Gloss philosophy and decisions](#6-gloss-philosophy-and-decisions)
7. [MACULA integration and word alignment](#7-macula-integration-and-word-alignment)
8. [Morphology and grammatical explanations](#8-morphology-and-grammatical-explanations)
9. [Lexicon and TBESG](#9-lexicon-and-tbesg)
10. [Septuagint / LXX expansion](#10-septuagint--lxx-expansion)
11. [Data architecture and contracts](#11-data-architecture-and-contracts)
12. [Offline operation, storage and future platforms](#12-offline-operation-storage-and-future-platforms)
13. [Licensing, attribution and distribution](#13-licensing-attribution-and-distribution)
14. [Artifacts, outputs and how they were derived](#14-artifacts-outputs-and-how-they-were-derived)
15. [Testing, validation and quality requirements](#15-testing-validation-and-quality-requirements)
16. [Current state and outstanding work](#16-current-state-and-outstanding-work)
17. [Instructions and constraints for the next agent](#17-instructions-and-constraints-for-the-next-agent)
18. [Known uncertainties and verification register](#18-known-uncertainties-and-verification-register)
19. [Suggested immediate execution plan](#19-suggested-immediate-execution-plan)
20. [Appendices: schemas, identifiers and terminology](#20-appendices-schemas-identifiers-and-terminology)

---

## 1. Executive summary

`bible-ilge` is an offline-capable Greek Bible interlinear reader. The existing implementation is a browser application built with HTML, CSS and vanilla JavaScript. It currently reads the Greek New Testament from an OpenGNT-derived JSON dataset and uses a local TBESG text file for Strong's-number lookups.

The intended product is free and publicly distributable, provided that every included text, lexical resource, gloss and derived dataset has suitable redistribution rights and the required attribution.

The user wants an accessible tool for ordinary Bible readers, not a specialist scholarly workstation. The central experience is to read a verse in Greek and see the words, transliteration, concise English glosses and lexical references. The application should gradually add useful morphology and grammatical explanations without becoming intimidating or making unsupported claims about Greek grammar.

The project has several connected strands:

- Preserve and improve the existing New Testament reader.
- Improve English glosses, using contextual wording as the default while retaining source glosses.
- Investigate MACULA SBLGNT as an additional source of Greek linguistic data and glosses.
- Resolve or explicitly document uncertain word-level alignments between OpenGNT and MACULA.
- Add an expanded Septuagint collection as a separate dataset.
- Create a reviewed morphology and grammar reference layer.
- Keep source data immutable and separate it from generated and user-edited data.
- Keep core operation offline and independent of a backend.
- Maintain provenance and licensing information throughout.

A particularly important unfinished task is the investigation of **41 ambiguous OpenGNT/MACULA word alignments**. The intended outputs are a CSV and a detailed Markdown report. A previous attempt to create these files failed because the user-visible Python file-generation tool was rate-limited. Neither output should be treated as having been successfully created.

### Highest-priority work

1. Reopen the actual OpenGNT JSON and MACULA archive.
2. Re-run the alignment procedure and independently confirm the 41-case count.
3. Generate and validate `nt_ambiguous_alignment_cases.csv`.
4. Generate and validate `nt_ambiguous_alignment_report.md`.
5. Complete the NT source/gloss data contract, including removal of Mounce.
6. Finalise the contextual/user gloss architecture.
7. Continue LXX source and licensing work before creating an LXX dataset.

---

## 2. Project purpose and audience

### 2.1 Product intention

The reader is intended to make the original Greek Bible more accessible. It is not intended to replace a translation or to present a full critical apparatus.

A normal user should be able to:

- Navigate books, chapters and verses.
- Read the Greek text.
- See a transliteration.
- See an English gloss for each Greek word.
- Look up a Strong's number in a local lexicon.
- Search the corpus.
- Learn what a morphology code means.
- Eventually see concise explanations of relevant grammatical features.
- Eventually use both the Greek New Testament and an expanded Greek Septuagint.

### 2.2 Audience and tone

The user explicitly said the app is not intended to be scholarly in emphasis; it should be accessible to regular people. Accuracy is still essential. The right approach is to hide unnecessary complexity by default while retaining source detail and provenance for anyone who wants it.

Avoid:
- Dense grammatical jargon without explanation.
- Treating a morphology code as self-explanatory.
- Turning every word gloss into a fluent English translation.
- Overstating the meaning of tense/aspect forms.
- Presenting inferred alignments or glosses as original source data.

Prefer:
- Concise, contextual glosses.
- Plain-English explanations.
- Clear indications of source and uncertainty.
- Optional detail rather than forcing all technical material into the main reading view.

### 2.3 Public distribution objective

The user wants a free, publicly available reader. This objective is subject to rights and licence checks. Personal-use permission for a dataset is not automatically permission to redistribute that dataset or derived material.

---

## 3. Chronology and development history

The following chronology is reconstructed from recorded project conversations and context. Dates are conversation timestamps where available, not necessarily source-file creation dates.

### 3.1 Initial reader and dataset review — November 2026

The project began with an HTML/JavaScript Greek New Testament interlinear reader and a local OpenGNT-derived dataset.

The application was reviewed and its main capabilities documented. A later version was named:

- `interlinear_bible_reader_morphology_reordered.html`
- `greek_interlinear_personal.json`

A prior assistant review reported that this version contained:
- 27 New Testament books.
- 7,941 verse records.
- 138,013 words.
- Morphology for all words.
- OpenGNT and Tyndale House glosses.
- Local TBESG Strong's lookup.
- RMAC morphology explanations.
- Table/card views, search, navigation and font controls.

These are historical review results. The exact version and counts should be rechecked against the current files before being used as release claims.

### 3.2 Dataset completeness and gloss discussion — 4 November 2026

The user supplied or confirmed dataset completeness figures:

| Field | Reported coverage |
|---|---:|
| Greek text | 100% |
| Transliteration | 100% |
| Lemma | 100% |
| Morphology | 100% |
| Strong's | 100% |
| Tyndale House gloss | 100% |
| OpenGNT gloss | 99.9986% (two missing) |
| Morphology-code types | 1,111 |

The dataset was also reported as containing 138,013 words across 7,941 verses.

The user accepted a layered gloss approach and explicitly wanted to be able to edit the gloss for any word, not just content words with Strong's numbers.

A prior design proposal used fields such as:
- `opengntGloss`
- `tyndaleGloss`
- `derivedGloss`
- `userGloss`

The proposed priority was user gloss > derived/contextual gloss > OpenGNT > Tyndale. This was a proposal for the application display/resolution logic, not a decision to alter the original source records. Preserve all original source values regardless of display priority.

### 3.3 MACULA investigation — 4 November 2026 onward

The project considered MACULA as an additional Greek NT linguistic source.

Prior discussion identified:
- Word-level Greek text.
- Lemma.
- Morphology.
- Strong's number.
- Berean gloss.
- Cherith gloss.
- TSV as a practical word-level import format.
- Lowfat XML as a richer source for syntax and relationships.

The user later provided `macula-greek-24.06.17.zip` for comparison with the OpenGNT-derived data.

A critical caution emerged: MACULA SBLGNT and OpenGNT should not be assumed to share exactly the same tokenisation or word positions. MACULA's relevant data is SBLGNT-based, and prior discussion also noted that MACULA distributions can contain other Greek text traditions such as Nestle 1904. Select the correct SBLGNT resource explicitly.

### 3.4 Reader morphology and data architecture decisions — 4 November 2026

The user accepted a separation between:
1. Original source datasets.
2. Application reference data.
3. Generated and user data.

The governing rule is that source datasets are preserved and read-only; generated or user-edited material must not overwrite the sources.

The user also emphasised that grammatical explanations must be accurate, grounded in established Koine Greek grammars, and appropriately qualified where grammarians disagree or where a form does not map neatly to an English tense.

### 3.5 Contextual gloss decision — November 2026

The user compared the English wording of a verse in BibleHub with the reader's wording and asked why they differed. The discussion established that word glosses can vary because a gloss may reflect a lexical range, a source's editorial convention, or the immediate context.

The user agreed that the default should be a contextual gloss, because the reader is intended for ordinary readers rather than scholarly lexical study.

This does not mean rewriting or replacing the source glosses. Contextual glosses should be an additional application layer with provenance.

### 3.6 Latest documented HTML upload — December 2026

A file named `interlinear_bible_reader.html` was uploaded and inspected. It is a single-page HTML document of approximately 699 lines. Its contents are described in §4.

The uploaded version still includes a Mounce option in its gloss selector. The user had previously requested that Mounce data be dropped. This is an outstanding consistency issue: the current uploaded HTML does not yet reflect that earlier decision.

### 3.7 Repeated attempt to generate ambiguous alignment deliverables

The user asked for a CSV and readable report for 41 ambiguous NT word-alignment cases, then corrected an earlier count from 42 to 41. Several attempts to generate these files through the user-visible Python tool failed with `ChatGPTAgentToolRateLimitException`.

The files were not created. The user subsequently asked for a full project handover and then requested this more comprehensive historical record.

---

## 4. Existing application and versions

### 4.1 Uploaded file inspected

The current conversation includes the uploaded file:

`interlinear_bible_reader.html`

It was fully loaded and inspected (approximately 699 lines). The inspected file is the best directly available evidence for the current HTML structure, but it may not be the latest historical application version. A prior conversation identified `interlinear_bible_reader_morphology_reordered.html` as a later or preferred version paired with `greek_interlinear_personal.json`.

Do not assume these filenames represent identical code. Compare them if both are available.

### 4.2 Technology and dependencies

The current uploaded HTML uses:
- HTML5.
- CSS.
- Vanilla JavaScript.
- Tailwind CSS from `https://cdn.tailwindcss.com`.
- Font Awesome 6.4.0 from cdnjs.
- Google Fonts: Gentium Plus and Inter.

The Greek text uses Gentium Plus; the general UI uses Inter.

The current page expects local files:
- `greek_interlinear.json`
- `tbesg.txt`

The app uses `fetch()` to load these resources. A local HTTP server is therefore the expected way to run it; opening the HTML directly using `file://` may fail due to browser fetch restrictions.

CDN use was accepted as an exception to the offline requirement, but the core dataset, search, lexicon and reader functions must remain local. A later fully offline package could bundle the dependencies locally.

### 4.3 UI structure

The current page includes:

**Header**
- Book selector.
- Chapter selector.
- Verse selector.
- Previous and next verse controls.
- Dataset loading/status label.

**Main analysis panel**
- Search field.
- Gloss-source selector.
- Font-size controls.
- Table/cards view selector.
- Greek verse text.
- Interlinear word display.

**Lexicon modal**
- Local Greek Lexicon / TBESG heading.
- Strong's lookup.
- Greek headword.
- Transliteration.
- Gloss.
- Morphology.
- Lexical meaning.
- eStrong, dStrong and uStrong references.

**Footer**
- “Local OpenGNT data · Greek New Testament Interlinear Reader”.

### 4.4 Current HTML gloss selector

The uploaded file contains these options:

```html
<option value="opengnt">OpenGNT</option>
<option value="mounce">Mounce</option>
<option value="tyndale">Tyndale House</option>
```

The `glossOf()` function falls back through OpenGNT, Mounce and Tyndale. Search also includes Mounce.

This conflicts with the user's previous instruction to drop Mounce. Remove the Mounce option and all Mounce-specific fallback/search references when revising this file. Do not remove unrelated source data without checking the dataset and agreeing on whether it should be retained for archival provenance.

### 4.5 Current navigation and rendering implementation

The current HTML:
- Uses OpenGNT book numbers 40–66 for Matthew through Revelation.
- Creates a verse map keyed by `book:chapter:verse`.
- Sorts verse keys numerically by book, chapter and verse.
- Sorts words by `order`.
- Renders Greek and transliteration together.
- Renders words in either a table or cards.
- Makes Strong's numbers clickable.
- Searches Greek, transliteration, Strong's and gloss fields.
- Supports font sizes from 80% to 150%.
- Displays a local TBESG modal.

### 4.6 Security and implementation observations

The current HTML uses `escapeHtml()` for most values inserted into the page and has a `safeLexiconHtml()` routine that sanitises a limited set of formatting tags from the TBESG meaning field.

When extending the app:
- Continue escaping source text before inserting it into HTML.
- Do not trust source or user-entered gloss strings as HTML.
- Keep user edits as text unless a safe formatting model is explicitly designed.
- Avoid nested interactive elements in search-result markup (the current search result markup appears to nest a Strong's button inside a result button; review this during UI refactoring).
- Keep source parsing and display logic separate as the application grows.

---

## 5. New Testament source data

### 5.1 OpenGNT-derived JSON

The existing dataset is OpenGNT-derived. The current reader expects `greek_interlinear.json`.

An inspected uploaded copy was named:

`greek_interlinear_personal(2).json`

A prior version was named:

`greek_interlinear_personal.json`

The historical dataset statistics supplied by the user or reported during review are:
- 7,941 verse records.
- 138,013 word records.
- 1,111 distinct morphology codes.
- Greek, transliteration, lemma, morphology and Strong's reported complete.
- Tyndale House gloss reported complete.
- OpenGNT gloss reported 99.9986% complete, with two missing.

A separate later inspection in the alignment work reported around 7,941 verse records and 138,013 words. Another alignment run reported 7,942 verse keys examined because the union of source verse keys included four source-only verse keys. These numbers are not necessarily contradictory: one describes the OpenGNT dataset, another the union or comparison domain. Recalculate rather than forcing the counts to agree.

### 5.2 Known OpenGNT word fields

The known structure is a top-level array of verse records. A verse record contains:
- `book`
- `chapter`
- `verse`
- `words`

A word contains fields including:
- `order`
- `greek`
- `transliteration`
- `lemma`
- `morph`
- `gloss`
- `strong`

The `gloss` object has been observed with:
- `opengnt`
- `tyndale`

Some historical versions may also contain `mounce`. Inspect the actual file before assuming that every record has the same gloss keys.

Illustrative record only:

```json
{
  "book": 43,
  "chapter": 1,
  "verse": 1,
  "words": [
    {
      "order": 1,
      "greek": "Ἐν",
      "transliteration": "En",
      "lemma": "ἐν",
      "morph": "PREP",
      "gloss": {
        "opengnt": "In",
        "tyndale": "In"
      },
      "strong": "G1722"
    }
  ]
}
```

This is a schematic example, not a quoted actual verse record.

### 5.3 Book numbering

OpenGNT book numbers run from:
- Matthew = 40
- Mark = 41
- Luke = 42
- John = 43
- …
- Revelation = 66

The current HTML derives the displayed book name using `books[number - 40]`.

This is an NT-specific convention. Do not assume it is suitable for the LXX or a unified Bible book catalogue. Use an explicit book metadata dataset for a combined reader.

### 5.4 Word identity and locator

The OpenGNT JSON inspected in the alignment investigation does not have a native per-token unique ID. A deterministic application locator can be generated:

`BOOK-CHAPTER-VERSE-ORDER`

For example, a hypothetical locator could be `43-1-1-1`.

Label it as an application-generated locator, not a source-native identifier. It is stable only as long as the source version and token ordering remain unchanged. Include source version/hash metadata if using it in a persistent alignment file.

---

## 6. Gloss philosophy and decisions

### 6.1 Why glosses differ

A Greek word can have a range of meanings. A gloss is a short rendering chosen for a particular context and for a particular editorial purpose. Different sources may choose different English words without necessarily disagreeing about the Greek text.

A source gloss may be:
- A conventional lexical gloss.
- A contextual choice.
- A simplified interlinear rendering.
- A supplied word or grammatical aid.
- A gloss aligned to a particular English translation tradition.

The reader should not imply that one English gloss is the only possible meaning of a Greek word.

### 6.2 Explicit user decision: contextual default

The user compared the English wording of the same verse in BibleHub and the reader and asked why they differed. The discussion concluded that the reader should default to a contextual gloss.

The user agreed. The intention is to make the interlinear accessible to ordinary readers rather than to prioritise a scholarly dictionary gloss.

### 6.3 Preserve source glosses

The contextual gloss is an application-level interpretation. It must not overwrite the source value.

Keep separate fields for source glosses and derived/user glosses. Suggested conceptual fields:

```text
opengntGloss
tyndaleGloss
cherithGloss
bereanGloss
derivedGloss
userGloss
```

Only include source-specific fields when the corresponding source is actually integrated and the licence permits use. Keep the original raw source records unchanged.

### 6.4 Proposed display precedence

An earlier proposal was:

1. User gloss.
2. Derived/contextual gloss.
3. OpenGNT gloss.
4. Tyndale House gloss.

This was proposed as a display fallback sequence. The user accepted layered glosses and user editing. The final resolver rules should be documented before implementation, especially when a source field contains an empty string, a dash, bracketed supplied text or a non-meaningful placeholder.

A robust resolver should distinguish:
- Missing field.
- Empty field.
- Explicit “no gloss” marker.
- Source-supplied gloss.
- Reviewed contextual gloss.
- User override.

Do not treat `-` as a valid English gloss.

### 6.5 User editing

The user explicitly wants to edit the gloss of any Greek word, including:
- Articles.
- Conjunctions.
- Particles.
- Other function words.
- Words without Strong's numbers.

Do not make editability conditional on a Strong's number or a lexicon entry.

User edits should be persisted separately from the source JSON, preferably in IndexedDB for a browser implementation. Include a way to export/import user data in a future version.

### 6.6 Outstanding gloss tasks

- Remove Mounce from the UI and logic.
- Confirm which original source fields exist in the active dataset.
- Decide exactly how contextual glosses are generated and reviewed.
- Define source provenance and display labels.
- Define fallback handling for missing values and placeholders.
- Add user editing for every token.
- Persist user glosses separately.
- Make it possible to revert to source/default glosses.
- Ensure search can search the currently displayed gloss and, where useful, all gloss variants.

---

## 7. MACULA integration and word alignment

### 7.1 Purpose

MACULA is being investigated as a source of additional Greek NT linguistic information and glosses. The purpose is to enrich the reader while retaining the OpenGNT source data and provenance.

The project must align individual word tokens between OpenGNT and MACULA carefully. Verse-level correspondence does not prove token-by-token correspondence.

### 7.2 Source archive and exact TSV

The user supplied:

`macula-greek-24.06.17.zip`

The archive contains multiple resources. The correct TSV for the described SBLGNT comparison is:

`SBLGNT/tsv/macula-greek-SBLGNT.tsv`

Do not accidentally select a different TSV from the archive.

The OpenGNT source used for comparison was:

`greek_interlinear_personal(2).json`

### 7.3 MACULA TSV columns

The inspected SBLGNT TSV contains 27 columns:

```text
xml:id
ref
role
class
type
english
mandarin
gloss
text
after
lemma
normalized
strong
morph
person
number
gender
case
tense
voice
mood
degree
domain
ln
frame
subjref
referent
```

Useful fields:

| Field | Use |
|---|---|
| `xml:id` | MACULA token identifier |
| `ref` | Scripture reference and word locator, e.g. `MAT 1:1!1` |
| `text` | Greek token |
| `lemma` | Lemma |
| `normalized` | Normalised Greek form |
| `strong` | Strong's number |
| `morph` | Morphology code |
| `english` | Cherith gloss |
| `gloss` | Berean gloss |
| `person`, `number`, `gender`, `case`, `tense`, `voice`, `mood`, `degree` | Parsed grammatical features where supplied |

The TSV does not contain a transliteration field.

### 7.4 Gloss sources in MACULA

The `english` field is identified as the Cherith Glosses for Greek NT by Andi Wu.

The `gloss` field is identified as the Berean Interlinear Bible gloss.

Do not merge these fields or label them generically as “MACULA gloss”. Retain the source identity.

Prior project notes recorded:
- Cherith Glosses: © 2023 Cherith Analytics, CC BY 4.0.
- MACULA Greek linguistic datasets: © 2022–2024 Biblica Inc, CC BY 4.0.
- Berean Bible / majority Bible material: public-domain declaration dated 30 April 2023.

These licence statements should be checked against the exact files and declarations bundled with the archive before public redistribution.

MACULA `gloss` may contain square-bracketed supplied words, e.g. `In [the]`, and may use `-` when no gloss is supplied. Preserve raw values; normalise only for display logic, not in the source archive.

### 7.5 Alignment methodology previously used

The earlier alignment procedure was:

1. Parse OpenGNT JSON into verse groups keyed by book/chapter/verse.
2. Parse the exact MACULA SBLGNT TSV into verse groups using `ref`.
3. Normalise Greek tokens for comparison only:
   - Unicode NFD.
   - Lowercase.
   - Remove combining marks.
   - Convert final sigma to ordinary sigma.
4. Compare tokens only within the same verse.
5. If the full normalised verse sequences are identical, pair tokens by position.
6. If sequences differ, use Python `difflib.SequenceMatcher` with `autojunk=False` to find exact matching blocks.
7. Flag repeated-token matches where the token occurs more than once in either sequence and there is no immediately contiguous preceding or following matched neighbour to anchor the position.
8. Treat Strong's, lemma and morphology agreement as corroboration, not as sole identity evidence.

The normalisation is a comparison key only. Never replace the original Greek text with the normalised version.

### 7.6 Alignment confidence interpretation

Historical labels included:
- `identical_verse_sequence`: verse token sequences are identical after normalisation, so index matching is direct within that sequence.
- `exact_greek_sequence_in_changed_verse`: token was matched by an exact Greek matching block although the full verse sequence differs.
- `exact_greek_sequence_repeated_token`: repeated-token alignment is ambiguous because no contiguous anchor disambiguates it.

The last category is the focus of the 41-case review.

An ambiguous case means the algorithm cannot confidently identify which occurrence of a repeated token corresponds to which occurrence in the other dataset. It does **not** by itself prove a textual variant or an uncertain Greek reading.

### 7.7 Historical aggregate results

A previous alignment run reported:

| Measure | Reported result |
|---|---:|
| Books examined | 27 |
| Verse keys examined | 7,942 |
| Exact Greek pairs | 135,990 |
| OpenGNT words paired | 98.53% |
| High-confidence matches | 106,040 |
| Medium-confidence matches | 29,909 |
| Ambiguous matches | **41** |
| OpenGNT unmatched | 2,023 |
| MACULA unmatched | 1,751 |
| Strong's agreement | 92.73% |
| Lemma agreement | 95.00% |
| Morphology agreement | 91.65% |

These are historical claims, not independently revalidated in this document. The 7,942 verse-key figure may represent the union of source verse keys rather than the number of OpenGNT verses. The prior notes mention four source-only verse keys. Re-run the calculation and explain the denominators precisely.

The exact count of ambiguous cases agreed by the user is **41, not 42**.

### 7.8 Required 41-case outputs

The user requested:

1. `nt_ambiguous_alignment_cases.csv`
2. `nt_ambiguous_alignment_report.md`

Include, where available:

- Bible reference.
- Book/chapter/verse numeric keys.
- Greek token.
- OpenGNT order and generated locator.
- MACULA order.
- MACULA `xml:id`.
- MACULA `ref`.
- Strong's numbers from both sources.
- Lemmas from both sources.
- Morphology codes from both sources.
- OpenGNT gloss values.
- Tyndale gloss values.
- MACULA Cherith `english`.
- MACULA Berean `gloss`.
- Alignment method/status/confidence.
- Full original verse token sequences.
- Normalised comparison sequences.
- Token counts and occurrence indices.
- A concise explanation of why the pairing is ambiguous.

CSV should have one row per ambiguous case. If one case represents multiple possible candidate pairings, make the structure explicit rather than flattening candidates in a way that loses the ambiguity. The Markdown report should make manual review practical.

Do not adjudicate cases silently. Record any later human resolution as a separate reviewed decision with rationale and reviewer/date, while retaining the original algorithmic status.

### 7.9 Failed generation attempts

The user-visible Python file-generation tool repeatedly returned:

`ChatGPTAgentToolRateLimitException`

The source files were successfully confirmed present in the runtime at one point:

```text
/mnt/data/greek_interlinear_personal(2).json
/mnt/data/interlinear_bible_reader.html
/mnt/data/macula-greek-24.06.17.zip
```

A complete generation script had been prepared to:
- Open the JSON.
- Open the ZIP.
- Select `SBLGNT/tsv/macula-greek-SBLGNT.tsv`.
- Recreate the matching algorithm.
- Extract 41 ambiguous records.
- Write the CSV and Markdown report.
- Assert exactly 41 cases and 41 CSV rows.

That full script did not successfully execute. The two requested files were not created. Do not invent download links or report them as completed.

### 7.10 Generator source and historical artifacts

A Library search previously found:

- `build_nt_word_alignment.py`
- Library file ID: `libfile_8e3f422341208191a5c38ecdfb46566a`
- File ID: `file_00000000b32481f491cfa75e30c31f33`
- Reported size: 18,844 bytes.

The script was read in an earlier session. Its described behaviour:
- Loads OpenGNT and MACULA ZIP.
- Groups records by verse.
- Normalises Greek.
- Matches identical verse sequences positionally.
- Uses SequenceMatcher for changed verses.
- Marks repeated-token matches without adjacent anchors as ambiguous.
- Stores source IDs, refs and metadata agreement.
- Produces alignment JSON and a Markdown report.

The actual current availability of this Library file should be checked before use. If available, inspect the script before running it; verify that its paths, archive member selection, output format and 41-case classification match the latest intended task.

Historical output names mentioned in previous conversations:
- `nt_word_alignment.json`
- `nt_word_alignment.json.gz`
- `nt_word_alignment_report.md`
- `build_nt_word_alignment.py`
- `README_nt_alignment.md`
- `nt_alignment_toolkit.zip`

The existence and correctness of all generated outputs are unverified in the current session. Treat them as historical names, not confirmed current files.

---

## 8. Morphology and grammatical explanations

### 8.1 Existing data

The OpenGNT-derived word records contain morphology codes. The user reported 1,111 distinct morphology codes.

A prior reader version was described as having RMAC morphology explanations. The currently uploaded `interlinear_bible_reader.html` does not show a morphology explanation component in its visible main word table/cards; it only displays Strong's, Greek, transliteration and gloss. Do not assume that the morphology display/explanation functionality from the `morphology_reordered` version exists in the uploaded HTML.

### 8.2 User's quality requirements

The user explicitly requires:
- Accuracy grounded in established Koine Greek grammar.
- Appropriate qualification of claims.
- Recognition that grammarians may disagree.
- No simplistic one-to-one mapping between Greek tense forms and English tense.
- Explanations suitable for ordinary readers.

### 8.3 Reference data approach

Morphology definitions and grammatical explanations should live in application reference data, not be written into or used to overwrite the source records.

Proposed reference files:

```text
data/reference/morphology.json
data/reference/morphology_mappings.json
data/reference/grammar_explanations.json
```

The actual schema has not been finalised.

Potential responsibilities:
- Decode the source-specific morphology strings.
- Map source-specific code systems to a canonical internal feature model.
- Explain person, number, gender, case, tense, voice, mood and degree where applicable.
- Explain participles, infinitives, articles, pronouns, prepositions and other forms appropriately.
- Preserve the original source code for traceability.
- Make the displayed explanation understandable without erasing nuance.

### 8.4 Outstanding morphology tasks

- Confirm which morphology code system(s) are present in each dataset.
- Retrieve/inspect the actual RMAC reference used by the earlier version, if available.
- Establish canonical mapping rules.
- Document source-specific differences.
- Review all 1,111 codes or establish a validated compositional decoder.
- Draft and review explanations against reputable grammars.
- Include caveats for aspect, tense and context.
- Add accessible UI affordances, perhaps an expandable explanation rather than a dense column in the main view.
- Test morphology coverage and decoding.

Do not create confident definitions by guessing from code prefixes. Inspect the source code system and reference material.

---

## 9. Lexicon and TBESG

### 9.1 Current integration

The current uploaded HTML fetches `./tbesg.txt` and parses it as tab-separated text.

Expected fields:
- 0: eStrong
- 1: dStrong
- 2: uStrong
- 3: Greek
- 4: Transliteration
- 5: Morph
- 6: Gloss
- 7 onward: Meaning

The code normalises Strong's values by:
- Converting to uppercase.
- Removing leading `G`.
- Removing non-digits.
- Removing leading zeros while preserving a single zero if needed.

Entries are indexed in a `Map` by the normalised Strong's number.

The modal shows the source's Greek form, transliteration, gloss, morphology, meaning and Strong's variants.

### 9.2 User direction

The user stated that the existing app already uses TBESG directly and asked that Mounce data be dropped. The reader's lexicon source should therefore remain TBESG unless a later explicit decision changes it.

### 9.3 Coverage caution

Do not assume TBESG is complete for all NT words or for LXX vocabulary. Verify coverage and report missing entries. A Strong's number lookup may have multiple entries; the current UI handles this by displaying multiple entries.

### 9.4 Outstanding work

- Verify the exact TBESG version and licence.
- Confirm the attribution statement.
- Test all TSV parsing edge cases.
- Determine coverage of the NT dataset.
- Determine LXX coverage separately.
- Preserve source formatting safely.
- Keep the lexicon locally available offline.

---

## 10. Septuagint / LXX expansion

### 10.1 User objective

The user wants the reader to include the Greek Septuagint, with an expanded collection of books and additional books clearly identified.

The LXX is to be a separate dataset from the New Testament.

Planned file name:

`septuagint_interlinear.json`

### 10.2 Desired fields

The user selected:
- Greek text.
- Transliteration.
- English gloss.
- Strong's numbers.
- Morphology.

Lemma should also be retained where available. Source provenance should accompany every dataset and derived mapping.

### 10.3 CATSS / CCAT research

CATSS / CCAT was identified as a potential source for:
- Greek LXX text.
- Morphological analysis.
- Word alignment.
- Lemmas where available.

The user agreed to the CATSS declaration for personal use. A contact email was discussed with a 2 KB maximum length. The exact final wording and any reply are not available in the consolidated context.

The project must not assume that the personal-use declaration permits public redistribution. Obtain and document the relevant permission or choose a source with compatible public distribution rights.

### 10.4 LXX data limitations to investigate

For each candidate source, establish:
- Which books are included.
- Which edition/text form is represented.
- Whether additional books are included.
- How book identifiers map to the app's book catalogue.
- Whether verse references are complete and consistent.
- Whether each token has morphology.
- Whether lemmas are supplied.
- Whether transliteration is supplied or must be generated.
- Whether Strong's numbering is supplied or needs a separate mapping.
- Whether the source is suitable for public redistribution.
- Whether any additional source is required to fill gaps.

Do not manufacture Strong's numbers or lemmas to make the LXX schema appear complete. Record missing coverage explicitly.

### 10.5 Keep NT and LXX separate

The proposed separation is:

```text
data/sources/nt/
data/sources/lxx/
```

The application may eventually present a unified book navigation interface, but the original text datasets should remain independently versioned and attributable.

### 10.6 Outstanding LXX work

1. Inspect CATSS/CCAT source files and declarations.
2. Verify the source edition and coverage.
3. Establish redistribution permission.
4. Compare alternative LXX sources if necessary.
5. Define book metadata for the expanded collection.
6. Design the LXX schema.
7. Create and validate the LXX dataset.
8. Generate transliteration only if needed and document the method.
9. Investigate Strong's mapping and coverage.
10. Integrate navigation without disturbing NT navigation.

---

## 11. Data architecture and contracts

### 11.1 Agreed separation of data

The user accepted a three-layer architecture.

#### Layer A — Immutable original source datasets

Examples:
- OpenGNT.
- MACULA.
- CATSS/CCAT.
- TBESG.

Rules:
- Preserve source values.
- Do not rewrite or “correct” the source data in place.
- Retain source version, provenance and licence.
- Treat the data as read-only in the app.

#### Layer B — Application reference datasets

Examples:
- Morphology definitions.
- Morphology-code mappings.
- Grammar explanations.
- Transliteration rules.
- Book/chapter metadata.
- Source registry and licence notices.

Rules:
- Maintained and reviewed by the project.
- Read-only at runtime.
- Versioned independently.
- Clearly distinguished from source data.

#### Layer C — Generated and user data

Examples:
- Contextual/derived glosses.
- Alignment outputs.
- Reviewed alignment adjudications.
- User gloss overrides.
- User preferences.
- Search/display settings.

Rules:
- Must not overwrite Layer A.
- Should be reproducible where generated.
- User changes should be persistent.
- Derived data should record source versions and generation method.
- User edits should be separable/exportable.

### 11.2 Proposed directory structure

An earlier proposal was:

```text
bible-reader/
├── index.html
├── css/
│   └── styles.css
├── js/
│   ├── app.js
│   ├── reader.js
│   ├── morphology.js
│   └── gloss-engine.js
└── data/
    ├── sources/
    │   ├── nt/
    │   │   ├── opengnt.json
    │   │   └── macula.json
    │   └── lxx/
    │       └── septuagint.json
    ├── reference/
    │   ├── morphology.json
    │   ├── morphology_mappings.json
    │   └── grammar_explanations.json
    ├── alignment/
    │   ├── nt_word_alignment.json
    │   └── lxx_word_alignment.json
    ├── metadata/
    │   ├── books.json
    │   └── sources.json
    └── user-data/
        └── IndexedDB
```

This is a proposal, not a confirmed final directory structure. It should be adjusted to the actual build/distribution needs.

### 11.3 Stable identifiers

OpenGNT does not provide a native token ID in the inspected JSON. A generated token ID can be based on source version + book/chapter/verse/order. Do not use Greek text or Strong's number alone as the token identity.

MACULA supplies `xml:id` and `ref`; preserve both exactly.

An alignment record should reference both source identities and record:
- Source dataset versions.
- Original source locators.
- Matching method.
- Confidence/status.
- Any corroborating field agreement.
- Whether the record was algorithmically matched or manually reviewed.

### 11.4 Suggested alignment record concept

Illustrative only:

```json
{
  "openGnt": {
    "sourceVersion": "…",
    "locator": "43-1-1-1",
    "order": 1
  },
  "macula": {
    "sourceVersion": "…",
    "xmlId": "…",
    "ref": "JHN 1:1!1"
  },
  "alignment": {
    "method": "exact_normalized_greek_sequence",
    "status": "matched",
    "confidence": "high",
    "reviewed": false
  }
}
```

Do not treat this example as the current implemented schema.

---

## 12. Offline operation, storage and future platforms

### 12.1 Offline-first requirement

The core reader must work offline:
- Greek text.
- Transliteration.
- Glosses.
- Strong's lookup.
- Search.
- Morphology references.
- Navigation.

No backend should be required for these functions.

CDN dependencies were accepted as a practical exception in the existing HTML. For a truly self-contained offline distribution, bundle those dependencies locally or provide a local fallback.

### 12.2 Current storage

The existing app loads JSON and text datasets as local files. It does not currently have a substantial user-data persistence layer.

### 12.3 Browser user data

IndexedDB is a suitable candidate for:
- User glosses.
- Preferences.
- Bookmarks/notes if later added.
- User-reviewed alignment decisions, if exposed in a review tool.

Do not write user edits back into the original JSON.

### 12.4 Future mobile version

The user has considered SQLite for a future mobile version. This is a future direction, not a decision to migrate the browser implementation now.

A shared logical data contract should make it possible to use:
- JSON/local files in the browser implementation.
- SQLite in a future mobile implementation.

Avoid premature backend or cloud architecture.

---

## 13. Licensing, attribution and distribution

### 13.1 Known licence statements from prior research

These statements were recorded in earlier conversations and need to be verified against the actual distribution files and licence declarations before release.

| Source | Historical licence information |
|---|---|
| MACULA Greek linguistic datasets | CC BY 4.0; Biblica Inc. © 2022–2024 recorded |
| Cherith Greek NT glosses | CC BY 4.0; Andi Wu / Cherith Analytics © 2023 recorded |
| Berean gloss field | Berean Bible / majority Bible public-domain declaration dated 30 April 2023 recorded |
| TBESG | Current app footer says STEP Bible / Tyndale House, CC BY 4.0 |
| OpenGNT | Exact licence needs verification |
| CATSS / CCAT | Personal-use declaration accepted by user; public redistribution permission unresolved |

### 13.2 Public distribution checklist

For every included resource:
- Identify the exact source/version.
- Keep its original licence text or a durable copy of the declaration.
- Record author/copyright holder.
- Record required attribution.
- Record whether redistribution is permitted.
- Record whether modifications/derivatives are permitted.
- Record any share-alike or notice requirements.
- Record whether source files can be redistributed or only transformed outputs.
- Include a source/licence registry in the project.

### 13.3 Avoid licence conflation

MACULA dataset licence, Cherith gloss licence and Berean gloss status are separate. Do not attribute every MACULA column to one generic licence without checking its declaration. Likewise, the CATSS personal-use agreement must not be presented as a public redistribution licence.

---

## 14. Artifacts, outputs and how they were derived

This section distinguishes actual inspected files from outputs that were merely proposed or reported historically.

### 14.1 Existing reader HTML

**File:** `interlinear_bible_reader.html`  
**Status:** Uploaded and inspected in the current project context.  
**Derivation:** User-provided HTML.  
**Contents:** Single-page app with embedded CSS and JavaScript.  
**Dependencies:** Local `greek_interlinear.json`, local `tbesg.txt`, and CDN styling/fonts/icons.

The exact current uploaded file can be referenced in this conversation as `turn0file0`. It was fully loaded; do not assume the previous morphology-reordered HTML is identical.

### 14.2 OpenGNT-derived JSON

**File names encountered:**
- `greek_interlinear.json`
- `greek_interlinear_personal.json`
- `greek_interlinear_personal(2).json`

**Status:** Multiple names/versions have appeared in project conversations.  
**Derivation:** OpenGNT-derived verse/word dataset.  
**Fields:** Book/chapter/verse and word-level Greek, transliteration, lemma, morphology, gloss and Strong's information.  
**Important:** Verify which exact version is paired with the current reader.

### 14.3 TBESG text file

**File:** `tbesg.txt`  
**Status:** Expected by the current reader; actual file availability in the current working directory must be checked.  
**Derivation:** STEP Bible / Tyndale House TBESG TSV-like resource.  
**Use:** Local Strong's lookup modal.

### 14.4 MACULA archive

**File:** `macula-greek-24.06.17.zip`  
**Status:** Previously uploaded and inspected.  
**Relevant member:** `SBLGNT/tsv/macula-greek-SBLGNT.tsv`.  
**Use:** Compare word-level data with OpenGNT and obtain additional glosses/linguistic fields.

### 14.5 `interlinear_bible_reader_morphology_reordered.html`

**Status:** Historical file name identified in earlier project context as the latest or preferred reader version at that point.  
**Reported features:** Morphology reordered/display support, RMAC explanations, reader features.  
**Pairing:** `greek_interlinear_personal.json`.  
**Need:** Retrieve and compare with the current uploaded `interlinear_bible_reader.html` before deciding which is authoritative.

### 14.6 Alignment generator

**File:** `build_nt_word_alignment.py`  
**Status:** Previously found and inspected in the user's Library.  
**Reported Library file ID:** `libfile_8e3f422341208191a5c38ecdfb46566a`  
**Reported internal file ID:** `file_00000000b32481f491cfa75e30c31f33`  
**Reported size:** 18,844 bytes.

**How it derives results:**
- Reads OpenGNT JSON.
- Reads the exact MACULA SBLGNT TSV from the ZIP.
- Groups by verse.
- Normalises Greek for matching.
- Matches identical verse sequences by position.
- Uses `SequenceMatcher(autojunk=False)` for changed sequences.
- Marks repeated tokens without contiguous anchors as ambiguous.
- Records source references and metadata agreement.
- Historically produced alignment JSON and Markdown.

**Recreation procedure:**
1. Retrieve the actual generator file from Library if still available.
2. Inspect its source and dependencies.
3. Confirm its archive member selection is the SBLGNT TSV.
4. Confirm input paths and source versions.
5. Run it against the actual supplied files.
6. Validate aggregate counts and output schema.
7. Separately extract and document the 41 ambiguous cases.
8. Record script version, inputs and hashes in the report.

Do not rely on a filename alone; verify actual file bytes and paths.

### 14.7 Historical alignment outputs

Previously mentioned:
- `nt_word_alignment.json`
- `nt_word_alignment.json.gz`
- `nt_word_alignment_report.md`
- `README_nt_alignment.md`
- `nt_alignment_toolkit.zip`

**Status:** Historical output claims; current existence and validity are not confirmed.

### 14.8 Ambiguous-case CSV and Markdown report

Intended outputs:
- `nt_ambiguous_alignment_cases.csv`
- `nt_ambiguous_alignment_report.md`

**Status:** Not successfully generated.  
**Reason:** Repeated `ChatGPTAgentToolRateLimitException` from the user-visible Python file-generation tool.

A complete generation script was prepared but did not complete. It included assertions for exactly 41 cases and exactly 41 CSV data rows. Recreate the files from the actual source inputs; do not invent the data from historical summary figures.

### 14.9 Historical alignment report statistics

The historical values in §7.7 should be recreated by running the generator. The report should explain:
- Which dataset version and exact MACULA member were used.
- Whether verse counts refer to OpenGNT-only or union of keys.
- How normalisation works.
- What constitutes high, medium and ambiguous.
- How metadata agreement is calculated.
- Why unmatched words are not necessarily errors.
- The exact 41 ambiguous records.

### 14.10 Historical morphology/reference artifacts

The project has discussed:
- RMAC morphology explanations.
- A morphology-reordered reader HTML.
- Proposed `morphology.json`.
- Proposed `morphology_mappings.json`.
- Proposed `grammar_explanations.json`.

No complete, currently verified set of these reference files is confirmed by the present context. Retrieve actual prior files if available before rebuilding them.

---

## 15. Testing, validation and quality requirements

### 15.1 Dataset validation

For each dataset:
- Validate JSON/TSV syntax.
- Validate expected fields.
- Validate book/chapter/verse keys.
- Validate word order within verses.
- Detect duplicate or missing word locators.
- Count records and missing values.
- Verify morphology and gloss coverage.
- Preserve raw source values.
- Record source hashes and versions.

### 15.2 Alignment validation

For NT alignment:
- Ensure source verse groups are correctly keyed.
- Verify book-code mappings.
- Verify the selected MACULA SBLGNT TSV.
- Validate Greek normalisation with test cases.
- Test final sigma equivalence.
- Test accents/breathings removal.
- Test repeated words and repeated sequences.
- Ensure `SequenceMatcher` has `autojunk=False`.
- Ensure matches never cross verse boundaries.
- Confirm exactly 41 ambiguous cases if the historical algorithm and inputs reproduce the previous result.
- If the count differs, investigate input version and algorithm changes rather than forcing the count.
- Validate all output row counts and source references.

### 15.3 Reader testing

Test:
- Initial dataset loading.
- Book/chapter/verse navigation.
- Previous/next boundaries.
- Empty verses or missing word arrays.
- Table/card switching.
- Search by Greek.
- Search by transliteration.
- Search by Strong's.
- Search by each gloss source.
- Font-size boundaries.
- Strong's lookup with no entry.
- Strong's lookup with multiple entries.
- Missing lexicon file.
- Missing JSON file.
- Malformed source values.
- Offline operation.
- HTML escaping and safe display of glosses/lexicon text.

### 15.4 Gloss testing

Test:
- Source gloss unchanged.
- Contextual gloss fallback.
- User override precedence.
- Reverting a user override.
- Empty/missing/dash values.
- Bracketed supplied words.
- Function words with no Strong's.
- Search across source and displayed glosses.

### 15.5 Morphology testing

Test:
- All observed codes.
- Source-specific mapping.
- Unknown codes.
- Compound codes.
- Incomplete morphology.
- Agreement between parsed fields and source code where possible.
- Explanation language and caveats.

### 15.6 LXX testing

Test:
- All intended books.
- Additional books clearly identified.
- Chapter/verse references.
- Token ordering.
- Missing morphology/lemma/Strong's.
- Transliteration.
- Source and licence metadata.
- No accidental NT/LXX book-key collision.

---

## 16. Current state and outstanding work

### 16.1 Confirmed current context

- The project is a Greek Interlinear Bible Reader.
- An HTML reader file is uploaded and inspected.
- The reader expects local OpenGNT-derived JSON and `tbesg.txt`.
- The current uploaded HTML still has Mounce in the gloss selector.
- The user wants Mounce removed.
- The user agreed to contextual glosses as the default.
- Source glosses must remain unchanged.
- The user wants user gloss editing for every Greek word.
- The project is intended to be offline-first and free/public, subject to licensing.
- NT and LXX datasets should be separate.
- Data architecture should separate immutable sources, application reference data, and generated/user data.
- MACULA SBLGNT alignment has been investigated.
- The agreed ambiguous-case count is 41.
- CSV and Markdown ambiguous-case deliverables remain outstanding.

### 16.2 Outstanding tasks by priority

#### P0 — Recover and verify source files and versions

- [ ] Inventory the current project attachments and Library files.
- [ ] Retrieve `interlinear_bible_reader_morphology_reordered.html` if available.
- [ ] Retrieve the paired `greek_interlinear_personal.json`.
- [ ] Compare them with the current uploaded `interlinear_bible_reader.html`.
- [ ] Identify the authoritative reader and dataset versions.
- [ ] Retrieve `tbesg.txt`.
- [ ] Retrieve the OpenGNT and MACULA source files.
- [ ] Retrieve `build_nt_word_alignment.py`.
- [ ] Record file sizes, source versions and hashes.

#### P1 — Complete the 41 ambiguous alignments

- [ ] Re-run the alignment using the exact source files.
- [ ] Reconfirm the historical aggregate statistics.
- [ ] Confirm the ambiguous count is 41 or explain any difference.
- [ ] Generate `nt_ambiguous_alignment_cases.csv`.
- [ ] Generate `nt_ambiguous_alignment_report.md`.
- [ ] Validate every row and reference.
- [ ] Preserve the ambiguous status; do not silently adjudicate.
- [ ] Make both files available.

#### P2 — Finalise NT source integration and gloss contract

- [ ] Confirm the active OpenGNT schema.
- [ ] Confirm the active MACULA SBLGNT schema.
- [ ] Define source IDs and stable generated locators.
- [ ] Define the alignment JSON contract.
- [ ] Preserve Cherith and Berean glosses separately.
- [ ] Remove Mounce from the app UI/search/fallback logic.
- [ ] Decide final gloss fallback semantics.
- [ ] Document source provenance and display labels.

#### P3 — Contextual and user glosses

- [ ] Define contextual gloss storage.
- [ ] Establish review/editorial process.
- [ ] Define user override storage.
- [ ] Support every word, including function words and words without Strong's.
- [ ] Implement edit/revert/export/import.
- [ ] Keep all original glosses immutable.

#### P4 — Morphology and grammar

- [ ] Retrieve the RMAC reference used previously.
- [ ] Confirm the 1,111 code inventory.
- [ ] Establish source-specific mappings.
- [ ] Create or validate grammar explanations.
- [ ] Review tense/aspect language.
- [ ] Add accessible display.

#### P5 — LXX research and dataset

- [ ] Inspect CATSS/CCAT data.
- [ ] Verify text edition and book coverage.
- [ ] Confirm public redistribution rights.
- [ ] Define book metadata for the expanded collection.
- [ ] Design `septuagint_interlinear.json`.
- [ ] Build and validate the dataset.
- [ ] Record gaps instead of inventing missing fields.

#### P6 — Application refactoring/integration

- [ ] Agree final data contracts before code changes.
- [ ] Incrementally separate HTML, CSS and JavaScript where useful.
- [ ] Preserve current functionality.
- [ ] Add unified book navigation while keeping NT/LXX data separate.
- [ ] Integrate contextual glosses, user edits and morphology.
- [ ] Keep all core functions offline.

#### P7 — Release preparation

- [ ] Complete source licensing matrix.
- [ ] Add attribution and notices.
- [ ] Document installation and offline use.
- [ ] Test all supported browsers.
- [ ] Verify public distribution rights.
- [ ] Prepare README and release package.

---

## 17. Instructions and constraints for the next agent

These are project invariants unless the user explicitly changes them.

1. **Preserve the existing reader.** Make incremental changes; do not replace the application wholesale without agreement.
2. **Do not assume the current uploaded HTML is the newest version.** Compare it with the historical morphology-reordered version.
3. **Remove Mounce from the application.** This is an explicit prior user request.
4. **Contextual gloss is the agreed default.** Do not revert to purely dictionary-style glossing.
5. **Never overwrite original source glosses or data.**
6. **Keep source glosses distinct.** OpenGNT, Tyndale, Cherith and Berean values are not interchangeable.
7. **User gloss editing applies to every Greek token.** Do not require a Strong's number.
8. **Do not assume Strong's numbers uniquely identify word tokens.**
9. **Do not use Greek string equality alone as proof of identity when repeated tokens occur.**
10. **Keep alignment within the same verse.**
11. **Use normalised Greek only for matching, not as replacement text.**
12. **Do not silently resolve the 41 ambiguous cases.**
13. **Do not report historical alignment statistics as newly verified.**
14. **Keep the NT and LXX datasets separate.**
15. **Do not assume TBESG covers the LXX.**
16. **Do not invent missing LXX morphology, lemma, transliteration or Strong's data.**
17. **Grammar explanations must be accurate and qualified.**
18. **Do not introduce a backend or online dependency for core reading/search/lexicon functionality.**
19. **Preserve source provenance and licence information.**
20. **Do not assume personal-use rights permit public redistribution.**
21. **Agree data contracts before major code changes.**
22. **When producing files, validate them and verify the actual output path before giving a download link.**
23. **Distinguish source facts, derived values, human decisions and unknowns in documentation.**

---

## 18. Known uncertainties and verification register

| Item | Current understanding | Required verification |
|---|---|---|
| Authoritative reader HTML | `interlinear_bible_reader_morphology_reordered.html` was previously identified as a latest/pair version; `interlinear_bible_reader.html` is currently uploaded | Compare actual files and decide which is current |
| Authoritative OpenGNT JSON | Several filenames have appeared | Compare hashes, counts, schema and pairing |
| Dataset counts | 7,941 verses / 138,013 words reported; 7,942 comparison verse keys also reported | Recalculate with clearly stated denominator |
| OpenGNT licence | Not established in consolidated context | Inspect source licence/declaration |
| MACULA licence | CC BY 4.0 historically recorded | Verify archive declarations and field-specific rights |
| Cherith gloss licence | CC BY 4.0 historically recorded | Verify exact declaration |
| Berean gloss status | Public-domain declaration date recorded as 30 April 2023 | Verify source statement |
| TBESG licence | Current HTML says CC BY 4.0 | Verify exact version and attribution |
| CATSS/CCAT | Personal-use declaration accepted | Public redistribution rights unresolved |
| 41 ambiguous cases | Historical count agreed | Re-run exact algorithm and inputs |
| Alignment aggregate figures | Historical results recorded | Recalculate |
| Alignment generator | Library artifact previously inspected | Retrieve and verify current bytes |
| Prior alignment outputs | Names reported | Check whether files exist and match current inputs |
| RMAC explanations | Earlier reader reportedly included them | Retrieve exact source/reference and compare current reader |
| LXX dataset | Planned only | Source, schema, rights and data remain incomplete |
| User gloss persistence | IndexedDB proposed | Not implemented/verified in current HTML |

---

## 19. Suggested immediate execution plan

The following sequence minimises the risk of building on stale or mismatched inputs.

### Step 1 — Inventory

Retrieve and list all Bible project files from the current conversation and Library. At minimum look for:
- `interlinear_bible_reader.html`
- `interlinear_bible_reader_morphology_reordered.html`
- `greek_interlinear.json`
- `greek_interlinear_personal.json`
- `greek_interlinear_personal(2).json`
- `tbesg.txt`
- `macula-greek-24.06.17.zip`
- `build_nt_word_alignment.py`
- Any morphology/RMAC reference files
- Any prior alignment JSON, report or toolkit

For each, record exact name, size, version/date, source and hash if bytes are available.

### Step 2 — Establish the active baseline

Compare reader HTML versions and their expected JSON schemas. Do not merge features blindly. Identify:
- Which version has the desired morphology/reordered layout.
- Whether RMAC explanations are present.
- Which gloss keys are expected.
- Whether Mounce is still referenced.
- Whether the app and JSON pair are compatible.

### Step 3 — Reproduce alignment

Use the exact OpenGNT JSON and exact MACULA SBLGNT TSV. Re-run the generator, document its version and input hashes, and independently validate the 41 ambiguous cases.

### Step 4 — Deliver the two requested review artifacts

Generate:
- `nt_ambiguous_alignment_cases.csv`
- `nt_ambiguous_alignment_report.md`

The report should be understandable to a human reviewer and explain the method, limitations and source fields. The CSV should be one record per ambiguous case (or clearly structured candidate rows if the case contains multiple possible pairings).

### Step 5 — Freeze the data contract

Agree the final source/derived/user schema for:
- Source glosses.
- Contextual gloss.
- User gloss.
- Morphology.
- Alignment.
- Source provenance.

### Step 6 — Implement the smallest reader changes

Only after the contract is agreed:
- Remove Mounce.
- Add the contextual gloss resolver.
- Add user gloss editing for all tokens.
- Preserve source data.
- Add morphology explanations if the correct reference data is available.

### Step 7 — LXX research

Do source/licence research before generating the LXX dataset. The dataset schema must reflect actual source coverage rather than an idealised list of fields.

---

## 20. Appendices: schemas, identifiers and terminology

### Appendix A — Current OpenGNT-style data shape

```json
[
  {
    "book": 43,
    "chapter": 1,
    "verse": 1,
    "words": [
      {
        "order": 1,
        "greek": "…",
        "transliteration": "…",
        "lemma": "…",
        "morph": "…",
        "gloss": {
          "opengnt": "…",
          "tyndale": "…"
        },
        "strong": "G…"
      }
    ]
  }
]
```

Illustrative schema only. Inspect the actual source before relying on optional fields or exact types.

### Appendix B — MACULA SBLGNT TSV columns

```text
xml:id
ref
role
class
type
english
mandarin
gloss
text
after
lemma
normalized
strong
morph
person
number
gender
case
tense
voice
mood
degree
domain
ln
frame
subjref
referent
```

### Appendix C — Greek comparison normalisation

For matching only:
1. Unicode NFD.
2. Lowercase.
3. Remove combining marks.
4. Normalise final sigma to sigma.

Never replace source Greek with this normalised string.

### Appendix D — Alignment terminology

| Term | Meaning |
|---|---|
| Source token | A word record as supplied by OpenGNT or MACULA |
| Source locator | The source's own identifier/reference, if present |
| Generated locator | An application-generated token address, e.g. book-chapter-verse-order |
| Exact sequence | Entire verse token sequences match after normalisation |
| Matching block | Consecutive exact token matches found by SequenceMatcher |
| High confidence | Historically, positional match in identical normalised verse sequences |
| Medium confidence | Historically, exact Greek match in a changed verse sequence |
| Ambiguous | Repeated token cannot be confidently assigned to a specific occurrence |
| Unmatched | No counterpart was found by the chosen matching procedure; not automatically an error |
| Corroboration | Strong's, lemma or morphology agreement used as supporting evidence |

### Appendix E — Source attribution concepts

Keep these distinct in metadata:
- Dataset creator/publisher.
- Text edition.
- Gloss author/source.
- Licence.
- Copyright notice.
- Source version/date.
- URL or local archive path.
- Transformation performed.
- Whether the file is original, converted, aligned or generated.

### Appendix F — Important filenames

| Name | Role |
|---|---|
| `interlinear_bible_reader.html` | Currently uploaded reader HTML |
| `interlinear_bible_reader_morphology_reordered.html` | Historical preferred morphology/reordered reader |
| `greek_interlinear.json` | Runtime NT data filename expected by current HTML |
| `greek_interlinear_personal.json` | Historical OpenGNT-derived dataset |
| `greek_interlinear_personal(2).json` | Uploaded OpenGNT-derived dataset used in recent alignment attempts |
| `tbesg.txt` | Local TBESG lexicon |
| `macula-greek-24.06.17.zip` | MACULA source archive |
| `build_nt_word_alignment.py` | Historical alignment generator |
| `nt_word_alignment.json` | Historical alignment output name |
| `nt_word_alignment.json.gz` | Historical compressed alignment output name |
| `nt_word_alignment_report.md` | Historical alignment report name |
| `nt_ambiguous_alignment_cases.csv` | Requested but not generated |
| `nt_ambiguous_alignment_report.md` | Requested but not generated |
| `septuagint_interlinear.json` | Planned LXX dataset |
| `morphology.json` | Proposed morphology reference |
| `morphology_mappings.json` | Proposed morphology mapping reference |
| `grammar_explanations.json` | Proposed grammatical explanations |
| `books.json` | Proposed book metadata |
| `sources.json` | Proposed source/provenance metadata |

---

## Final handover statement

The project's purpose is to provide an accessible, dependable way for ordinary readers to explore the original Greek Bible. It should combine readable contextual glosses with trustworthy source data, transparent provenance, accurate morphology and carefully qualified grammatical explanations.

The underlying data must remain more rigorous than the visible interface: source records are immutable, derived interpretation is labelled as such, user edits are separate, and uncertain word alignment is explicitly represented rather than hidden.

The immediate unfinished deliverable is the reproducible investigation and documentation of the 41 ambiguous OpenGNT/MACULA SBLGNT word alignments. After that, finalise the New Testament data/gloss contract, then proceed with morphology and the separately sourced Septuagint expansion.


---

## 21. LXX source validation — 20 December 2026

### 21.1 User instruction and scope

The user instructed that all project decisions and actions must be documented, including actions not explicitly requested in each prompt, and that one document must retain the project context. This file remains the canonical project history, decision and action log. New findings and decisions must be appended here; do not create competing history documents.

The user selected Rahlfs 1935 as the Greek textual basis for the LXX. The preferred morphology candidate is the standalone OpenScriptorium `lxx-morph` dataset, with CATSS/CCAT retained as a fallback/reference. Logos and creating a morphology dataset from scratch were explicitly ruled out. The user's quality priorities are accurate Greek, ideally accurate morphology, and a best-effort contextual English reading.

### 21.2 Important source distinction discovered

The name “OpenScriptorium” currently refers to more than one relevant resource. Do not conflate them:

1. **Standalone `OpenScriptorium/lxx-morph` repository** (`https://github.com/OpenScriptorium/lxx-morph`): its README describes a 59-book, word-level Rahlfs 1935 morphology dataset. It says each token has `surface`, `lemma`, `parsing`, `pos`, `source`, `confidence`, and `reasoning`. It describes a pipeline that runs Perseus Morpheus, sends ambiguous/unknown tokens for disambiguation, finalises token records with provenance, and applies per-token review/correction rules. The README declares the data CC BY 4.0 and code ISC. Its source-text statement says the diplomatic transcription is derived from Eliran Wong's digital Rahlfs 1935 edition.
2. **OpenScriptorium web application / main repository** (`https://github.com/openscriptorium/openscriptorium`): its current README describes its Rahlfs morphology as “from CATSS” and has an `import:rahlfs_morph` import task. That is not evidence that the main application is using the same standalone Morpheus-plus-editorial `lxx-morph` dataset. Treat the two pipelines as distinct unless source code and data prove otherwise.

This distinction is material. Earlier discussion sometimes used “OpenScriptorium morphology” generically. Going forward, when referring to the preferred candidate, use the exact name **OpenScriptorium standalone `lxx-morph` dataset by Seth Kushniryk**. When referring to the app's morphology import, call it **OpenScriptorium platform CATSS-derived Rahlfs morphology**.

Sources checked:
- `https://github.com/OpenScriptorium/lxx-morph` README, especially sections “Pipeline”, “License”, and “Source text”.
- `https://github.com/openscriptorium/openscriptorium` README, which describes its Rahlfs morphology as sourced from CATSS.
- `https://openscriptorium.org/posts/free-lxx-morphology` announcement, 1 June 2026.

### 21.3 Textual ancestry and alignment status

Eliran Wong's `LXX-Rahlfs-1935` repository identifies itself as based on Rahlfs 1935, but its README also states that it is based on CATSS/CCAT data. The CenterBLC LXX repository independently documents the same chain: its Rahlfs 1935 text comes from Eliran Wong, whose work is based on CATSS.

Therefore the currently documented ancestry is:

`Rahlfs 1935 printed edition` → `CATSS/CCAT electronic source` → `Eliran Wong LXX-Rahlfs-1935 digital edition` → `OpenScriptorium standalone lxx-morph diplomatic transcription`.

The standalone `lxx-morph` README says its morphology pipeline is based on Perseus Morpheus plus disambiguation and editorial correction. This suggests the morphological analyses are not simply copied unchanged from CATSS, but the Greek surface text has CATSS-related textual ancestry through Eliran Wong. This is an important distinction; it does not prove token-for-token identity with either CATSS or a physical Rahlfs copy.

**Textual alignment status: NOT VERIFIED.** No raw per-book files from `lxx-morph` or Eliran Wong's source repository were included in the current Bible-Ilge archive, and this audit did not obtain a complete raw source snapshot. No token-level comparison or checksum comparison has been performed. Do not claim the OpenScriptorium surface forms have been validated against Rahlfs 1935.

### 21.4 Coverage status

The standalone `lxx-morph` README and announcement claim coverage of 59 books, including the Pentateuch, historical books, prophets, wisdom literature, deuterocanonical books and Psalms of Solomon.

**The exact 59-book inventory was not independently inspected in this audit.** Therefore it is not yet verified that all 39 books in the user's current NIV Old Testament are individually represented, under the expected names and reference structures. The source's category-level coverage statement is not a substitute for a book-by-book crosswalk.

The current Bible-Ilge archive's `data/metadata/books.json` contains only the 27 New Testament books (IDs 40–66). It provides no existing Old Testament catalogue or NIV-to-LXX crosswalk. The LXX book catalogue remains to be created after the source inventory is obtained.

Required next check: enumerate every source file under `db/seeds/lxx_morph/`, map each to its Rahlfs/LXX canonical book identity, then map the 39 current NIV Old Testament titles to those identities. Record aliases and structural differences (e.g. Kingdoms/Samuel-Kings, Esdras/Ezra-Nehemiah, additions to Esther and Daniel, and Psalms/Odes) rather than assuming identical book boundaries.

### 21.5 Morphology completeness and quality status

The standalone repository documents these token fields: `surface`, `lemma`, `parsing`, `pos`, `source`, `confidence`, and `reasoning`. Its README documents conventions including suppletive lemmas, LSJ headwords, substantival adjectives as nouns, treatment of indeclinables, compound verbs, and certain syncretic adjective analyses.

The README's described workflow is:
1. Run Perseus Morpheus per verse.
2. Send ambiguous analyses and unknown forms to a worklist.
3. Resolve ambiguity in batches and supply dictionary lemmas where Morpheus fails.
4. Finalise per-token output with provenance fields.
5. Apply per-token corrections and rerun lexical corrections to a fixed point.

The creator's announcement explicitly identifies the work as that of a self-taught Koine student rather than a trained classicist and warns that specialist errors are likely. This is a candid limitation, not a quantified quality assessment.

**Completeness status: NOT MEASURED.** No raw JSON was available in the archive or successfully retrieved in this audit. We have not counted total tokens, blank lemmas, blank parses, missing POS, unknown source labels, confidence categories, or book/verse gaps.

**Accuracy status: NOT INDEPENDENTLY VALIDATED.** No representative sample has yet been checked against CATSS, lexicons, grammars or specialist-edited LXX references. The dataset should remain a candidate, not an authoritative source, until this work is done.

### 21.6 Important licensing and provenance issue

The standalone `lxx-morph` README declares its data CC BY 4.0, its code ISC, and Rahlfs 1935 public domain. However, Eliran Wong's `LXX-Rahlfs-1935` README declares that repository CC BY-NC-SA 4.0, states that it is based on CATSS, and asks users to submit a CATSS user declaration before downloading CATSS-related data. The OpenScriptorium standalone dataset says its diplomatic Greek transcription is derived from Eliran Wong's edition.

These statements create a **licensing/provenance question that has not been resolved**: the standalone morphology dataset's CC BY 4.0 declaration must be understood alongside the upstream Eliran Wong and CATSS terms, especially because the dataset contains Greek `surface` text as well as morphology. Do not assume that the CC BY 4.0 notice by itself settles rights in every included field or source-derived component. Do not assume that the public-domain status of the 1935 printed edition automatically resolves rights/conditions attached to a particular electronic transcription or CATSS file.

This does not establish that OpenScriptorium's CC BY 4.0 declaration is invalid. It means Bible-Ilge should obtain clarification of the exact data lineage and permission basis before relying on the data in a reproducible local build. The user's no-third-party-data-distribution policy remains in force regardless of what a licence permits.

Sources checked:
- `https://github.com/OpenScriptorium/lxx-morph` (CC BY 4.0 data declaration and Eliran Wong-derived source text statement).
- `https://github.com/eliranwong/LXX-Rahlfs-1935` (CC BY-NC-SA 4.0 declaration; CATSS basis and user declaration notes).
- `https://github.com/CenterBLC/LXX` (documents the Eliran Wong → CATSS source chain; its own derived repository declares CC BY-NC 4.0).

### 21.7 English glosses and Strong's

The standalone `lxx-morph` token schema described in its README does not include English glosses or Strong's numbers. Eliran Wong's separate `LXX-Rahlfs-1935` repository documents distinct datasets for English glosses and Strong's numbers, as well as morphology, transliteration and lexicon work. Its repository licence is CC BY-NC-SA 4.0 and it references CATSS source material. These additional datasets are therefore not automatically available for Bible-Ilge's intended build workflow; their precise field provenance and licensing need separate review.

The Bible-Ilge goal remains contextual English reading, not simply copying an existing gloss field. Any source glosses must remain distinguishable from Bible-Ilge editorial contextual glosses. The current NT contextual gloss architecture is not to be assumed suitable for LXX without a separate data contract.

### 21.8 Current audit result

| Validation item | Result | Evidence / limitation |
|---|---|---|
| Rahlfs 1935 stated source | Partially verified | `lxx-morph` README says Rahlfs 1935 and Eliran Wong-derived transcription; no raw text comparison |
| Text ancestry | Partially verified | Eliran Wong repository and CenterBLC document CATSS basis |
| Exact 59-book inventory | Not verified | README claims 59; raw directory inventory not inspected |
| All 39 NIV OT books | Not verified | No book-by-book crosswalk |
| Token-level text alignment | Not verified | No raw source snapshots / hashes / comparison |
| Morphology fields and conventions | Documentation verified | README documents fields and conventions |
| Morphology completeness statistics | Not verified | No dataset-wide counts |
| Morphology accuracy | Not independently validated | No CATSS/reference sample comparison yet |
| Data licence | Declared CC BY 4.0, upstream question open | Eliran Wong repo declares CC BY-NC-SA 4.0 and CATSS ancestry |
| Contextual English gloss coverage | Not established for standalone `lxx-morph` | Its core schema does not list glosses; Eliran Wong has a separate gloss dataset |
| Strong's coverage | Not established for standalone `lxx-morph` | Eliran Wong documents a separate Strong's dataset |

### 21.9 Decisions and actions recorded

**Existing user decisions (reaffirmed):**
- Use Rahlfs 1935 as the LXX Greek textual basis.
- Prefer the standalone OpenScriptorium `lxx-morph` dataset for morphology, subject to validation.
- Keep CATSS/CCAT as fallback/reference.
- Do not use Logos morphology or create a morphology corpus from scratch.
- Preserve a distinction between Greek text, morphological analysis, lexical interpretation and contextual English gloss.
- Do not distribute third-party source data; provide acquisition documentation and local build scripts, subject to source terms.

**New findings from this audit:**
- There are two distinct OpenScriptorium-related morphology resources: standalone `lxx-morph` (Morpheus plus disambiguation/review; CC BY 4.0 declared) and the main platform's Rahlfs morphology described as CATSS-derived.
- The standalone dataset's Greek surface text is derived from Eliran Wong's Rahlfs digital edition; Eliran Wong's repository documents CATSS as its basis.
- The standalone dataset's claimed 59-book coverage is not yet independently enumerated.
- Its README does not list glosses or Strong's in the core per-token schema.
- A licensing clarification is required because the standalone CC BY 4.0 declaration sits downstream of a digital source repository declaring CC BY-NC-SA 4.0 and CATSS restrictions.

**Actions completed:**
- Inspected the current Bible-Ilge `Archive.zip` file inventory and relevant historical context, metadata and README/licensing files.
- Confirmed the archive's `data/metadata/books.json` contains only the 27 NT book IDs 40–66.
- Reviewed the published READMEs/announcement for standalone `lxx-morph`, Eliran Wong's Rahlfs repository, the OpenScriptorium main platform and CenterBLC's LXX repository.
- Recorded the findings and limitations here.

**Not completed:**
- No OpenScriptorium raw JSON files were downloaded or inspected.
- No exact book list or 39-book NIV coverage crosswalk produced.
- No text token comparison or checksum audit performed.
- No morphology completeness statistics or sample accuracy comparison performed.
- No licensing clarification obtained from the source creators/rights holders.

### 21.10 Copyright analysis: ancient Greek text versus digital transcription

**User clarification and project position (20 December 2026):** The ancient Greek biblical works are in the public domain. The remaining rights question is not whether a modern contributor can claim the ancient authors’ copyright, but whether a particular printed or digital edition contains separately protectable editorial, typographical, database, or contractual elements. The project should not treat a restrictive licence label on a repository as proof that the underlying ancient Greek wording is copyrighted.

**Research findings (jurisdiction-specific; not legal advice):**
- Berne Convention Article 7(1) sets a general minimum term of life of the author plus 50 years; Article 7(6) allows countries to provide longer terms. Therefore, “Berne is life + 50” is not a universal maximum.
- Alfred Rahlfs lived 1865–1935 and died on 8 April 1935. Under New Zealand Copyright Act 1994 s 22(1), the ordinary term is 50 years from the end of the year of death; on that basis any copyright in his original editorial contribution expired at the end of 1985 in New Zealand. The EU generally applies life + 70 years, which would on the same assumption expire at the end of 2005. Confirm national rules and any special circumstances for each target jurisdiction before relying on this globally.
- New Zealand Copyright Act 1994 s 14 requires originality and says a work is not original to the extent it is a copy of another work. Section 25 gives a typographical arrangement of a published edition a 25-year term; for a 1935 edition that term would have expired at the end of 1960 in New Zealand. This is a separate, limited right in the typesetting/layout, not a perpetual monopoly over the Greek wording.
- A faithful transcription or scan of already-public-domain wording does not automatically acquire a new copyright merely because it has been digitised. A digital edition may nevertheless contain separately protectable original editorial choices, corrections, annotations, translations, selection/arrangement, software, or a qualifying database. These components must be assessed separately.
- EU Database Directive 96/9/EC provides a possible sui generis database right where the maker made substantial investment in obtaining, verifying or presenting database contents. That right concerns extraction/re-utilisation of all or a substantial part of a qualifying database; it does not turn each underlying public-domain Greek word into copyrighted expression. Qualification, maker location, investment, term and the relevant national implementation require separate analysis.
- A licence notice cannot create copyright in material that is genuinely public domain or owned by someone else. It can license rights the publisher actually controls. Separately, terms accepted by a downloader/user or a source-specific declaration may create contractual obligations for that person, even where copyright in the underlying text has expired. A contract should not be assumed to bind every downstream person merely because it appears in a repository notice.

**Source-chain facts:** Eliran Wong’s `LXX-Rahlfs-1935` README says it is based on CATSS/CCAT and carries a CC BY-NC-SA 4.0 notice for the repository project; it also says users/recipients of original CATSS data must complete a CATSS user declaration. CenterBLC independently describes its Rahlfs 1935 text as sourced from Eliran Wong and says Wong’s work is based on CATSS. OpenScriptorium `lxx-morph` describes its source text as a diplomatic transcription derived from Eliran Wong’s public-domain digital Rahlfs edition and declares its morphology data CC BY 4.0. These notices are not, by themselves, a definitive adjudication of rights in the bare Greek text. They do establish provenance and a licensing/contractual question for the composite digital resources.

**Project conclusion for now:** Treat the ancient Greek wording and Rahlfs 1935 edition text as public-domain material in New Zealand, subject to checking the particular transcription for separately protectable additions and any contractual obligations actually accepted. Do not infer that Eliran Wong’s CC BY-NC-SA notice necessarily restricts reuse of a clean, faithful transcription of the public-domain Greek text. Conversely, do not assume that all files in his repository, CATSS electronic data, morphology, glosses, Strong’s links, verse mapping or database structure are public domain. Keep those layers separate. The standalone `lxx-morph` morphology data remains declared CC BY 4.0 by OpenScriptorium; its source-text component should be documented independently.

**Actions recorded:** Reviewed New Zealand Copyright Act 1994 ss 14, 22 and 25; Berne Convention Article 7; EU Database Directive 96/9/EC; Alfred Rahlfs’ biographical dates; and the relevant Eliran Wong, CenterBLC and OpenScriptorium repository statements. Corrected the previous overly broad framing that treated the upstream CC BY-NC-SA notice as necessarily controlling the bare Greek text.

**Outstanding:** Inspect the exact Eliran Wong files used by `lxx-morph`, identify any editorial/transcription/database additions beyond faithful Greek text, check whether any source-specific CATSS declaration or access terms were actually accepted by the project, and obtain clarification if necessary. This is a source-component analysis, not a reason to presume that the ancient text itself is restricted.

### 21.11 Next execution sequence

1. Obtain the standalone `OpenScriptorium/lxx-morph` repository at a fixed commit; record commit SHA and hashes for each per-book JSON file.
2. Enumerate all 59 source books and map the 39 current NIV OT books to exact source identifiers; separately classify extras for the Apocrypha section.
3. Run dataset-wide statistics: verses, tokens, missing/empty lemma, parsing and POS, confidence/source distributions, and duplicate/malformed token records.
4. Compare Greek `surface` sequences against a separately acquired Rahlfs 1935 text source, preserving punctuation/orthographic normalisation rules and recording every mismatch. Because both sources may share CATSS ancestry, also inspect a small sample against the printed Rahlfs edition or a trusted independent transcription where possible.
5. Compare a stratified morphology sample with CATSS and authoritative Greek references, focusing on ambiguous forms, irregular verbs, participles, indeclinables, and cases where alternate parses materially affect meaning.
6. Analyse rights by component: bare public-domain Greek wording; any original transcription/editorial additions; morphology; glosses/Strong’s; verse mapping; database structure; and any access contracts or declarations actually accepted. Ask maintainers only about genuinely unresolved rights in those components. Do not treat a repository-wide licence label as conclusive proof of copyright in the underlying Greek text.
7. Decide whether to accept the dataset as the primary morphology input, retain it only as a candidate/reference, or fall back to CATSS subject to its terms.
8. Define a separate LXX gloss strategy after the text/morphology source contract is stable.
