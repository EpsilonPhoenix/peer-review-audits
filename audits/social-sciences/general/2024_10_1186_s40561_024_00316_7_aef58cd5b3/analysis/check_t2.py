# Fig. 1 PRISMA flowchart final-stage counts hardcoded from the paper:
# assessed for eligibility (n =35)
# excluded: Not AI dialogue systems (n= 6), Not for research and education (n=5),
#           No generative modules (n=5), Thesis writing (n= 4), Editorial (n= 1)
# included box: Studies included in review (n = 9); Reports of included studies (n = 5)
# text elsewhere: 14 articles / 14 studies / 14 publications
assessed_for_eligibility = 35
eligibility_excluded = [6, 5, 5, 4, 1]
studies_included_reported = 9
reports_of_included_reported = 5
articles_described_in_text = 14

excluded_sum = sum(eligibility_excluded)
remaining_after_exclusions = assessed_for_eligibility - excluded_sum
studies_plus_reports = studies_included_reported + reports_of_included_reported
minimum_reports_if_each_study_has_at_least_one_report = studies_included_reported

print(f"eligibility_excluded_sum = {excluded_sum}")
print(f"remaining_after_exclusions = {remaining_after_exclusions}")
print(f"studies_included_reported = {studies_included_reported}")
print(f"reports_of_included_reported = {reports_of_included_reported}")
print(f"studies_plus_reports = {studies_plus_reports}")
print(f"articles_described_in_text = {articles_described_in_text}")
print(f"reports_fewer_than_studies = {reports_of_included_reported < studies_included_reported}")
print(f"minimum_reports_for_reported_studies = {minimum_reports_if_each_study_has_at_least_one_report}")
