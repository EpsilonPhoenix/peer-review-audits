# Verification script for Slattery et al. (2020) "Research co-design in health: a rapid overview of reviews"
# Source: Results section (PRISMA flow and Quality appraisal paragraphs)
# All numbers are hardcoded from the paper text.

# Reported review-type breakdown (Results, paragraph 1 after PRISMA figure)
# "The final 26 records included 23 reviews ... These comprised 8 systematic reviews,
# 2 scoping reviews, 4 narrative reviews and 9 other review types..."
systematic_reviews_labelled = 8
scoping_reviews = 2
narrative_reviews = 4
other_review_types = 9
total_reviews_reported = 23

breakdown_total = systematic_reviews_labelled + scoping_reviews + narrative_reviews + other_review_types
print("=== Review composition (Results paragraph) ===")
print(f"Systematic reviews (labelled): {systematic_reviews_labelled}")
print(f"Scoping reviews: {scoping_reviews}")
print(f"Narrative reviews: {narrative_reviews}")
print(f"Other review types: {other_review_types}")
print(f"Breakdown sum: {breakdown_total}")
print(f"Reported total reviews: {total_reviews_reported}")
print(f"Breakdown matches reported total: {breakdown_total == total_reviews_reported}")

# Reported quality appraisal count (Results > Quality appraisal)
# "Thirteen studies were systematic reviews and were therefore appraised using the AMSTAR tool."
systematic_reviews_appraised = 13
print()
print("=== Quality appraisal (Results > Quality appraisal) ===")
print(f"Studies described as systematic reviews and appraised with AMSTAR: {systematic_reviews_appraised}")

print()
print("=== Consistency check ===")
print(f"Systematic reviews labelled in breakdown: {systematic_reviews_labelled}")
print(f"Systematic reviews stated as appraised: {systematic_reviews_appraised}")
print(f"Match: {systematic_reviews_labelled == systematic_reviews_appraised}")
print(f"Discrepancy (appraised - labelled): {systematic_reviews_appraised - systematic_reviews_labelled}")

# PRISMA flow arithmetic check (Results / PRISMA flow description)
# "A total of 3919 records were identified across all searches; 1280 records were duplicates...
# The abstracts of the remaining 2639 records were independently screened...
# with 2560 records being excluded at this stage and 53 records being excluded at the full text stage.
# The remaining 26 records were finally included."
identified = 3919
duplicates_removed = 1280
screened_abstracts = 2639
excluded_abstract = 2560
excluded_full_text = 53
included_records = 26
print()
print("=== PRISMA flow arithmetic ===")
print(f"Identified - duplicates = {identified - duplicates_removed} (reported {screened_abstracts})")
print(f"Screened - abstract exclusions = {screened_abstracts - excluded_abstract} (full-text assessed)")
print(f"Full-text assessed - full-text exclusions = {screened_abstracts - excluded_abstract - excluded_full_text} (reported included {included_records})")
print(f"PRISMA arithmetic consistent: {(identified - duplicates_removed == screened_abstracts) and (screened_abstracts - excluded_abstract - excluded_full_text == included_records)}")
