# Standalone check of counts reported in the paper.
# Introduction, Literature review: final relevant set = 30 studies.
# AI applications section: 16 publications on applications.
# Challenges section: 17 studies on challenges.
total_relevant_set = 30
application_publications = 16
challenge_studies = 17
difference = challenge_studies - application_publications
overlap_if_union_equals_total = application_publications + challenge_studies - total_relevant_set
print(f"total_relevant_set={total_relevant_set}")
print(f"application_publications={application_publications}")
print(f"challenge_studies={challenge_studies}")
print(f"difference_challenges_minus_applications={difference}")
print(f"equal_in_number={application_publications == challenge_studies}")
print(f"overlap_if_union_equals_total_set={overlap_if_union_equals_total}")
