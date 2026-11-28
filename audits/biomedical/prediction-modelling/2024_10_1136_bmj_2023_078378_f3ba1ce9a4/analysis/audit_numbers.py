import json
import re
from pathlib import Path

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1136_bmj_2023_078378_f3ba1ce9a4")

with open(WS / "parsed/tables/table_2.json") as f:
    t2 = json.load(f)
with open(WS / "parsed/tables/table_3.json") as f:
    t3 = json.load(f)
with open(WS / "parsed/tables/table_4.json") as f:
    t4 = json.load(f)
with open(WS / "parsed/tables/table_5.json") as f:
    t5 = json.load(f)
with open(WS / "parsed/tables/table_1.json") as f:
    t1 = json.load(f)
with open(WS / "meta.json") as f:
    meta = json.load(f)
with open(WS / "parsed/paper.md") as f:
    paper_md = f.read()

print("=== 1. TABLE 2 (table_2 + table_3) CHECKLIST ITEMS ===")
items = []
for t in [t2, t3]:
    for row in t["rows"]:
        item_code = row[1].strip()
        de = row[2].strip()
        text = row[3].strip().replace("\n", " ")
        if item_code and item_code != "Item":
            items.append((item_code, de, text))

print(f"Total rows/subitems in Table 2: {len(items)}")
main_nums = sorted(set(int(re.match(r"(\d+)", x[0]).group(1)) for x in items))
print(f"Unique main item numbers ({len(main_nums)}): {main_nums}")
print("All item codes:", [x[0] for x in items])

# Count by D, E, D;E
from collections import Counter
de_counts = Counter(x[1] for x in items)
print("D / E / D;E counts:", dict(de_counts))

# Count by section
print("\nItems per main number:")
by_num = {}
for code, de, txt in items:
    n = int(re.match(r"(\d+)", code).group(1))
    by_num.setdefault(n, []).append(code)
for n in main_nums:
    print(f"  {n}: {by_num[n]} (count={len(by_num[n])})")

print("\n=== 2. CHECK FAIRNESS ITEMS CITED IN DISCUSSION ===")
cited_fairness = ["3c", "5a", "7", "8a", "8b", "9c", "12f", "14", "20b", "23a", "25", "26"]
item_dict = {code: (de, txt) for code, de, txt in items}
for c in cited_fairness:
    exists = c in item_dict
    print(f"  {c}: exists={exists} | {item_dict.get(c, ('', ''))[1][:100]}")

print("\n=== 3. CHECK CANDIDATE ITEM SUMS (ROUND 1 & ROUND 2) ===")
r1_cand = {"title": 1, "abstract": 1, "introduction": 3, "methods": 37, "results": 15, "discussion": 5, "other": 3}
print(f"Round 1 candidate items sum: {sum(r1_cand.values())} (reported: 65)")
r2_cand = {"title": 1, "abstract": 1, "introduction": 4, "methods": 32, "results": 11, "discussion": 8, "other": 2}
print(f"Round 2 candidate items sum: {sum(r2_cand.values())} (reported: 59)")
cm_cand = {"title": 1, "abstract": 1, "introduction": 4, "methods": 32, "results": 11, "discussion": 8, "other": 2}
print(f"Consensus meeting draft items sum: {sum(cm_cand.values())} (reported: 59)")

print("\n=== 4. CHECK TRIPOD 2015 ITEM SUM ===")
print(f"TRIPOD 2015: 25 (both) + 6 (dev) + 6 (val) = {25+6+6} (reported: 37)")

print("\n=== 5. CHECK DELPHI ROUND 1 & 2 PARTICIPANT COUNTS ===")
r1_continents = {"Europe": 100, "South America": 2, "North America": 51, "Australasia": 4, "Asia": 13}
r1_undeclared = 7
print(f"Round 1 completed: 170 (of 292 invited, rate={170/292:.4%})")
print(f"Round 1 continents sum: {sum(r1_continents.values())}")
print(f"Round 1 continents + undeclared (7): {sum(r1_continents.values()) + r1_undeclared}")
print(f"Round 1 top countries: UK(52)+US(31)+NL(23)+CA(20) = {52+31+23+20}, US+CA={31+20} vs NA={r1_continents['North America']}")
print(f"Round 1 Europe remaining after UK+NL: {100 - 52 - 23} across remaining European countries")

