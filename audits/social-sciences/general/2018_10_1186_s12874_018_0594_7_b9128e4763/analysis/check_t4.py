# BJHP Mann-Whitney: justifying n1=26, non-justifying n2=27, reported U=237.000,
# reported mean ranks 31.3 (justifying) and 22.7 (non-justifying).
n1, n2 = 26, 27
u_small = 237
u_justifying = n1 * n2 - u_small
rank_sum_justifying = u_justifying + n1 * (n1 + 1) // 2
rank_sum_non = u_small + n2 * (n2 + 1) // 2
print(f"Total rank sum must be 53*54/2 = {53*54//2}")
print(f"Rank sum from U=237: justifying = {rank_sum_justifying}, non-justifying = {rank_sum_non}, total = {rank_sum_justifying + rank_sum_non}")
print(f"Mean rank justifying implied by U = {rank_sum_justifying}/{n1} = {rank_sum_justifying/n1:.4f} -> {rank_sum_justifying/n1:.1f} (paper reports 31.3)")
print(f"Mean rank non-justifying implied by U = {rank_sum_non}/{n2} = {rank_sum_non/n2:.4f} -> {rank_sum_non/n2:.1f} (paper reports 22.7)")
print(f"Reported mean ranks give total {26*31.3 + 27*22.7:.1f}, not 1431")
print(f"Even at top of rounding ranges: (31.35*26)+(22.75*27) = {31.35*26 + 22.75*27:.2f} < 1431")
