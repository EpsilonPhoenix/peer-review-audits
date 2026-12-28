# Hosmer-Lemeshow: Results says 15/78 (21%); Table 4 says 16 (21%) incl. 1 Grønnesby-Borgan
print(f"15/78 = {15/78*100:.2f}% (rounds to {round(15/78*100)}%)")
print(f"16/78 = {16/78*100:.2f}% (rounds to {round(16/78*100)}%)")
# Multiple imputation: Results says 7 studies; Table 3 validation cols show 2 + 7 = 9
mi_t3 = 2 + 7
print(f"Table 3 multiple imputation (validation): 2 + 7 = {mi_t3} ({mi_t3/78*100:.2f}%)")
# Simplified scoring systems: Abstract says 57%; Results says 62/120 (52%)
print(f"62/120 = {62/120*100:.2f}% (rounds to {round(62/120*100)}%)")
# Validation in title: Results says 21/78 (27%); Discussion says 24%
print(f"21/78 = {21/78*100:.2f}% (rounds to {round(21/78*100)}%)")
assert round(15/78*100) == 19 and round(16/78*100) == 21 and mi_t3 == 9
print("CONFIRMED: Multiple Results/Abstract/Discussion vs Table discrepancies verified.")
