
import csv
import json
import re
from collections import defaultdict

BASE_FILE = "OpenGNT_version3_3.csv"
FEATURE_FILE = "OpenGNT_keyedFeatures.csv"
OUTPUT_FILE = "greek_interlinear.json"

def read_file(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter="\t"))        

def groups(row):
    return re.findall(r"〔(.*?)〕", "|".join(row))

def parts(group):
    return group.split("｜")

base_rows = read_file(BASE_FILE)
feature_rows = read_file(FEATURE_FILE)

print("Base rows:", len(base_rows))
print("Feature rows:", len(feature_rows))

# Keyed features: OGNTsort is group 2, OpenGNTGloss is group 5.
features = {}

for row in feature_rows[1:]:
    g = groups(row)

    if len(g) < 5:
        continue

    feature_order = parts(g[1])[0].strip()
    gloss_values = parts(g[4])

    features[feature_order] = {
        "mounce": gloss_values[0].strip() if len(gloss_values) > 0 else "",
        "tyndale": gloss_values[1].strip() if len(gloss_values) > 1 else "",
        "opengnt": gloss_values[2].strip() if len(gloss_values) > 2 else ""
    }

print("Feature records indexed:", len(features))

verses = defaultdict(list)
unmatched = []
missing_glosses = []
processed = 0

# Base text:
# group 2 = Book, Chapter, Verse
# group 3 = Greek word fields
# group 5 = transliteration fields

for row in base_rows[1:]:
    g = groups(row)

    if len(g) < 5:
        continue

    order = row[0].strip()
    location = parts(g[1])
    greek_data = parts(g[2])
    translit_data = parts(g[4])

    if len(location) < 3 or len(greek_data) < 6:
        continue

    try:
        book, chapter, verse = map(int, location[:3])
    except ValueError:
        continue

    feature = features.get(order)

    if feature is None:
        unmatched.append(order)
        gloss = ""
    else:
        gloss = feature

    if not gloss:
        missing_glosses.append(order)

    word = {
        "order": int(order),
        "greek": greek_data[2],
        "transliteration": translit_data[1],
        "gloss": gloss,
        "strong": greek_data[5]
    }

    verses[(book, chapter, verse)].append(word)
    processed += 1

output = []

for (book, chapter, verse), words in sorted(verses.items()):
    words.sort(key=lambda w: w["order"])

    output.append({
        "book": book,
        "chapter": chapter,
        "verse": verse,
        "words": words
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print("\n--- RESULTS ---")
print("Verses written:", len(output))
print("Words written:", processed)
print("Unmatched words:", len(unmatched))
print("Missing glosses:", len(missing_glosses))
print("Output:", OUTPUT_FILE)

if output:
    print("\nFirst verse:")
    print(json.dumps(output[0], ensure_ascii=False, indent=2))

if unmatched:
    print("\nFirst unmatched IDs:", unmatched[:10])

