# Standalone check of Table 4 ranks against Table 4 frequencies.
# Rows transcribed from Table 4: (printed rank, word/phrase, frequency).
rows = [
    (1, "Behavior/behavioral", 24),
    (2, "Monitoring", 10),
    (2, "Emotional / emotion / emotions / emotional regulation", 10),
    (3, "Environment / environmental", 9),
    (4, "Consequences", 8),
    (4, "Self-efficacy", 8),
    (5, "Feedback", 7),
    (5, "Motivation", 7),
    (5, "Reinforcement / reinforcing", 7),
    (6, "Change", 6),
    (6, "Conditioning", 6),
    (6, "Identity", 6),
    (6, "Planning", 6),
    (7, "Antecedents", 5),
    (7, "Goal-setting", 5),
    (7, "Information", 5),
    (7, "Learning", 5),
    (7, "Manipulate", 5),
    (7, "Other", 5),
    (7, "Persuasion", 5),
    (7, "Punishment", 5),
    (7, "Self-regulation", 5),
    (7, "Social", 5),
    (7, "Social-support", 5),
    (8, "Cognitions", 4),
    (8, "Goals", 4),
    (8, "Outcome expectancies", 4),
    (9, "Resources", 4),
    (9, "Restructuring", 4),
    (9, "Reward", 4),
    (10, "Commitment", 3),
    (10, "Contingencies", 3),
    (10, "Cues", 3),
    (10, "Factors", 3),
    (10, "Increase", 3),
    (10, "Influence", 3),
    (10, "Knowledge", 3),
    (10, "Modeling", 3),
    (10, "Physical", 3),
    (10, "Practice", 3),
    (10, "Prompts", 3),
]
# Dense ranking used elsewhere in Table 4: equal frequencies share a rank,
# and the next lower frequency gets the next integer rank.
distinct_freqs = sorted({f for _, _, f in rows}, reverse=True)
dense_rank = {f: i + 1 for i, f in enumerate(distinct_freqs)}

mismatches = []
for printed_rank, word, freq in rows:
    expected = dense_rank[freq]
    if printed_rank != expected:
        mismatches.append((word, freq, printed_rank, expected))

print("Distinct frequencies in Table 4:", distinct_freqs)
print("Dense rank by frequency:", dense_rank)
print("Rows whose printed rank differs from the dense rank for their frequency:")
for word, freq, printed, expected in mismatches:
    print(f"  {word}: frequency {freq}, printed rank {printed}, expected rank {expected}")
print("Number of mismatched rows:", len(mismatches))
print("All frequency 4 rows should share one rank; printed ranks for frequency 4:", sorted({r for r, _, f in rows if f == 4}))
