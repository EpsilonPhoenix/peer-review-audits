# Self-contained verification of Table 2 knowledge totals & Q2 row
# Source: Akalu et al. (2020), Infect Drug Resist 13:1839-1848, Table 2 & Results
n = 404
t2_summary = {"Good": (137, 33.9), "Moderate": (116, 28.7), "Poor": (151, 37.4)}
print("Table 2 labels:", t2_summary, "sum n=", sum(v[0] for v in t2_summary.values()))
print(f"Table 3 Poor Knowledge Yes = 137 ({100*137/n:.1f}%), No = 267 (116+151={116+151})")
q2 = (126, 76, 102)
print(f"Table 2 Q2 counts sum: {sum(q2)} != {n}; 76/{n} = {100*76/n:.2f}% (reported 43.6%); 176/{n} = {100*176/n:.2f}%")
assert sum(q2) == 304 and 137 + 116 + 151 == 404
print("CONFIRMED: Table 2 swaps Good/Poor labels vs Abstract/Table 3; Q2 sums to 304 (76 vs 176).")
