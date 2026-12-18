# Numbers hardcoded from the paper itself:
# - Appendix 1 (Tables 5 and 6): 11 numbered AI application contexts, with the
#   "Selected References" printed for each context.
# - Appendix 2 / Table 7: unique citation works printed for topics T1-T18
#   (the undated Johnson fragment in T16 is excluded; it cannot affect the overlap).
# - Section 2: 84 articles in the final included set.
# Author-year entries are treated as distinct exactly as printed
# (e.g. van Esch et al. 2021 in context 1 and Van Esch et al. 2019 in context 2).
applications = {
    1: ["vanEsch2021", "UpadhyayKhandelwal2018"],
    2: ["UpadhyayKhandelwal2018", "VanEsch2019"],
    3: ["Babic2021"],
    4: ["Wang2021"],
    5: ["Braganza2021"],
    6: ["Krekel2019", "Smith2019"],
    7: ["Zehir2020"],
    8: ["Bughin2018", "Jaiswal2021"],
    9: ["Sabbineni2020", "Shankar2018"],
    10: ["Margherita2021"],
    11: ["Ahmed2018", "Altmeyer2019"],
}
topic_citations_unique = {
    "Margherita2021", "Lichtenthaler2019", "Wang2021", "Burgess2017", "Fountaine2019",
    "DiVaio2020", "Agarwal2021", "Arslan2021", "Tariq2021", "Alsheibani2019",
    "Schmidt2020", "Krekel2019", "Bughin2018", "Seeber2020", "Makarius2020",
    "Rutkowska2020", "Saha2017", "Tallon2019", "Pumplun2019", "Ransbotham2019",
    "Araujo2020", "HaenleinKaplan2019", "Daugherty2019", "Jarrahi2018", "Kshetri2021",
    "Malik2020", "Damioli2021", "Iansiti2020",
}
claimed_articles = 84

slots = [r for refs in applications.values() for r in refs]
unique_apps = sorted(set(slots))
single_ref_contexts = sorted(c for c, refs in applications.items() if len(refs) == 1)
overlap = sorted(set(unique_apps) & topic_citations_unique)
not_in_topics = sorted(set(unique_apps) - topic_citations_unique)

print(f"application_contexts={len(applications)}")
print(f"reference_slots_printed={len(slots)}")
print(f"unique_application_references_by_author_year={len(unique_apps)}")
print(f"contexts_with_only_one_reference={len(single_ref_contexts)} {single_ref_contexts}")
print(f"share_single_reference_contexts_percent={100*len(single_ref_contexts)/len(applications):.1f}")
print(f"unique_application_references_as_share_of_84_percent={100*len(unique_apps)/claimed_articles:.1f}")
print(f"application_references_also_listed_for_a_T1_T18_topic={len(overlap)} {overlap}")
print(f"application_references_not_listed_for_any_topic={len(not_in_topics)} {not_in_topics}")
