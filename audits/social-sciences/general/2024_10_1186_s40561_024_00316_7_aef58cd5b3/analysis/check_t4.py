# Table 2 author rows hardcoded from the paper (Table 2 and its continuations, 14 entries).
# Discussion decision-making passage instead cites Ahmad et al. (2023):
#   285 students in Pakistan and China; 68.9% increased laziness; 27.7% degraded decision-making.
# Results decision-making subsection names three included studies (hardcoded below).
table2_authors = [
    "Alrazaq et al. (2023)",
    "Dergaa et al. (2023)",
    "Duhaylungsod and Chavez (2023)",
    "Gao et al. (2022)",
    "Grassini (2023)",
    "Kim et al. (2023)",
    "Koos and Wachsmann (2023)",
    "Lee et al. (2023)",
    "Malik et al. (2023)",
    "Marzuki et al. (2023)",
    "Pokkakillath and Suleri (2023)",
    "Santiago Jr et al. (2023)",
    "Semrl et al. (2023)",
    "Watts et al. (2023)",
]
results_decision_making_studies = [
    "Duhaylungsod and Chavez (2023)",
    "Kim et al. (2023)",
    "Semrl et al. (2023)",
]
ahmad_discussion_study = "Ahmad et al. (2023)"
ahmad_sample_students = 285
ahmad_laziness_percent = 68.9
ahmad_degraded_decision_percent = 27.7

print(f"table2_author_count = {len(table2_authors)}")
print(f"ahmad_in_table2_authors = {ahmad_discussion_study in table2_authors}")
print(f"ahmad_in_results_decision_making_studies = {ahmad_discussion_study in results_decision_making_studies}")
print(f"ahmad_sample_students = {ahmad_sample_students}")
print(f"ahmad_laziness_percent = {ahmad_laziness_percent}")
print(f"ahmad_degraded_decision_percent = {ahmad_degraded_decision_percent}")
