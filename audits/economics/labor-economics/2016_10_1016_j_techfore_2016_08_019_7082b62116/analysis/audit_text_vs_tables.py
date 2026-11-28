import json
import os
import re

BASE = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1016_j_techfore_2016_08_019_7082b62116"

# 1. Load all 702 occupations
entries = []
for i in range(4, 21):
    with open(f"{BASE}/parsed/tables/table_{i}.json") as f:
        t = json.load(f)
    for r_idx, r in enumerate(t["rows"]):
        if r_idx == 0 and r[0] == "Rank":
            continue
        rank_s, prob_lbl, soc, occ = r
        rank_s = rank_s.strip()
        if rank_s == "":
            if entries:
                entries[-1]["occ"] += " " + occ.strip()
            continue
        m = re.match(r"^(\d+)\.$", rank_s)
        if not m:
            continue
        parts = prob_lbl.strip().split()
        entries.append({
            "rank": int(m.group(1)),
            "prob": float(parts[0]),
            "label": int(parts[1]) if len(parts) > 1 else None,
            "soc": soc.strip(),
            "occ": occ.strip(),
        })

# 2. Check specific occupations discussed in text
keywords = [
    "dishwasher", "public relation", "chief executive", "actor", "mathematician",
    "paralegal", "lawyer", "cashier", "counter and rental", "telemarketer",
    "installation, maintenance", "waiter", "plumber", "surgeon", "economist",
    "judge", "judicial law clerk", "accountant"
]
print("=== Specific Occupations Mentioned in Text ===")
for kw in keywords:
    matches = [e for e in entries if kw in e["occ"].lower()]
    print(f"Keyword '{kw}':")
    for m in matches:
        print(f"  Rank {m['rank']:3d}: prob={m['prob']}, lbl={m['label']}, {m['soc']} {m['occ']}")

# 3. Check all numbered equations in paper.md
with open(f"{BASE}/parsed/paper.md", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

print("\n=== Equation Numbers in Main Text ===")
for idx, l in enumerate(lines[:2011], 1):
    if re.match(r"^\(\d+\)$", l.strip()):
        ctx = " | ".join(x.replace("\x00","").replace("\x01","").strip() for x in lines[max(0,idx-3):min(2011,idx+6)])
        print(f"L{idx}: {ctx}")

# 4. Check all percentage or numeric claims in Sections 1-3 (lines 50..880)
print("\n=== Searching for Figure 1 in paper.md ===")
for idx, l in enumerate(lines[:2011], 1):
    if "figure 1" in l.lower() or "fig. 1" in l.lower():
        print(f"L{idx}: {l}")

# 5. Check distribution of SOC major groups (first 2 digits) vs low/med/high
from collections import defaultdict
grp = defaultdict(lambda: [0, 0, 0])
for e in entries:
    major = e["soc"][:2]
    if e["prob"] < 0.3:
        grp[major][0] += 1
    elif e["prob"] <= 0.7:
        grp[major][1] += 1
    else:
        grp[major][2] += 1
print("\n=== SOC 2-digit Major Groups (Low / Med / High counts) ===")
for k in sorted(grp):
    l, m, h = grp[k]
    print(f"  SOC {k}: total={l+m+h:3d} | Low={l:3d}, Med={m:3d}, High={h:3d}")
