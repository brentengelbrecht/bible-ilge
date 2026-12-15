# data/metadata: book names

| File | What it is |
|---|---|
| `books.json` | Maps each book number to its English name |

Nothing is downloaded or generated: the file is included in the project.

## What it is used for

The reader uses it to show book names in the book dropdown, the verse heading and the notes and link labels. The numbers are the book numbers used in the OpenGNT data and in the reader's verse keys (`book:chapter:verse`, so `43:3:16` is John 3:16). They run from 40 (Matthew) to 66 (Revelation), continuing a numbering of the whole Bible in which the New Testament starts at 40.

The dropdown lists only the books that actually occur in the Greek dataset.

## File format

A single JSON object with the book number as a string key and the name as the value:

```json
{
  "40": "Matthew",
  "41": "Mark",
  "43": "John"
}
```

## Recreating it

If the file is lost, create `data/metadata/books.json` with these 27 entries, numbered in order from 40:

Matthew, Mark, Luke, John, Acts, Romans, 1 Corinthians, 2 Corinthians, Galatians, Ephesians, Philippians, Colossians, 1 Thessalonians, 2 Thessalonians, 1 Timothy, 2 Timothy, Titus, Philemon, Hebrews, James, 1 Peter, 2 Peter, 1 John, 2 John, 3 John, Jude, Revelation.

So `"40": "Matthew"`, `"41": "Mark"`, and so on up to `"66": "Revelation"`. To show a different language, change the values; keep the keys.

## Licensing

A plain list of book names with no third-party content. Use it freely.
