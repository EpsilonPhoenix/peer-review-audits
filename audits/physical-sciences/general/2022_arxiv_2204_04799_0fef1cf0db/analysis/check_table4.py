# Table 4 (multi-layer search table as printed): headers i_g, j_g
# Rows hardcoded from the paper's Table 4.
rows = [(5,5,65.55),(3,4,65.76),(4,5,66.59),(5,6,66.12),(3,5,67.12),(4,6,66.41),(5,7,64.53),(1,12,67.09)]
best = max(rows, key=lambda r: r[2])
second = sorted(rows, key=lambda r: r[2], reverse=True)[1]
print(f"best_row_by_table_header_i_g_j_g={best}")
print(f"second_row={second}")
print(f"best_minus_second={best[2]-second[2]:.2f}")
print(f"claimed_G_best_1_2_in_rows={(1,2) in [(r[0],r[1]) for r in rows]}")
print(f"best_equals_3_5={(best[0],best[1])==(3,5)}")
print(f"all_layers_1_12_in_rows={(1,12) in [(r[0],r[1]) for r in rows]}")
# Appendix text: E-prompt best is stated as iep=3,jep=5 and iep=1,jep=12 comparable;
# G-prompt best is stated as igp=1,jgp=2 and all-layers negative for G.
print("text_E_best=(3,5) text_G_best=(1,2)")
