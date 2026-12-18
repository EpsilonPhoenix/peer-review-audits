# Standalone check of Table 3 in the NSW job-training illustration.
# Numbers hardcoded from Table 3 (evaluation bias; true value is 0).
# Each cell: sample, specification, DR estimate, DR SE,
# standardized (Hajek) IPW estimate, standardized IPW SE, plain IPW estimate.
cells = [
    ("Lalonde", "Lin", -871, 396, -1022, 398, -1108),
    ("DW sample", "Lin", 253, 451, 155, 452, 188),
    ("Early RA", "Lin", -434, 605, -515, 607, -516),
    ("Lalonde", "DW", -626, 496, -564, 487, -732),
    ("DW sample", "DW", 408, 691, 481, 672, -34),
    ("Early RA", "DW", -246, 724, -223, 718, -495),
    ("Lalonde", "ADW", -597, 491, -558, 485, -685),
    ("DW sample", "ADW", 514, 663, 502, 653, 97),
    ("Early RA", "ADW", -148, 701, -165, 700, -337),
]

se_smaller = sum(1 for c in cells if c[3] < c[5])
bias_smaller = sum(1 for c in cells if abs(c[2]) < abs(c[4]))
both = sum(1 for c in cells if c[3] < c[5] and abs(c[2]) < abs(c[4]))
neither = sum(1 for c in cells if not (c[3] < c[5]) and not (abs(c[2]) < abs(c[4])))
dw_se_larger = [c for c in cells if c[1] in ("DW", "ADW") and c[3] > c[5]]
dw_sample = [c for c in cells if c[0] == "DW sample"]
dw_sample_bias_larger_than_plain = sum(1 for c in dw_sample if abs(c[2]) > abs(c[6]))

print(f"Generic DR standard error smaller than standardized IPW: {se_smaller}/9 cells")
print(f"Generic DR |evaluation bias| smaller than standardized IPW: {bias_smaller}/9 cells")
print(f"Generic DR better on both bias and standard error: {both}/9 cells")
print(f"Generic DR better on neither: {neither}/9 cells")
print(f"DW/ADW specification cells where DR SE is larger than standardized IPW: {len(dw_se_larger)}/6")
print(f"DW sample cells where DR |bias| exceeds plain IPW |bias|: {dw_sample_bias_larger_than_plain}/3")
for c in dw_sample:
    print(f"  DW sample {c[1]}: DR={c[2]} (SE {c[3]}) vs plain IPW={c[6]}, standardized IPW={c[4]} (SE {c[5]})")
