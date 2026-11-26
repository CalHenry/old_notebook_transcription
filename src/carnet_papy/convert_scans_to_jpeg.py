from pdf2image import convert_from_path
from pathlib import Path


SOURCE = Path("data/pdf")
OUTPUT = Path("data/scans")

OUTPUT.mkdir(exist_ok=True)

for pdf in SOURCE.glob("*.pdf"):
    pages = convert_from_path(pdf, dpi=300)

    for i, page in enumerate(pages, start=1):
        output = OUTPUT / f"{pdf.stem}_page_{i}.jpg"
        page.save(output, "JPEG", quality=95)

print("DOne")
