import pymupdf
import re
import json

PDF_PATH = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1007_s11135_017_0574_8_150cabe26f/raw/paper.pdf"
doc = pymupdf.open(PDF_PATH)

print(f"Total pages: {len(doc)}")

# 1. Print all footnotes (pages 1-12)
print("\n=== FOOTNOTES FROM PDF ===")
for i in range(12):
    text = doc[i].get_text("text")
    lines = text.splitlines()
    # Find footnotes at bottom (lines before page number 1893+i)
    page_num = str(1893 + i)
    print(f"--- Page {i+1} (journal p. {page_num}) ---")
    # Look for footnote rule or small font blocks
    blocks = doc[i].get_text("dict")["blocks"]
    for b in blocks:
        if "lines" not in b:
            continue
        sizes = [s["size"] for l in b["lines"] for s in l["spans"] if s["text"].strip()]
        if sizes and min(sizes) < 8.5:
            btxt = " ".join("".join(s["text"] for s in l["spans"]) for l in b["lines"])
            if not btxt.strip().startswith("123") and "Qual Quant" not in btxt and "Saunders et al." not in btxt and "Saturation in qualitative research" not in btxt:
                print(f"  [size {min(sizes):.1f}-{max(sizes):.1f}] {btxt}")

# 2. Extract all numbers/statistics in body (pages 1-12)
print("\n=== NUMERIC/STATISTICAL MENTIONS IN BODY ===")
body_text = "\n".join(doc[i].get_text("text") for i in range(12))
for pat in [r'\bp\s*[<>=]\s*0?\.\d+', r'\b[tFz]\s*\(\d+', r'\b\d+(?:\.\d+)?\s*%', r'\b(?:N|n)\s*=\s*\d+', r'\b\d+\s+(?:participants|interviews|studies|themes|codes|models|focus groups)']:
    matches = re.findall(pat, body_text, re.IGNORECASE)
    if matches:
        print(f"  Pattern {pat}: {matches}")

# 3. Extract all references from pages 12-15
print("\n=== REFERENCES CHECK ===")
ref_text = "\n".join(doc[i].get_text("text") for i in range(11, 15))
start = ref_text.find("References")
ref_section = ref_text[start:]
# Remove running headers/footers
ref_lines = []
for line in ref_section.splitlines()[1:]:
    s = line.strip()
    if s in ("123", "B. Saunders et al.", "Saturation in qualitative research") or re.fullmatch(r"190[4-7]", s):
        continue
    ref_lines.append(s)

# Reconstruct references using PDF hanging indent (x0)
refs = []
cur = ""
for pno in range(11, 15):
    blocks = doc[pno].get_text("dict")["blocks"]
    in_refs = (pno > 11)
    for b in blocks:
        if "lines" not in b:
            continue
        for l in b["lines"]:
            txt = "".join(s["text"] for s in l["spans"]).strip()
            if txt == "References":
                in_refs = True
                continue
            if not in_refs:
                continue
            if txt in ("123", "B. Saunders et al.", "Saturation in qualitative research") or re.fullmatch(r"190[4-7]", txt):
                continue
            x0 = l["bbox"][0]
            if x0 < 90: # new reference
                if cur:
                    refs.append(cur)
                cur = txt
            else:
                if cur.endswith("-"):
                    cur = cur[:-1] + txt
                else:
                    cur += " " + txt
if cur:
    refs.append(cur)

print(f"Total parsed references from PDF: {len(refs)}")
for idx, r in enumerate(refs, 1):
    # extract author surname + year
    ym = re.findall(r'\((\d{4})\)', r)
    year = ym[-1] if ym else "????"
    surname = r.split(",")[0].strip()
    print(f"  {idx:2d}. {surname} ({year}) :: {r}")

# 4. Extract all in-text citations (Author ... Year) and page numbers
print("\n=== IN-TEXT PAGE CITATIONS VS REF PAGE RANGES ===")
# Find patterns like "Author (YEAR: p. X)" or "(Author YEAR: p. X)"
page_cites = re.findall(r'([A-Z][A-Za-z\u00C0-\u024F\'\-]+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\u00C0-\u024F\'\-]+|\s+et\s+al\.?)?)\s*\(?(\d{4}):\s*pp?\.\s*(\d+(?:[\-–]\d+)?)\)?', body_text)
for auth, yr, pg in page_cites:
    print(f"  {auth} ({yr}): p(p). {pg}")
