# Numbers hard-coded from Results, Step 2 (Delphi exercise first round, Table 1):
# 73 BCTs required further consideration; "four were removed, four were divided,
# and one BCT was added ... giving 70 BCTs."
# Electronic Supplementary Materials Table 2 shows each divided BCT split into two
# (e.g. Antecedents and consequences -> Consequences and Antecedents), so each
# division changes the count by +1 (1 becomes 2).
reconsidered = 73
removed = 4
divided = 4
offspring_per_division = 2
added = 1
stated_result = 70

net_from_divisions = divided * (offspring_per_division - 1)
expected_result = reconsidered - removed + net_from_divisions + added

print(f"net_from_divisions={net_from_divisions}")
print(f"expected_result={expected_result} (stated_result={stated_result})")
print(f"difference_expected_minus_stated={expected_result - stated_result}")
print(f"stated_result_matches_expected={expected_result == stated_result}")
# Downstream stated chain: Step 3 presents 70, removes 7 -> 63, plus 21 satisfactory -> 84;
# Step 4 adds 2 and removes 4 -> 82. Repeating with the expected 74:
print(f"step3_end_stated={70 - 7 + 21} step3_end_expected={expected_result - 7 + 21}")
print(f"step4_end_stated={84 + 2 - 4} step4_end_expected={(expected_result - 7 + 21) + 2 - 4}")
