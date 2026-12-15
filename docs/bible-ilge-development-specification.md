# bible-ilge — Development Specification

**Status:** Working specification  
**Prepared:** 11 December 2026

## 1. Purpose and reader layers

Make the meaning of the Greek New Testament accessible to ordinary readers without hiding the richness of the original Greek.

**Principle:** Understandable first. Original Greek always visible. Scholarly depth available when wanted.

The reader has three layers:
1. **Read:** natural, contextual English at verse level.
2. **Explore:** Greek tokens, transliteration, Strong’s numbers, morphology, and token-level glosses.
3. **Investigate:** source comparisons, alignment decisions, textual details, and advanced grammar.

## 2. Editorial rules

### Two distinct English layers
- **Interlinear gloss:** what each Greek token contributes, displayed in Greek word order.
- **Contextual reading:** natural English for the whole verse, displayed separately.

Contextual readings may use natural English syntax and reorder phrases. Interlinear glosses must not.

### Token alignment
1. Preserve Greek token order.
2. Attach each gloss only to the Greek token it represents.
3. Never move or swap glosses between tokens to improve English flow.
4. Keep grammatical roles accurate.
5. Supply English function words cautiously; mark supplied words where appropriate.
6. Do not make a Greek token appear to represent an English preposition or subject pronoun that it does not represent.
7. Preserve OpenGNT and MACULA source data unchanged.
8. Keep source glosses, editorial glosses, and user overrides separate and traceable.

### Verbs and pronouns
- Use an inflected English verb (e.g. “is”, “was”, “will be”) when morphology and context make it unambiguous.
- Do not attach an unrepresented subject pronoun to a verb gloss (“I said”, “you will see”).
- Prefer “him” over “to him” when the Greek token represents the pronoun and the preposition is only required by English syntax.
- Check person, number, tense, and voice; avoid simplistic index-based inflection.
- Render οἶδα according to its contextual sense (“know”), not mechanically as “have known”.

### Noun number
When morphology marks a noun plural, its English gloss should normally be plural.

### Provenance
Every displayed gloss must be traceable to OpenGNT, MACULA, an editorial gloss, or a user override. Never overwrite source glosses to store editorial preferences.

## 3. Mandatory John regression fixtures

### John 1:4
In `τῶν ἀνθρώπων`, `τῶν` (G3588) is the definite article, genitive plural masculine. Its interlinear gloss is **“the”**, not “of”. “Of” may express the genitive relationship in natural English, but is not the lexical gloss of the article. `ἀνθρώπων` is plural; use “humans” or “people”.

| Greek token | Required gloss |
|---|---|
| ἐν | in |
| αὐτῷ | him |
| ζωὴ | life |
| ἦν | was |
| καὶ | and |
| ἡ | the |
| ζωὴ | life |
| ἦν | was |
| τὸ | the |
| φῶς | light |
| τῶν | the |
| ἀνθρώπων | humans / people |

### John 1:3
Preserve these associations and Greek order:

| Greek token | Required gloss |
|---|---|
| πάντα | all things |
| δι᾽ | through |
| αὐτοῦ | him |
| ἐγένετο | came into being |
| καὶ | and |
| χωρὶς | apart from |
| αὐτοῦ | him |
| ἐγένετο | came into being |
| οὐδὲ | not even |
| ἕν | one thing |
| ὃ | which / that |
| γέγονεν | has come into being |

These are regression fixtures, not a complete translation policy.

## 4. Data architecture

Keep five distinct, versioned layers:
1. **Original source data:** Greek text, token order, source glosses, lemmas, Strong’s numbers, morphology, source identifiers; immutable.
2. **Alignment data:** source-token links, confidence, review state, and evidence.
3. **Editorial token glosses:** keyed by stable verse and token identifiers.
4. **Contextual readings:** verse-level natural English readings, separately keyed and versioned.
5. **User preferences:** preferred glosses, stored separately from source/editorial data.

Prefer stable source token IDs. Otherwise use validated book/chapter/verse/token-order keys.

