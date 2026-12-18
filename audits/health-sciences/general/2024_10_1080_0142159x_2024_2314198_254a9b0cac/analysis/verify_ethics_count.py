# Standalone check: ethics counts reported for the 87 perspective papers.
# Results overview: ethics considerations (primary category) n=4 of 87.
# Appendix 2 ethics section: "Fourteen perspectives addressed ethics considerations".
# IDs cited in the Appendix 2 ethics synthesis (7x P42, 5x P25, 3x P43, 2x P22, 2x P44):
ethics_citations = [42, 42, 42, 42, 42, 42, 42, 25, 25, 25, 25, 25, 43, 43, 43, 22, 22, 44, 44]

primary_ethics = 4
appendix_ethics = 14
total_perspectives = 87
unique_cited = sorted(set(ethics_citations))

print(f"Primary ethics category: {primary_ethics}/{total_perspectives} = {primary_ethics / total_perspectives * 100:.1f}%")
print(f"Appendix 2 ethics count: {appendix_ethics}/{total_perspectives} = {appendix_ethics / total_perspectives * 100:.1f}%")
print(f"Ratio of the two counts: {appendix_ethics / primary_ethics:.1f}x")
print(f"Unique perspectives cited in the Appendix 2 ethics synthesis: {unique_cited} (n={len(unique_cited)})")
print(f"Claimed ethics perspectives not cited there: {appendix_ethics - len(unique_cited)}")
