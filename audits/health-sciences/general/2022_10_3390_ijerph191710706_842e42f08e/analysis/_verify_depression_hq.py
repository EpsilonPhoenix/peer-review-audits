# Section 3.7 names five high-quality depression studies [44,47,57,63,64],
# then gives the lowest value as 4% [45] and the highest as 77% [65].
listed_five = {44, 47, 57, 63, 64}
extreme_refs = {45, 65}
print("listed five studies:", sorted(listed_five))
print("references given for the two extremes:", sorted(extreme_refs))
print("extreme references outside the listed five:", sorted(extreme_refs - listed_five))
# Table A2, Jones-Rincon et al. [65]: major depression 65.8% in the anxiety group, 11.2% in the no-anxiety group.
anxiety_group = 65.8
no_anxiety_group = 11.2
print(f"65.8 + 11.2 = {anxiety_group + no_anxiety_group:.1f} (reported highest value: 77%)")
print(f"largest subgroup rate: {max(anxiety_group, no_anxiety_group):.1f}%")
print(f"77% exceeds the largest subgroup rate (any overall weighted average must lie between 11.2% and 65.8%): {77.0 > max(anxiety_group, no_anxiety_group)}")
# Proctor et al. [45] Table A2 row does report 4% clinical depression (10 of 256):
print(f"Proctor [45] clinical depression 10/256 = {round(100 * 10 / 256):.0f}% (the reported 4% low extreme), but study 45 is not in the listed five")
