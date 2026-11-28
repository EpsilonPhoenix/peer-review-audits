import json
import re
from pathlib import Path
import pymupdf

ws = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1136_bmj_2023_078378_f3ba1ce9a4")
paper_md = (ws / "parsed/paper.md").read_text()
doc = pymupdf.open(ws / "raw/paper.pdf")
full_pdf_text = "\n".join(f"--- PAGE {i+1} ---\n" + p.get_text("text") for i, p in enumerate(doc))

# 1. Verify TRIPOD 2015 item counts stated on p. 2:
# "TRIPOD 2015 comprises a checklist of 37 items, which includes 25 items to report in both
#  development and validation studies, and an additional six items for model development studies
#  and six items for validation studies."
print("TRIPOD 2015 check: 25 + 6 + 6 =", 25 + 6 + 6, "(reported 37)")

# 2. Verify Round 1 Delphi participant counts & continent sums (p. 5)
r1_invited = 292
r1_completed = 170
r1_partial = 8
r1_continents = {"Europe": 100, "South America": 2, "North America": 51, "Australasia": 4, "Asia": 13}
r1_undeclared = 7
print(f"R1 invited={r1_invited}, completed={r1_completed} (incl {r1_partial} partial)")
print(f"R1 continent sum = {sum(r1_continents.values())}, undeclared = {r1_undeclared}, sum + undeclared = {sum(r1_continents.values()) + r1_undeclared}")
print(f"R1 UK(52)+NL(23)=75 <= Europe(100); US(31)+Canada(20)=51 == North America(51)")
print(f"R1 response rate: 170/292 = {170/292:.4f}, complete only: 162/292 = {162/292:.4f}")

# 3. Verify Round 2 Delphi participant counts & continent sums (p. 5)
r2_invited = 395
r2_completed = 200
r2_partial = 15
r2_continents = {"Europe": 123, "South America": 3, "North America": 56, "Australasia": 7, "Asia": 10, "Africa": 1}
print(f"R2 invited={r2_invited}, completed={r2_completed} (incl {r2_partial} partial)")
print(f"R2 continent sum = {sum(r2_continents.values())}")
print(f"R2 UK(70)+NL(19)=89 <= Europe(123); US(37)+Canada(19)=56 == North America(56)")
print(f"R2 response rate: 200/395 = {200/395:.4f}")
print(f"R2 PPI item agreement: 69%. Possible integer counts out of <=200: ", end="")
possible_69 = [(k, n, k/n) for n in range(185, 201) for k in range(n+1) if round(100*k/n) == 69]
print(f"{len(possible_69)} pairs (e.g., 138/200 = 0.6900)")

# 4. Verify Round 1 and Round 2 candidate items
r1_items = [1, 1, 3, 37, 15, 5, 3]
r2_items = [1, 1, 4, 32, 11, 8, 2]
print(f"R1 candidate items sum = {sum(r1_items)} (reported 65)")
print(f"R2 candidate items sum = {sum(r2_items)} (reported 59)")
print(f"Consensus meeting highlighted items = 1 + 16 = {1+16} (reported 17)")

# 5. Verify Table 2 checklist items and section counts
t2 = json.load(open(ws / "parsed/tables/table_2.json"))
t3 = json.load(open(ws / "parsed/tables/table_3.json"))
checklist_rows = []
for row in t2["rows"] + t3["rows"]:
    if len(row) >= 4 and re.match(r"^\d+[a-z]?$", row[1].strip()):
        checklist_rows.append((row[1].strip(), row[2].strip(), row[3].replace("\n", " ").strip()))

print(f"Table 2 subitems count = {len(checklist_rows)} (reported 52)")
main_items = sorted(set(int(re.match(r"^(\d+)", r[0]).group(1)) for r in checklist_rows))
print(f"Table 2 main items = {len(main_items)} (reported 27), missing: {set(range(1,28)) - set(main_items)}")

# Verify fairness items cited in Discussion (p. 9):
# "background (item 3c), methods (items 5a, 7, 8a, 8b, 9c, 12f, 14), results (items 20b, 23a), and discussion (items 25, 26)"
fairness_cited = ["3c", "5a", "7", "8a", "8b", "9c", "12f", "14", "20b", "23a", "25", "26"]
item_map = {r[0]: r[2] for r in checklist_rows}
print("\nFairness items verification:")
for fi in fairness_cited:
    txt = item_map.get(fi, "MISSING")
    print(f"  {fi}: {txt[:110]}")

# Verify open science items cited in Discussion (p. 10):
# 18a funding, 18b COI, 18c protocol, 18d registration, 18e data sharing, 18f code sharing
print("\nOpen science items verification:")
for oi in ["18a", "18b", "18c", "18d", "18e", "18f"]:
    print(f"  {oi}: {item_map.get(oi, 'MISSING')}")

# Verify item 19 PPI
print(f"\nItem 19: {item_map.get('19', 'MISSING')}")

# 6. Verify Table 3 (TRIPOD+AI for Abstracts) count
t4 = json.load(open(ws / "parsed/tables/table_4.json"))
abs_items = [r[0].strip() for r in t4["rows"] if len(r) >= 2 and re.match(r"^\d+$", r[0].strip())]
print(f"\nTable 3 (Abstracts) items = {len(abs_items)} (reported 13): {abs_items}")

# 7. Verify Delphi panellists count on pp. 11-12
m_delphi = re.search(r"Full list of Delphi participants are as follows \(in alphabetical order of\s+first name\):(.*?)We thank Sophie Staniszewska", full_pdf_text, re.S)
if m_delphi:
    raw_names = m_delphi.group(1)
    # Remove page footer / headers
    raw_names = re.sub(r"--- PAGE \d+ ---.*?RESEARCH METHODS AND REPORTING\s*RESEARCH METHODS AND REPORTING", " ", raw_names, flags=re.S)
    raw_names = re.sub(r"the\s*bmj.*?BMJ: first published as", " ", raw_names, flags=re.S)
    raw_names = re.sub(r"\s+", " ", raw_names).strip()
    raw_names = raw_names.replace(", and ", ", ").rstrip(".")
    names = [n.strip() for n in raw_names.split(",") if n.strip()]
    print(f"\nNamed Delphi participants in acknowledgements: {len(names)}")

# 8. Verify Table 3 footnote citation vs References
print("\nTable 3 footnote:")
for row in t4["rows"]:
    if "2020" in row[0]:
        print(" ", row[0])

# 9. Verify Supplementary table references in text vs list at end
print("\nSupplementary table mentions in PDF:")
for m in re.finditer(r"supplementary table \d+", full_pdf_text, re.I):
    start = max(0, m.start() - 80)
    end = min(len(full_pdf_text), m.end() + 80)
    snippet = full_pdf_text[start:end].replace("\n", " ")
    print(" ", snippet)

# 10. Verify forensics flag flg_8c4d2dbfbbb6
print("\nForensics flag flg_8c4d2dbfbbb6 verification:")
for row in t2["rows"]:
    if row[1].strip() == "10":
        print("  Table 2 row with Item=10:", row)
