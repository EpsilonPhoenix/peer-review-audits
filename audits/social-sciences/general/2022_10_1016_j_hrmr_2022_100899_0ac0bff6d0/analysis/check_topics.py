from collections import Counter

# Numbers hardcoded from the paper itself:
# - Section 2 / Figure 1: 84 articles matching 18 topics; 5 themes from 18 topics.
# - Appendix 2 / Table 7: citations listed for topics T1-T18 (one entry per printed
#   author-year work; "Haenlein and Kaplan (2019)" is one co-authored work).
# - T16 as printed reads "Johnson et al. Malik et al. (2020)"; the Johnson fragment
#   has no year. It is counted separately below so the result can be checked both ways.
topics_citations = {
    "T1": ["Margherita2021"],
    "T2": ["Lichtenthaler2019", "Wang2021"],
    "T3": ["Burgess2017", "Fountaine2019"],
    "T4": ["DiVaio2020", "Agarwal2021"],
    "T5": ["Arslan2021"],
    "T6": ["Tariq2021", "Alsheibani2019"],
    "T7": ["Schmidt2020"],
    "T8": ["Krekel2019"],
    "T9": ["Bughin2018"],
    "T10": ["Seeber2020", "Makarius2020"],
    "T11": ["Rutkowska2020"],
    "T12": ["Saha2017", "Tallon2019"],
    "T13": ["Pumplun2019", "Ransbotham2019"],
    "T14": ["Araujo2020"],
    "T15": ["HaenleinKaplan2019", "Daugherty2019"],
    "T16": ["Jarrahi2018", "Kshetri2021", "JohnsonUndatedFragment", "Malik2020"],
    "T17": ["Damioli2021", "Krekel2019"],
    "T18": ["Iansiti2020", "Saha2017"],
}
topic_labels = {
    "T1": "AI and workforce analytics",
    "T2": "AI and value for employee",
    "T3": "AI and value for organization",
    "T4": "AI and achieving sustainability development goals",
    "T5": "AI and organizational resilience",
    "T6": "Drivers and barriers to AI adoption",
    "T7": "AI Trust/transparency",
    "T8": "AI employee wellbeing",
    "T9": "AI skills and knowledge [for workforce]",
    "T10": "AI socialization [teammate]",
    "T11": "AI new jobs+ green jobs",
    "T12": "AI and organizational agility",
    "T13": "AI and organizational change management",
    "T14": "AI in organizational decision-making",
    "T15": "Different types of intelligences required in",
    "T16": "HRM jobs/processes HRM theory related to enhancing AI skills among employees within organizations",
    "T17": "AI and employee performance + business productivity",
    "T18": "AI and organizational leadership",
}
claimed_articles = 84  # Section 2: "We found 84 articles relevant to the study matching these 18 topics."

all_entries = [c for cs in topics_citations.values() for c in cs]
unique_incl = sorted(set(all_entries))
unique_excl_johnson = sorted(set(all_entries) - {"JohnsonUndatedFragment"})
counts = Counter(all_entries)
duplicates = {k: v for k, v in sorted(counts.items()) if v > 1}
single_citation_topics = sorted((t for t, cs in topics_citations.items() if len(cs) == 1), key=lambda x: int(x[1:]))
both_drivers_barriers = [t for t, lab in topic_labels.items() if "drivers" in lab.lower() and "barriers" in lab.lower()]

print(f"topics_T1_T18={len(topics_citations)}")
print(f"citation_entries_including_johnson_fragment={len(all_entries)}")
print(f"unique_named_works_including_johnson_fragment={len(unique_incl)}")
print(f"unique_named_works_excluding_johnson_fragment={len(unique_excl_johnson)}")
print(f"claimed_articles_matching_topics={claimed_articles}")
print(f"claimed_articles_not_named_in_Appendix2_including_johnson={claimed_articles - len(unique_incl)}")
print(f"share_of_84_named_percent_including_johnson={100*len(unique_incl)/claimed_articles:.1f}")
print(f"topics_with_a_single_citation_entry={len(single_citation_topics)} {single_citation_topics}")
print(f"works_listed_for_more_than_one_topic={duplicates}")
print(f"topics_whose_label_contains_both_drivers_and_barriers={both_drivers_barriers}")
