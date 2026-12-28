# Self-contained verification of Table 1 vs prose in Impact on Clinical Outcomes & Costs
# Source: Whitehead & Seaton (2016), JMIR 18(5):e135, Table 1 & Results
table1_rows = [
    ("DM type 1", 2, 0, 2),
    ("DM type 2", 2, 1, 3),
    ("CVD",       0, 1, 1),
    ("Lung",      2, 1, 3),
]
sig_sum = sum(r[1] for r in table1_rows)
nosig_sum = sum(r[2] for r in table1_rows)
total_sum = sum(r[3] for r in table1_rows)
prose_nosig_stated = 2
prose_nosig_cited = [24, 28, 29]
print(f"Table 1 totals: sig={sig_sum}, no_sig={nosig_sum}, total={total_sum}")
print(f"Prose says: sig=6, no_sig={prose_nosig_stated} (sum={6+prose_nosig_stated}), but cites {len(prose_nosig_cited)} refs {prose_nosig_cited}")
assert sig_sum == 6 and nosig_sum == 3 and total_sum == 9
assert prose_nosig_stated != nosig_sum and len(prose_nosig_cited) == nosig_sum
msg_cost, n = 290.93, 36
hours, rate = 72, 28.85
print(f"Cost checks: {msg_cost}/{n}={msg_cost/n:.2f} (reported 8.08); {hours}*{rate}={hours*rate:.2f} (reported 2077.20)")
print("CONFIRMED: Prose says '2 studies [24,28,29]' instead of 3 (Table 1 reports 3; 6+2=8 != 9).")
