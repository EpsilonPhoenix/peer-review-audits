# Standalone check of definition-section denominator and cited-study count
# Figures from Results -> "Definition of evidence map" and Table 1
total_included = 39
online_project_pubs = 8   # GEM (4) + headspace (4)
online_projects = 2
single_project_dup_pubs = 4  # [41,58] and [48,49]
single_project_maps = 2
no_def_or_cite = 1  # Wysocki, 2007 [32]
after_collapse = total_included - (online_project_pubs - online_projects) - (single_project_dup_pubs - single_project_maps)
expected_with_def = after_collapse - no_def_or_cite
print(f"After collapsing duplicates: {after_collapse} (reported denom: 31)")
print(f"After excluding 1 with neither definition nor citation: {expected_with_def} (reported denom: 31)")
four_of_five_refs = [16, 35, 36, 37, 38, 40, 41, 42, 44, 45, 46, 47, 51, 52, 53, 56]
print(f"Count of refs in 4-of-5 list: {len(four_of_five_refs)} (text states: 17)")
print(f"Sum 1 (all 5 explicit) + 3 (all 5 implicit) + {len(four_of_five_refs)} = {1 + 3 + len(four_of_five_refs)} (text states: 21)")
