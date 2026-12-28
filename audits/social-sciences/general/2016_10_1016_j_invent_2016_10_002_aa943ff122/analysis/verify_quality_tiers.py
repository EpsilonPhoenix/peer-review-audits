# Standalone verification of Johnson et al. (2016), Internet Interventions
# Source: Section 2.1, Section 2.4, Section 3, and Table 1 (19 unique studies)
ratings = [
    ("Ahtinen et al. (2013)", 6.5),
    ("Allam et al. (2015)", 15.0),
    ("Boendermaker et al. (2015)", 13.0),
    ("Cafazzo et al. (2012)", 8.5),
    ("Chen and Pu (2014)", 10.5),
    ("Dennis and O'Toole (2014)", 10.5),
    ("Hall et al. (2013)", 10.0),
    ("Hamari and Koivisto (2015)", 10.5),
    ("Jones et al. (2014a)", 13.5),
    ("Jones et al. (2014b)", 13.5),
    ("Kadomura et al. (2014)", 12.0),
    ("Kuramoto et al. (2013)", 7.0),
    ("Ludden et al. (2014)", 7.0),
    ("Maher et al. (2015)", 12.0),
    ("Reynolds et al. (2013)", 6.5),
    ("Riva et al. (2014)", 14.0),
    ("Spillers and Asimakopoulos (2014)", 7.0),
    ("Thorsteinsen et al. (2014)", 8.5),
    ("Zuckerman and Gal-Oz (2014)", 11.0),
]
vals = [r for _, r in ratings]
n = len(vals)
mean_v = sum(vals) / n
med_v = sorted(vals)[n // 2]
print(f"n = {n}, mean = {mean_v:.3f} (claimed 10.3), median = {med_v:.1f} (claimed 10.5)")

# Section 2.4 stated cutoffs: <=8, (8, 12], >12
w24 = sum(r <= 8 for r in vals)
m24 = sum(8 < r <= 12 for r in vals)
s24 = sum(r > 12 for r in vals)
print(f"Sec 2.4 cutoffs (<=8, (8,12], >12): weak={w24} ({w24/n*100:.1f}%), mod={m24} ({m24/n*100:.1f}%), strong={s24} ({s24/n*100:.1f}%)")

# Section 3 actual split (median/mode 10.5): <10.5, ==10.5, >10.5
w3 = sum(r < 10.5 for r in vals)
m3 = sum(r == 10.5 for r in vals)
s3 = sum(r > 10.5 for r in vals)
print(f"Sec 3 median split (<10.5, =10.5, >10.5): weak={w3} ({w3/n*100:.1f}%), mod={m3} ({m3/n*100:.1f}%), strong={s3} ({s3/n*100:.1f}%)")
print(f"Paper Sec 3 reports: weak=8 (42%), mod=3 (16%), strong=8 (42%)")

# Section 2.1 database search counts vs Section 3 total
db_counts = [33, 10, 81, 36, 44, 108, 12, 39]
print(f"\nSec 2.1 electronic DB sum: {sum(db_counts)} + 3 manual = {sum(db_counts)+3} (Sec 3 claims: 365)")
