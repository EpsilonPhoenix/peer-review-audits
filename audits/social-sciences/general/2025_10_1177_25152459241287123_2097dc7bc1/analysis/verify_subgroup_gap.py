# PsycTests subgroup totals reported in the paper
# (Results: Influence of measure revision and translation; Figure 3 total).
total = 67512
original = 38774
revised_translated = 19633

subgroup_sum = original + revised_translated
missing = total - subgroup_sum

print(f"original + revised/translated = {original} + {revised_translated} = {subgroup_sum}")
print(f"reported PsycTests total = {total}")
print(f"unaccounted = {total} - {subgroup_sum} = {missing}")
print(f"unaccounted share = {missing}/{total} = {missing/total:.4f} ({missing/total*100:.1f}%)")
print(f"accounted share = {subgroup_sum/total*100:.1f}%")
