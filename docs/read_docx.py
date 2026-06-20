import sys
from docx import Document

doc = Document(sys.argv[1])
out_path = sys.argv[2] if len(sys.argv) > 2 else "output.txt"
with open(out_path, "w", encoding="utf-8") as f:
    for para in doc.paragraphs:
        f.write(para.text + "\n")
    # Also extract tables
    for i, table in enumerate(doc.tables):
        f.write(f"\n=== TABLE {i+1} ===\n")
        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            f.write(" | ".join(cells) + "\n")
print(f"Written to {out_path}")
