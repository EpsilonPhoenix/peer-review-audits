# Numbers hardcoded from the paper (no local files are read):
# I/O total: 89,644 alpha values (Method - Industrial-Organizational dataset;
#   also Figure 2 caption "89,644 alpha values").
# Subgroup sizes (Results - Influence of construct frequency):
#   (a) appeared once: N = 34,778
#   (b) appeared more than once: N = 43,662
#   (c) appeared more than 100 times: N = 11,204
total_reported = 89644
subgroup_ns = {
    "once_only": 34778,
    "more_than_once_as_written": 43662,
    "more_than_100_times": 11204,
}
subgroup_sum = sum(subgroup_ns.values())
print(f"reported_total={total_reported}")
print(f"subgroup_sum={subgroup_sum}")
print(f"subgroup_sum_minus_total={subgroup_sum - total_reported}")
print(f"sum_equals_total={subgroup_sum == total_reported}")
print("Groups as written overlap: 'more than 100 times' is a subset of 'more than once'.")
print("But the three Ns sum exactly to the total, so they were treated as disjoint groups.")
print("Conclusion: group (b) as labelled cannot be all 'more than once'; it must be a narrower band")
print("(presumably 2 to 100 times), and that upper limit is missing from the definition.")
