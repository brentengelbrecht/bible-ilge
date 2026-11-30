# Contextual English glosses

Contextual English is a separate editorial display layer. It does not overwrite OpenGNT, Tyndale, Greek surface forms, lemmas, or morphology.

## Current coverage
- John 1:1–18: initial contextual rendering layer.
- John 1:19–51: first contextual editorial pass added; requires a full read-through and refinement.
- Other passages: reader falls back to original OpenGNT glosses unless a contextual entry exists.

## Editorial principles
1. Render each Greek word's contribution in its sentence, not automatically its dictionary form.
2. Prefer ordinary, natural English over grammatical labels or infinitive-style glosses.
3. Allow phrase-level English: several Greek words may contribute to one natural English expression.
4. English function words may be supplied where needed for readable English.
5. Preserve Greek text and original source glosses unchanged.
6. Keep contextual glossing distinct from morphology, lexical information, and alignment confidence.
7. Treat contextual entries as editorial proposals for review, not mechanically certain one-to-one translations.

## Review status
John 1:1–51 now has contextual entries. The work on verses 19–51 is an initial pass, not a final translation. Read the chapter in continuous English and check every phrase against the Greek before treating it as publication-ready.

## Data format
`data/glosses/contextual_glosses_v1.json` is keyed by `book:chapter:verse:word_order`.
Each entry contains `gloss` and an explanatory `note`.
