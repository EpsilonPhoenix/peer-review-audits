# Standalone check: which of the 87 perspective papers (P1-P87) are cited
# in the review's written perspectives synthesis (Appendix 2 sections).
# Citation ID lists below were transcribed from those sections.
applications_mentions = [5, 11, 15, 10, 12, 17, 8, 14, 16, 1, 8, 13, 2, 6, 18, 7, 9]
frameworks_cited = [19, 20, 21, 22, 23, 24, 25, 26]
recommendations_cited = [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41]
ethics_cited = [22, 25, 42, 43, 44]
importance_subthemes = [
    [50, 52, 53, 60, 65, 66, 67, 70, 79],
    [55, 56, 58, 59, 61, 64, 69, 71, 84, 85, 86],
    [48, 81],
    [57, 87],
    [46, 49, 54, 63, 72, 73, 82],
    [47, 49, 51, 54, 62, 68, 74, 75, 76, 77, 78, 80, 82, 83],
]
importance_cited = [x for sub in importance_subthemes for x in sub]

all_cited = (
    set(applications_mentions)
    | set(frameworks_cited)
    | set(recommendations_cited)
    | set(ethics_cited)
    | set(importance_cited)
)
never_cited = sorted(set(range(1, 88)) - all_cited)
applications_unique = sorted(set(applications_mentions))
missing_in_applications = sorted(set(range(1, 19)) - set(applications_mentions))

print(f"Applications section: claimed 18 perspectives, {len(applications_mentions)} mentions, {len(applications_unique)} unique papers cited")
print(f"Applications papers in P1-P18 never cited there: {missing_in_applications}")
print(f"Unique perspective papers cited anywhere in the synthesis: {len(all_cited)} of 87")
print(f"Perspective papers never cited anywhere in the synthesis: {never_cited}")
