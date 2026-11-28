import pymupdf
import re

PDF_PATH = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1007_s11135_017_0574_8_150cabe26f/raw/paper.pdf"
doc = pymupdf.open(PDF_PATH)

print("=== ALL 11 FOOTNOTES ===")
for pno in range(12):
    blocks = doc[pno].get_text("dict")["blocks"]
    for b in blocks:
        if "lines" not in b:
            continue
        # Footnotes are in bottom half (y0 > 500) and font size ~8.0
        if b["bbox"][1] > 420 and b["bbox"][3] < 605:
            sizes = [s["size"] for l in b["lines"] for s in l["spans"] if s["text"].strip()]
            if sizes and max(sizes) <= 8.2:
                txt = " ".join("".join(s["text"] for s in l["spans"]) for l in b["lines"]).strip()
                if txt and not txt.startswith("123") and "Qual Quant" not in txt and "Saunders" not in txt and "Saturation in qualitative" not in txt and "Institute for Primary" not in txt and "School of Health" not in txt and "Acknowledgements" not in txt and "Compliance" not in txt and "Open Access" not in txt:
                    print(f"[p.{1893+pno}] {txt}\n")

print("=== NUMERIC MENTIONS ===")
body = "\n".join(doc[i].get_text("text") for i in range(12))
for pat in [r'\bp\s*[<>=]\s*0?\.\d+', r'\b[tFz]\s*\(\d+', r'\b\d+(?:\.\d+)?\s*%', r'\b(?:N|n)\s*=\s*\d+', r'\b\d+\s+(?:participants|interviews|studies|themes|codes|models|focus groups|sets)']:
    matches = re.findall(pat, body, re.IGNORECASE)
    if matches:
        print(f"  {pat}: {matches}")

print("\n=== EXTRACT REFERENCES PROPERLY ===")
refs = []
cur = ""
in_refs = False
for pno in range(11, 15):
    blocks = doc[pno].get_text("dict")["blocks"]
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
            # Check x0 values
            if x0 < 62:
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

print(f"Total references in bibliography: {len(refs)}")
ref_keys = []
for i, r in enumerate(refs, 1):
    # First author surname
    surname = r.split(",")[0].strip()
    years = re.findall(r'\((\d{4})\)', r)
    year = years[-1] if years else "????"
    ref_keys.append((surname, year, r))

# Extract in-text years and surrounding author names
cites = re.findall(r'([A-Z][A-Za-z\u00C0-\u024F\'\-]+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\u00C0-\u024F\'\-]+|\s+et\s+al\.?|\s+el\s+al\.?)?)\s*\(?((?:19|20)\d{2}(?:,\s*(?:19|20)\d{2})*)', body)
# Normalize citations
cited_pairs = set()
for auth, yrs in cites:
    for y in re.findall(r'(?:19|20)\d{2}', yrs):
        cited_pairs.add((auth.strip(), y))

# Also check van Manen et al. 2016
for m in re.finditer(r'(van\s+Manen(?:\s+et\s+al\.?)?)\s*\(?((?:19|20)\d{2})', body):
    cited_pairs.add((m.group(1), m.group(2)))

# Check which references are cited and which cited pairs match references
ref_matched = set()
unmatched_cites = []
for auth, yr in sorted(cited_pairs):
    first = auth.split()[0].replace("’", "'")
    if first.lower() == "van":
        first = "van Manen"
    found = False
    for idx, (sur, ry, full) in enumerate(ref_keys):
        s_norm = sur.replace("’", "'").replace("e´", "é").replace("é", "e")
        f_norm = first.replace("’", "'").replace("e´", "é").replace("é", "e")
        if ry == yr and (s_norm.lower() == f_norm.lower() or f_norm.lower() in s_norm.lower()):
            found = True
            ref_matched.add(idx)
            break
    if not found:
        unmatched_cites.append((auth, yr))

print("\nUnmatched in-text citations (check manually):")
for a, y in unmatched_cites:
    print(f"  {a} ({y})")

print("\nUncited references in bibliography (check manually):")
for idx, (sur, ry, full) in enumerate(ref_keys):
    if idx not in ref_matched:
        print(f"  [{idx+1}] {sur} ({ry}): {full[:100]}")
