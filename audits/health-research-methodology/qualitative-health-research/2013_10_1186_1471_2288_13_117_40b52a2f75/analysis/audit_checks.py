import json
import re
from pathlib import Path

ws = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1186_1471_2288_13_117_40b52a2f75")
paper_md = (ws / "parsed/paper.md").read_text(encoding="utf-8")
refs_data = json.loads((ws / "parsed/references.json").read_text(encoding="utf-8"))
doc_data = json.loads((ws / "parsed/document.json").read_text(encoding="utf-8"))

# 1. Extract all bracketed citation numbers from paper_md
cite_brackets = re.findall(r"\[([0-9,\-\s]+)\]", paper_md)
cited_nums = set()
for grp in cite_brackets:
    for part in grp.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            cited_nums.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            cited_nums.add(int(part))

# 2. Parse individual references from raw_citation blob
raw_refs = refs_data[0]["raw_citation"]
# Find numbered references 1. through 41.
ref_matches = list(re.finditer(r"(?:^|\s)(\d{1,2})\.\s+([A-Z][a-zA-ZÀ-ÿ\-]+)", raw_refs))
ref_nums = [int(m.group(1)) for m in ref_matches]

print(f"Total unique cited numbers in text: {len(cited_nums)} (range {min(cited_nums)}..{max(cited_nums)})")
print(f"Missing from 1..41 in text citations: {sorted(set(range(1, 42)) - cited_nums)}")
print(f"Extra outside 1..41 in text citations: {sorted(cited_nums - set(range(1, 42)))}")
print(f"Parsed reference numbers from raw_citation: {len(ref_nums)} -> {ref_nums}")

# 3. Extract all numeric tokens in paper_md (excluding headers/page markers/URLs/dates/citations)
clean_lines = []
for line in paper_md.splitlines():
    if "biomedcentral.com" in line or "Gale et al. BMC" in line or line.startswith("Page "):
        continue
    if line.startswith("Received:") or line.startswith("Published:") or "Edgbaston" in line or "Stevenage" in line or "Aston Triangle" in line:
        continue
    clean_lines.append(line)
clean_text = "\n".join(clean_lines)
# Strip bracketed citations
clean_no_cites = re.sub(r"\[[0-9,\-\s]+\]", "", clean_text)
nums = re.findall(r"\b\d+(?:\.\d+)?%?\b", clean_no_cites)
print("Numeric tokens in body text (excluding citations/headers/addresses):", nums)

# 4. Check for statistical test patterns (p-values, t, F, chi2, r, z, CI, SD, OR, HR)
stat_patterns = [
    r"\bp\s*[<>=]\s*0?\.\d+",
    r"\b[tFz]\s*\(\s*\d+",
    r"\bchi[\s\-]*square",
    r"\b95%\s*CI\b",
    r"\bSD\s*=",
    r"\bmean\s*=",
    r"\bN\s*=\s*\d+",
    r"\bn\s*=\s*\d+",
]
for pat in stat_patterns:
    hits = re.findall(pat, clean_text, flags=re.I)
    if hits:
        print(f"Stat pattern {pat}: {hits}")

# 5. Check Additional file section references
add_file_refs = re.findall(r"Additional [Ff]ile 1[^.)]*", paper_md)
print("Additional file 1 references:", add_file_refs)

# 6. Check PDF page count and images/tables via pymupdf if installed
try:
    import fitz
    pdf = fitz.open(ws / "raw/paper.pdf")
    print(f"PDF page count: {len(pdf)}")
    for i, page in enumerate(pdf, 1):
        imgs = page.get_images()
        drawings = page.get_drawings()
        tables = page.find_tables()
        print(f"  Page {i}: {len(imgs)} images, {len(drawings)} drawings, {len(tables.tables)} detected tables")
except Exception as e:
    print("PyMuPDF check error:", e)
