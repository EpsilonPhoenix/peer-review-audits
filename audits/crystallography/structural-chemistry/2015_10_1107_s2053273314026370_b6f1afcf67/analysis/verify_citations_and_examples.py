"""Check citation cross-references, Flack z-score, and stoichiometry in Sheldrick (2015)."""
import json
import re
from pathlib import Path

root = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1107_s2053273314026370_b6f1afcf67")
paper_md = (root / "parsed/paper.md").read_text()
refs = json.loads((root / "parsed/references.json").read_text())

# Split merged ref_9 in parsed/references.json to see all 22 actual references in PDF
# (In PDF page 6 there are 22 references; pymupdf merged Langs, Muller, Oszlanyi into ref_9)
pdf_refs = [
    ("Barkley", 2011),
    ("Buerger", 1959),
    ("Burla", 2000),
    ("Burla", 2013),
    ("Caliandro", 2005),
    ("Clegg", 1980),
    ("Flack", 1983),
    ("Giacovazzo", 2014),
    ("Langs", 2011),
    ("ller", 2006),       # Müller
    ("Oszl", 2004),       # Oszlányi
    ("Palatinus", 2013),
    ("Palatinus", 2008),
    ("Parsons", 2013),
    ("Sheldrick", 1997),
    ("Sheldrick", 2008),
    ("Sheldrick", 2015),
    ("Sheldrick", 1995),  # Sheldrick & Gould
    ("Sheldrick", 2001),
    ("Shiono", 1992),
    ("Spek", 2009),
    ("Walker", 1999),
]

missing_in_text = []
for author_frag, year in pdf_refs:
    pattern = rf"{author_frag}.{{0,40}}{year}"
    if not re.search(pattern, paper_md, re.DOTALL):
        missing_in_text.append((author_frag, year))

print(f"Total PDF references: {len(pdf_refs)}")
print(f"References not cited in main text: {missing_in_text}")

# Check Barkley et al. Flack parameter z-score vs 0.5 and 0.0
flack_val, flack_su = 0.46, 0.11
print(f"\nBarkley et al. SHELXL Flack = {flack_val}({int(flack_su*100)}):")
print(f"  Distance from 0.5: {abs(flack_val - 0.5) / flack_su:.2f} sigma (consistent with 0.5)")
print(f"  Distance from 0.0: {abs(flack_val - 0.0) / flack_su:.2f} sigma")

# Check Example 4 (Fig 6) stoichiometry comparison
# P-6m2: Ca3 Mn O17 S2 -> 3 Ca + 1 Mn + 17 O + 2 S = 23 atoms (4 metals)
# P63/mmc: Ca4 O17 S2  -> 4 Ca + 0 Mn + 17 O + 2 S = 23 atoms (4 metals)
# Atomic numbers: Ca = 20, Mn = 25, O = 8, S = 16
z_true = 3*20 + 1*25 + 17*8 + 2*16
z_mis = 4*20 + 17*8 + 2*16
print(f"\nExample 4 (Fig 6) total electrons per formula unit:")
print(f"  Ca3 Mn O17 S2 (P-6m2):   {z_true} e-")
print(f"  Ca4 O17 S2    (P63/mmc): {z_mis} e- (diff = {z_true - z_mis} e- = Z(Mn)-Z(Ca) = 25-20 = 5)")

# Check Example 2 (Fig 4) axis transformation determinant
# a' = c, b' = a, c' = b -> P = [[0,0,1],[1,0,0],[0,1,0]] (rows or cols)
import numpy as np
P = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
print(f"\nExample 2 (Fig 4) cell reorientation (a'=c, b'=a, c'=b) det = {round(np.linalg.det(P))} (right-handed? {round(np.linalg.det(P)) == 1})")