Suggested display precedence: user override → selected editorial gloss → selected source gloss → explicit fallback. Preserve source gloss and provenance when an override is active.

Alignment statuses are `resolved`, `probable`, and `unresolved`. Preserve original assessment, later adjudication, reviewer, date, confidence, rationale, and evidence. Never silently promote uncertain alignments.

## 5. Step-by-step implementation plan

### Step 1 — Establish a reproducible baseline
1. Gather reader HTML, Greek dataset, metadata, morphology, alignment, glosses, and project documentation.
2. Record filenames, versions, dates, and SHA-256 checksums.
3. Confirm local HTTP-server startup.
4. Identify authoritative source files versus derived/editorial files.
5. Preserve an untouched baseline.

**Acceptance:** reproducible baseline; required files load; inventory and checksums recorded.

### Step 2 — Repair startup and data loading
1. Inspect strict-mode JavaScript for undeclared assignments.
2. Declare `contextualGlossData` before destructuring assignment (e.g. `let contextualGlossData = {};`).
3. Check each fetch response for HTTP success before JSON parsing.
4. Report the failing filename and useful error detail.
5. Verify the John 1 contextual-reading file loads if its panel is shown.

**Acceptance:** no `ReferenceError`; actionable load errors.

### Step 3 — Fix morphology-dialog scrolling
1. Apply `overscroll-behavior: contain` to modal backdrop/content.
2. Save existing inline overflow styles for `body` and `html` when opening.
3. Lock background scrolling while the modal is open.
4. Restore the exact previous styles on close, Escape, and other dismissal paths.
5. Coordinate multiple dialogs (including Strong’s lookup) so one cannot unlock the page while another remains open.
6. Test mouse wheel, trackpad, touch, and keyboard scrolling.

**Acceptance:** modal content scrolls without moving the dimmed background; closing restores page scrolling.

### Step 4 — Add editable preferred glosses
1. In the **Alignment** column, add an input for the preferred English gloss.
2. Keep alignment status visible separately.
3. Pre-fill from a saved override, otherwise the currently selected gloss.
4. Store edits in a dedicated user-preference layer, never source data or alignment records.
5. Update the **English Gloss** display immediately.
6. Add reset/remove-override behavior.
7. Persist edits across verse navigation and reloads.
8. Validate blank values, whitespace, and token keys.

**Acceptance:** edit, immediate update, persistence, and reset work without source-data mutation.

### Step 5 — Rebuild John 1–21 token glosses
1. Treat the current v2 gloss file as a working input, not a finished authority.
2. Review all 21 chapters and 878 verses against Greek token sequence and morphology.
3. Preserve exact token order and token-to-gloss association.
4. Correct plural noun glosses.
5. Review verbs for person, number, tense, voice, and contextual sense.
6. Remove subject pronouns accidentally attached to verb tokens.
7. Remove unnecessary prepositions from pronoun glosses.
8. Review articles and particles independently; John 1:4 `τῶν` must be “the”, not “of”.
9. Review lexical exceptions such as οἶδα (“know”).
10. Eliminate malformed forms such as “gos”, “throwed”, “runing”, and “carryed”.
11. Keep editorial glosses separate from source glosses.
12. Record unresolved decisions rather than guessing.

**Acceptance:** all 21 chapters covered; every gloss maps to its own token; noun-number and verb checks pass; John 1:3–4 fixtures pass.

### Step 6 — Complete contextual readings for the whole Gospel of John (required release scope)
1. Retain the existing 51 John 1 verse-level readings as a separate contextual-reading layer.
2. Create contextual readings for every verse in John 2–21: **827 additional readings**.
3. The complete Gospel of John contains **878 verses**: 51 existing readings in John 1 plus 827 still to be produced in John 2–21.
4. Work directly from the Greek text, morphology, and surrounding context; do not copy a copyrighted English Bible translation.
5. Write natural, readable English at the verse level while preserving the meaning and relevant nuance of the Greek.
6. Keep these readings separate from token-by-token interlinear glosses; do not rearrange or repurpose token glosses to manufacture verse-level English.
7. Record editorial provenance, version, and review status for every reading.
8. Review consistency of style and terminology across all 21 chapters.
9. Integrate the complete layer into the reader and verify chapter/verse navigation and display across all 878 verses.
10. Until all 878 readings have been drafted, reviewed, and integrated, describe coverage accurately as John 1 only; do not imply John 2–21 are complete.

