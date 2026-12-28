# Results para 1: 12 survey + 9 qualitative + 4 cohort; Table 2: 12 survey + 9 qualitative + 5 cohort
results_total = 12 + 9 + 4
table2_total = 12 + 9 + 5
print(f"Results sum: 12 + 9 + 4 = {results_total} (vs. 26 included studies)")
print(f"Table 2 sum: 12 + 9 + 5 = {table2_total} (Sweden 32,47; US 45,46,50)")
assert results_total == 25 and table2_total == 26
print("CONFIRMED: Results prose omits 1 cohort study (4 vs. 5 in Table 2).")
