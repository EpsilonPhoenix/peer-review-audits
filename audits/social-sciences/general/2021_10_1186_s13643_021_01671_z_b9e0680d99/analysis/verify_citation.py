# Standalone check of the citation mismatch (numbers/titles hardcoded from the editorial's reference list).
# Editorial text (Main Text): readers wanting to create search strategies "should refer to the methodological guidelines [12, 13]".
# Reference list: 12 = publication-trends paper, 13 = inappropriate-use paper,
# 14 = Cochrane Handbook, 15 = JBI Manual (the methodological guidelines named earlier in the same editorial).
refs = {
    12: "Assessment of Publication Trends of Systematic Reviews and Randomized Clinical Trials, 1995 to 2017",
    13: "Reporting guidelines of health research studies are frequently used inappropriately",
    14: "Cochrane Handbook for Systematic Reviews of Interventions",
    15: "JBI Manual for Evidence Synthesis",
}
cited_for_search_conduct = [12, 13]
methodological_guidelines_named_earlier = [14, 15]

print("Cited for how to create search strategies: [12, 13]")
for n in cited_for_search_conduct:
    print(n, refs[n])
print("Methodological guidelines named earlier in the editorial: [14, 15]")
for n in methodological_guidelines_named_earlier:
    print(n, refs[n])
print("Mismatch confirmed: [12, 13] are not the methodological guidelines [14, 15]")
