# Bible - Interlinear Greek-English 

## integrated New Testament interlinear reader

This package combines the existing reader and its original data/reference files with
nt_alignment_v1.json (41 reviewed OpenGNT–MACULA token alignment records).

Run locally from this directory:

``` python -m http.server 8000```

Then open:

http://localhost:8000/interlinear_bible_reader.html

The reader loads the alignment dataset from data/alignment/nt_alignment_v1.json.
For the 41 reviewed OpenGNT tokens, the Interlinear words table and Cards view show
alignment status and adjudication status. Tokens outside this reviewed sample are
labelled “Not reviewed”; this does not mean they are unaligned.

OpenGNT glosses are the preferred display gloss. Original gloss data and the
alignment source fields are retained. The alignment status is not upgraded by the
reader: probable records remain probable, and resolved records retain their
original review/adjudication metadata.

Original reader files and datasets are preserved. The alignment schema, README,
and validation report are in data/alignment/.

Serve over HTTP rather than opening the HTML as file://, because the reader uses fetch().
The reader depends on external CDN-hosted Tailwind CSS, Font Awesome and Google Fonts.

Contextual English coverage: John 1:1-18 has an initial contextual layer. John 1:19-51 and other passages currently fall back to OpenGNT glosses until reviewed.

Contextual English coverage: John 1:1-51 has contextual entries. Verses 19-51 are an initial editorial pass requiring review; other passages fall back to OpenGNT glosses.
