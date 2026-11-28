import pymupdf
import re

PDF_PATH = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1007_s11135_017_0574_8_150cabe26f/raw/paper.pdf"
doc = pymupdf.open(PDF_PATH)

# Extract references properly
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
            if l["bbox"][0] < 62:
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

# Parse each ref's surname, year, page range
ref_info = []
for r in refs:
    sur = r.split(",")[0].strip()
    ym = re.findall(r'\((\d{4})\)', r)
    yr = ym[-1] if ym else None
    # page range like 185–187 or pp. 18–20
    pm = re.search(r'(?:pp\.\s*|,\s*)(\d+)[–\-](\d+)', r)
    prange = (int(pm.group(1)), int(pm.group(2))) if pm else None
    ref_info.append((sur, yr, prange, r))

body = "\n".join(doc[i].get_text("text") for i in range(12))
# Find all page citations including "(2017: p. 4)" or "Author (YEAR: p. X)"
matches = re.finditer(r'([A-Z][A-Za-z\u00C0-\u024F\'\-]+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\u00C0-\u024F\'\-]+|\s+et\s+al\.?)?)?\s*\(?((?:19|20)\d{2}):\s*pp?\.\s*(\d+)(?:[–\-](\d+))?\)?', body)
print("=== CHECKING ALL IN-TEXT PAGE CITATIONS AGAINST BIBLIOGRAPHY PAGE RANGES ===")
for m in matches:
    auth, yr, p1, p2 = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)) if m.group(4) else int(m.group(3))
    ctx = body[max(0, m.start()-40):min(len(body), m.end()+20)].replace("\n", " ")
    if not auth:
        print(f"  [NO AUTH CAPTURED] {yr}: p.{p1}-{p2} | ctx: {ctx}")
        continue
    first = auth.split()[0].replace("’", "'")
    if first == "Ness":
        first = "Fusch"
    found = [ri for ri in ref_info if ri[1] == yr and first.lower() in ri[0].lower().replace("’", "'")]
    if not found:
        print(f"  [NO REF] {auth} ({yr}) p.{p1}-{p2}")
    else:
        sur, ryr, pr, full = found[0]
        if pr is None:
            print(f"  [BOOK/ART#] {auth} ({yr}) p.{p1}-{p2} -> ref has no range: {full}")
        elif pr[0] <= p1 <= pr[1] and pr[0] <= p2 <= pr[1]:
            print(f"  [OK] {auth} ({yr}) p.{p1}-{p2} in [{pr[0]}-{pr[1]}]")
        else:
            print(f"  [OUT OF RANGE!] {auth} ({yr}) p.{p1}-{p2} NOT in [{pr[0]}-{pr[1]}] -> {full}")
