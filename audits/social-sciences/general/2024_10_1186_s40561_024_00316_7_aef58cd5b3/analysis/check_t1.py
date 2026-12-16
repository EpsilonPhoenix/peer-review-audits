# Fig. 1 PRISMA flowchart counts hardcoded from the paper:
# identified: ProQuest (n=18), IEEE (n=22), Science Direct (n=16), Web of Science (n=14), total (n =70)
# removed before screening: duplicates (n =7), automation tools (n = 8), other reasons (n =2)
# reported screened: (n =55); screening exclusions (n = 15); not retrieved (n = 5)
# eligibility exclusions sum to 21 (see Ticket 2)
identified_by_database = {"ProQuest": 18, "IEEE": 22, "Science Direct": 16, "Web of Science": 14}
identified_total_reported = 70
duplicates_removed = 7
automation_removed = 8
other_removed = 2
screened_reported = 55
screening_excluded = 15
not_retrieved = 5
eligibility_excluded_total = 21

identified_sum = sum(identified_by_database.values())
removed_total = duplicates_removed + automation_removed + other_removed
screened_expected = identified_total_reported - removed_total
assessed_expected_if_removals_correct = screened_expected - screening_excluded - not_retrieved
included_expected_if_removals_correct = assessed_expected_if_removals_correct - eligibility_excluded_total

print(f"identified_by_database_sum = {identified_sum} (reported identified total = {identified_total_reported})")
print(f"removed_before_screening = {removed_total}")
print(f"screened_expected = {screened_expected}")
print(f"screened_reported = {screened_reported}")
print(f"discrepancy_reported_minus_expected = {screened_reported - screened_expected}")
print(f"sought_expected_if_removals_correct = {screened_expected - screening_excluded}")
print(f"assessed_expected_if_removals_correct = {assessed_expected_if_removals_correct}")
print(f"included_expected_if_removals_correct = {included_expected_if_removals_correct}")