**Acceptance:** 878/878 verse readings present; 51 existing John 1 readings retained and reviewed; 827 John 2–21 readings completed; each reading traceable to Greek analysis; editorial provenance recorded; no copied copyrighted translation; complete-reader integration and chapter-by-chapter QA passed.

### Step 7 — Alignment audit
1. Validate alignment JSON against the v1 schema.
2. Recheck probable and unresolved cases.
3. Preserve original assessments and evidence.
4. Treat OpenGNT gloss preference as display preference, not alignment evidence.
5. Use Strong’s, lemma, and morphology as supporting—not sole—matching evidence.
6. Do not silently change source tokenization or Greek source data.

### Step 8 — Remove unwanted Mounce dependency
1. Search code, datasets, labels, selectors, and documentation for Mounce references.
2. Remove Mounce options/data from the reader as requested.
3. Verify fallback gloss selection.
4. Regression-test gloss display and filters.

### Step 9 — End-to-end quality assurance
Test startup/refresh, navigation, John 1–21, John 1:3–4 fixtures, plural nouns, verb agreement, user edits/persistence/reset, modal scrolling, Strong’s lookup, missing/corrupt JSON, mobile/desktop layouts, and source-data immutability.

Automate schema validation, token-count/order comparison, fixture assertions, plural morphology checks, and malformed-form scans where practical.

### Step 10 — Package and release
Include reader HTML, all required data/reference files, schemas, versioned editorial data, README/startup instructions, changelog, provenance notes, test report, and SHA-256 checksums. Extract into a clean directory and verify it runs without external files.

## 6. Known issues to guard against

- John 1:4 `τῶν` was incorrectly glossed “of”; required “the”.
- Prior verb-inflection logic produced person-agreement errors.
- Malformed forms were observed: “gos”, “throwed”, “runing”, “carryed”.
- Some verb glosses incorrectly included a subject pronoun.
- A reported count of 1,503 inflected verbs was not supported by the actual generated data; recompute before reporting.
- A previous HTML build assigned `contextualGlossData` without declaring it in strict mode.
- The inspected v2 HTML lacked the John 1 contextual-reading panel and preferred-gloss controls.
- Morphology-dialog background scrolling remained unresolved in the inspected build.

## 7. Alignment background

The MACULA file previously identified was `SBLGNT/tsv/macula-greek-SBLGNT.tsv`. Greek normalization used Unicode NFD, lowercase, removal of combining diacritics, and final-sigma normalization.

Earlier analysis reported 7,938 intersecting verse keys, 6,305 identical normalized token-sequence pairs, and 135,990 matched Greek token pairs; 2,023 OpenGNT tokens and 1,751 MACULA tokens were unpaired. This used sequence alignment and a repeated-token ambiguity heuristic, not exhaustive scholarly adjudication. Re-run against current files before relying on these totals.

## 8. Release checklist

- [ ] Baseline and source inventory recorded
- [ ] Original source data preserved
- [ ] Startup and data loading fixed
- [ ] Morphology modal scroll containment fixed
- [ ] Preferred-gloss editing, persistence, and reset implemented
- [ ] John 1–21 token glosses reviewed
- [ ] John 1:3 and John 1:4 fixtures pass
- [ ] Verb/person/number and noun-number checks pass
- [ ] Alignment schema and review audit pass
- [ ] Mounce dependency removed as required
- [ ] Contextual readings separated and attributed
- [ ] Desktop/mobile tests pass
- [ ] README, changelog, validation report, and checksums included
- [ ] Clean extracted archive runs successfully

## 9. Scope note

This document specifies work to be completed; it does not claim the changes have already been implemented. A complete verified John 1–21 revision, modal fix, editable gloss control, and runnable release must only be described as complete after updating and testing the corresponding code and data.
