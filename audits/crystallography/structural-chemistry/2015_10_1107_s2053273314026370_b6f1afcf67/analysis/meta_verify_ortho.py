#!/usr/bin/env python3
"""Fix permute_symbol and check exact orthorhombic P orientation count and Fig 6 Friedel pairs."""
import itertools
import numpy as np

def permute_symbol(sym_tuple, perm):
    axes = ['a', 'b', 'c']
    # new axis i is old axis perm[i]
    # so old axis name axes[perm[i]] becomes new axis name axes[i]
    old_to_new = {axes[perm[i]]: axes[i] for i in range(3)}
    out = []
    for i in range(3):
        old_s = sym_tuple[perm[i]]
        new_s = "".join(old_to_new.get(ch, ch) for ch in old_s)
        out.append(new_s)
    return tuple(out)

ortho_P = [
    # 222 (4): Nos. 16-19
    ("16 P222", ("2", "2", "2")),
    ("17 P2221", ("2", "2", "21")),
    ("18 P21212", ("21", "21", "2")),
    ("19 P212121", ("21", "21", "21")),
    # mm2 (10): Nos. 25-34
    ("25 Pmm2", ("m", "m", "2")),
    ("26 Pmc21", ("m", "c", "21")),
    ("27 Pcc2", ("c", "c", "2")),
    ("28 Pma2", ("m", "a", "2")),
    ("29 Pca21", ("c", "a", "21")),
    ("30 Pnc2", ("n", "c", "2")),
    ("31 Pmn21", ("m", "n", "21")),
    ("32 Pba2", ("b", "a", "2")),
    ("33 Pna21", ("n", "a", "21")),
    ("34 Pnn2", ("n", "n", "2")),
    # mmm (16): Nos. 47-62
    ("47 Pmmm", ("m", "m", "m")),
    ("48 Pnnn", ("n", "n", "n")),
    ("49 Pccm", ("c", "c", "m")),
    ("50 Pban", ("b", "a", "n")),
    ("51 Pmma", ("m", "m", "a")),
    ("52 Pnna", ("n", "n", "a")),
    ("53 Pmna", ("m", "n", "a")),
    ("54 Pcca", ("c", "c", "a")),
    ("55 Pbam", ("b", "a", "m")),
    ("56 Pccn", ("c", "c", "n")),
    ("57 Pbcm", ("b", "c", "m")),
    ("58 Pnnm", ("n", "n", "m")),
    ("59 Pmmn", ("m", "m", "n")),
    ("60 Pbcn", ("b", "c", "n")),
    ("61 Pbca", ("b", "c", "a")),
    ("62 Pnma", ("n", "m", "a")),
]

total = 0
sohncke = 0
for name, tup in ortho_P:
    orients = set(permute_symbol(tup, p) for p in itertools.permutations([0, 1, 2]))
    total += len(orients)
    if name.split()[0] in {"16", "17", "18", "19"}:
        sohncke += len(orients)
    print(f"  {name:12s}: {len(orients)} -> {sorted(''.join(o) for o in orients)}")
print(f"\nTotal orthorhombic P space groups: {len(ortho_P)}")
print(f"Total Sohncke orientations: {sohncke} (paper says 8)")
print(f"Total orthorhombic P orientations: {total} (paper says 120)")
