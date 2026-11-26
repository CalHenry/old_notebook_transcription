import json
from pathlib import Path

"""
Convert the text in a jsonl file into a Typst file.
Each line becomes a new page in Typst
"""

CONTENT = Path("data/transcriptions/predictions.jsonl")
BOOK = Path("data/book/carnet_transcripted.typ")
TEXT_KEY = "response"

def lit(s):
    # emit the text as a Typst string, so no markup characters are interpreted
    return '#"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

header = '''#set document(title: "My Book")
#set page(paper: "a5", margin: (x: 1.8cm, y: 2cm), numbering: "1")
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(justify: true, first-line-indent: 1em, leading: 0.65em)

'''

with open(CONTENT, encoding="utf-8") as f, open(BOOK, "w", encoding="utf-8") as o:
    o.write(header)
    for line in f:
        line = line.strip()
        if not line:
            continue
        text = json.loads(line)[TEXT_KEY].strip()
        for para in text.split("\n\n"):
            para = " ".join(para.split())  # unwrap hard line breaks
            if para:
                o.write(lit(para) + "\n\n")
