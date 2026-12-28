# Verify CHART statement reported counts and percentages
# 1. Delphi candidate checklist items (Methods vs Modified delphi consensus survey)
initial_items = 120
added_in_delphi = 28
expected_total = initial_items + added_in_delphi
reported_total = 140
print(f"Candidate items: {initial_items} + {added_in_delphi} = {expected_total} vs reported {reported_total} (diff = {reported_total - expected_total})")

# 2. Delphi response rate
invited, participated = 1043, 531
print(f"Delphi response rate: {participated}/{invited} = {participated/invited*100:.2f}% (reported 50.9%)")

# 3. Table 2 subitem counts (items 1..12)
table2_counts = {1:2, 2:2, 3:2, 4:3, 5:5, 6:4, 7:5, 8:1, 9:2, 10:3, 11:3, 12:7}
print(f"Table 2 subitems sum: {sum(table2_counts.values())} (reported 39)")

# 4. Table 3 abstract checklist rows vs reported '9 abstract checklist items'
table3_parent_items = [2, 3, 4, 5, 6, 7, 8, 9, 10]
table3_rows = 16
print(f"Table 3 parent items: {len(table3_parent_items)}, subitem rows: {table3_rows} (text says '9 abstract checklist items')")