r2_continents = {"Europe": 123, "South America": 3, "North America": 56, "Australasia": 7, "Asia": 10, "Africa": 1}
print(f"Round 2 completed: 200 (of 395 invited, rate={200/395:.4%})")
print(f"Round 2 continents sum: {sum(r2_continents.values())}")
print(f"Round 2 top countries: UK(70)+US(37)+NL(19)+CA(19) = {70+37+19+19}, US+CA={37+19} vs NA={r2_continents['North America']}")

# Check 69% agreement for PPI item in Round 2 (N=200 or N=185..200)
print("\n=== 6. CHECK 69% AGREEMENT FEASIBILITY IN ROUND 2 ===")
for n in range(185, 201):
    for k in range(n + 1):
        if round(100 * k / n) == 69:
            print(f"  N={n}: k={k} -> {100*k/n:.2f}%")
            break

print("\n=== 7. CHECK AUTHORS VS WORKING GROUP VS CONSENSUS ATTENDEES ===")
print(f"Total authors in meta.json: {len(meta['authors'])}")
# Extract working group list from paper.md
wg_match = re.search(r"TRIPOD\+AI\s+working\s+group/consensus\s+meeting\s+participants:(.*?)The last seven participants in\s+this list did not attend", paper_md, re.S)
if wg_match:
    wg_text = wg_match.group(1).strip().replace("\n", " ")
    # Split by "), " or "), and "
    entries = re.split(r"\),\s*(?:and\s+)?", wg_text)
    print(f"Working group entries count: {len(entries)}")
    for i, e in enumerate(entries, 1):
        name = e.split("(")[0].strip()
        print(f"  {i:2d}. {name}")
    print(f"Total listed: {len(entries)}; minus last 7 = {len(entries) - 7}")
    print("Last 7 listed:")
    for e in entries[-7:]:
        print("   -", e.split("(")[0].strip())

print("\n=== 8. CHECK DELPHI PANEL ACKNOWLEDGMENT LIST ===")
dp_match = re.search(r"Full list of Delphi participants are as follows \(in alphabetical order of\s+first name\):(.*?)We thank Sophie Staniszewska", paper_md, re.S)
if dp_match:
    dp_text = re.sub(r"the\s*bmj.*?RESEARCH METHODS AND REPORTING\s*RESEARCH METHODS AND REPORTING", " ", dp_match.group(1), flags=re.S)
    dp_text = re.sub(r"\s+", " ", dp_text).strip().rstrip(".")
    dp_text = re.sub(r",?\s+and\s+", ", ", dp_text)
    names = [x.strip() for x in dp_text.split(",") if x.strip()]
    print(f"Named Delphi participants in acknowledgments: {len(names)}")
    # Check duplicates
    dups = [k for k, v in Counter(names).items() if v > 1]
    print(f"Exact duplicates in Delphi list: {dups}")

print("\n=== 9. CHECK TABLE 3 (ABSTRACTS) & TABLE 1 & TABLE 4 ===")
t4_items = [r[0].strip() for r in t4["rows"] if r[0].strip().isdigit()]
print(f"Table 3 (Abstracts) item count: {len(t4_items)} -> {t4_items}")
t1_rows = [r[0].strip() for r in t1["rows"][1:] if r[0].strip() and not r[0].startswith("STARD=")]
print(f"Table 1 guidelines count: {len(t1_rows)} -> {t1_rows}")
t5_stakeholders = [r[0].strip().replace("\n", " ") for r in t5["rows"][1:] if r[0].strip() and not r[0].startswith("TRIPOD=")]
print(f"Table 4 stakeholders count: {len(t5_stakeholders)} -> {t5_stakeholders}")
