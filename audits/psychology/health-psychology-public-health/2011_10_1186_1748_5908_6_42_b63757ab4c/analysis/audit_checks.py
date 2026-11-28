import json
import re
from pathlib import Path

root = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1186_1748_5908_6_42_b63757ab4c")
paper_md = (root / "parsed/paper.md").read_text()
refs_raw = json.loads((root / "parsed/references.json").read_text())[0]["raw_citation"]

# Parse individual references from raw_citation
# References are numbered 1. ... 49.
ref_matches = list(re.finditer(r'(?:^|\s)(\d{1,2})\.\s+', refs_raw))
refs = {}
for i, m in enumerate(ref_matches):
    num = int(m.group(1))
    # Only keep sequential 1..49
    if num == len(refs) + 1:
        start = m.end()
        refs[num] = start

ref_texts = {}
nums = sorted(refs.keys())
for idx, num in enumerate(nums):
    start = refs[num]
    end = refs[nums[idx + 1]] - len(f"{nums[idx+1]}. ") if idx + 1 < len(nums) else len(refs_raw)
    ref_texts[num] = refs_raw[start:end].strip()

print(f"Parsed {len(ref_texts)} references (max={max(ref_texts)})")

# 1. Check all citations in paper_md
print("\n=== CITATIONS IN TEXT ===")
lines = paper_md.splitlines()
cited_nums = set()
for lineno, line in enumerate(lines, 1):
    for m in re.finditer(r'\[(\d+(?:[-,]\d+)*)\]', line):
        cite_str = m.group(1)
        print(f"L{lineno}: [{cite_str}] -> {line.strip()}")
        for part in cite_str.split(','):
            if '-' in part:
                a, b = map(int, part.split('-'))
                cited_nums.update(range(a, b + 1))
            else:
                cited_nums.add(int(part))

print("\nCited numbers:", sorted(cited_nums))
print("Uncited references:", sorted(set(ref_texts.keys()) - cited_nums))
print("Missing references:", sorted(cited_nums - set(ref_texts.keys())))

# 2. Check all numbers and percentages in text
print("\n=== NUMBERS & PERCENTAGES ===")
for lineno, line in enumerate(lines, 1):
    if re.search(r'\b\d+(?:,\d+)*(?:\.\d+)?\s*%|\b(?:1,267|19|17|11|8|24|21|88|79|85|75|9|7|6|3|12)\b', line):
        print(f"L{lineno}: {line.strip()}")

# 3. Check arithmetic on counts and percentage possibilities
print("\n=== ARITHMETIC CHECKS ===")
print("8 + 11 =", 8 + 11, "(reported total frameworks: 19)")
framework_cites = [11, 12, 16] + list(range(27, 43))
print("Framework citation count [11,12,16,27-42]:", len(framework_cites))

# Check k/n for n=24, n=21, n=48, n=42, n=384, n=336, and n=19*16=304
for name, pct, ns in [
    ("Framework coding IRR (19 frameworks x 16 categories=304)", 88, [19, 304, 171, 133]),
    ("Tobacco initial IRR (24 components)", 88, [24, 48, 384]),
    ("NICE Obesity IRR (21 components)", 79, [21, 42, 336]),
    ("Tobacco DH Lead vs gold standard (24 components)", 85, [24, 48, 384]),
    ("Tobacco researcher vs gold standard (24 components)", 75, [24, 48, 384]),
]:
    print(f"\n{name}: reported {pct}%")
    for n in ns:
        matches = []
        for k in range(n + 1):
            val = 100.0 * k / n
            if round(val) == pct or int(val + 0.5) == pct:
                matches.append((k, round(val, 2)))
        print(f"  n={n}: exact integer matches -> {matches if matches else 'NONE'}")

# 4. Check Table 1, 2, 3 dimensions and consistency
print("\n=== TABLE CHECKS ===")
for tname in ["table_1.json", "table_2.json", "table_3.json"]:
    t = json.loads((root / "parsed/tables" / tname).read_text())
    print(f"{tname}: {len(t['headers'])} headers, {len(t['rows'])} rows")
    if tname == "table_1.json":
        interventions = []
        policies = []
        mode = "int"
        for r in t["rows"]:
            if r[0] == "Policies":
                mode = "pol"
                continue
            if mode == "int":
                interventions.append(r[0].replace("\n", " "))
            else:
                policies.append(r[0].replace("\n", " "))
        print("  Interventions:", len(interventions), interventions)
        print("  Policies:", len(policies), policies)
    elif tname == "table_2.json":
        print("  Headers:", [h.replace("\n", " ") for h in t["headers"]])
        for r in t["rows"]:
            checked = [t["headers"][i].replace("\n", " ") for i in range(1, len(r)) if r[i].strip()]
            print(f"  {r[0]}: {len(checked)} links -> {checked}")
    elif tname == "table_3.json":
        print("  Headers:", [h.replace("\n", " ") for h in t["headers"]])
        for r in t["rows"]:
            checked = [t["headers"][i].replace("\n", " ") for i in range(1, len(r)) if r[i].strip()]
            print(f"  {r[0].replace(chr(10), ' ')}: {len(checked)} links -> {checked}")
