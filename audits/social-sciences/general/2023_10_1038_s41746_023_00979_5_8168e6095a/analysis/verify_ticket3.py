# Hardcoded numbers from the paper text and Table 1/Table 3.
# Review total: 35 studies, 17,123 participants (Results of systematic review).
# User experience reported in 16 studies; open-ended feedback in 10 studies.
# Sample sizes for the 10 open-ended studies (Table 1): 17:74, 20:181, 23:70,
# 26:148, 29:83, 32:247, 38:13, 43:25, 47:16, 49:13.
# Positive-theme union in Table 3 = 8 studies {17,23,26,29,38,43,47,49}.
total_studies = 35
total_participants_stated = 17123
experience_studies = 16
open_ended_studies = 10
positive_union_studies = 8
open_ended_sizes = [74, 181, 70, 148, 83, 247, 13, 25, 16, 13]
open_ended_participants = sum(open_ended_sizes)
print(f"open_ended_studies={open_ended_studies} of {total_studies} = {100*open_ended_studies/total_studies:.1f}%")
print(f"open_ended_participants={open_ended_participants} of {total_participants_stated} = {100*open_ended_participants/total_participants_stated:.1f}%")
print(f"positive_union_studies={positive_union_studies} of {total_studies} = {100*positive_union_studies/total_studies:.1f}%")
print(f"positive_union_of_experience_studies={positive_union_studies} of {experience_studies} = {100*positive_union_studies/experience_studies:.1f}%")
print(f"studies_without_open_ended_feedback={total_studies-open_ended_studies} studies_without_reported_user_experience={total_studies-experience_studies}")
