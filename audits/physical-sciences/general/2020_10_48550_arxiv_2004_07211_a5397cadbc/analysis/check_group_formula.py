# Standalone check of Appendix B group-index formula (no file reads).
# Paper values hardcoded: R = 3; groups i in {1,...,2R} = {1,...,6};
# round r in {1,2,3}; first-digit group = [r/2], second-digit group = [r/2]+1,
# where [r/2] is integer division (floor for positive r).
R = 3
valid_groups = list(range(1, 2 * R + 1))

def idx(r):
    return r // 2

d1_indices = [idx(r) for r in range(1, R + 1)]
d2_indices = [idx(r) + 1 for r in range(1, R + 1)]
all_indices = d1_indices + d2_indices

print(f"R={R}, valid groups={valid_groups}")
print(f"first-digit indices for r=1,2,3: {d1_indices}")
print(f"second-digit indices for r=1,2,3: {d2_indices}")
print(f"all six appearance indices for one digit: {all_indices}")
print(f"invalid indices (below 1): {[i for i in all_indices if i < 1]}")
print(f"unused valid groups: {sorted(set(valid_groups) - set(all_indices))}")
print(f"appearances of group 1: {all_indices.count(1)}")
print(f"appearances of group 2: {all_indices.count(2)}")
print(f"distinct valid groups ever used: {sorted(set(all_indices) & set(valid_groups))}")
