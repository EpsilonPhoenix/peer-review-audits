# Verify EHRA 2025 Abstract vs Results reporting percentages
af_items_ge_85 = (16, 29)
ep_items_ge_85 = (13, 29)
af_methods_ge_85 = (8, 13)
af_trial_reg = (2, 31)
ep_poor = (1, 6)

print(f"AF items >=85% reporting: {af_items_ge_85[0]}/{af_items_ge_85[1]} = {100*af_items_ge_85[0]/af_items_ge_85[1]:.2f}% (reported 55%)")
print(f"EP lab items >=85% reporting: {ep_items_ge_85[0]}/{ep_items_ge_85[1]} = {100*ep_items_ge_85[0]/ep_items_ge_85[1]:.2f}% (reported 45%)")
print(f"AF Methods items >=85%: {af_methods_ge_85[0]}/{af_methods_ge_85[1]} = {100*af_methods_ge_85[0]/af_methods_ge_85[1]:.2f}% (reported 61.5%)")
print(f"AF trial registration: {af_trial_reg[0]}/{af_trial_reg[1]} = {100*af_trial_reg[0]/af_trial_reg[1]:.2f}% (reported 6%)")
print(f"EP lab poorly reported: {ep_poor[0]}/{ep_poor[1]} = {100*ep_poor[0]/ep_poor[1]:.2f}% (reported 17%)")

abstract_cap_pct = 55.0
results_item_rate_pct = 85.0
assert results_item_rate_pct > abstract_cap_pct
print(f"CONTRADICTION: Abstract says no item exceeded {abstract_cap_pct:.0f}% of papers, but Results report 16/29 AF items (55%) and 13/29 EP lab items (45%) were reported by >={results_item_rate_pct:.0f}% of papers.")
