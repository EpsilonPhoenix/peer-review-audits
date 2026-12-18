# Standalone cross-check of Table 5 bracket numbers against the final
# 93-BCT numbering in Electronic Supplementary Materials Table 3.
# Table 5 bracket references, in the order printed (clusters 1-16).
# Each string is one bracketed reference as printed in Table 5.
table5_brackets = [
    "14.2", "14.1", "14.5", "14.3", "14.6", "14.4", "14.10", "14.7", "14.9", "14.8",
    "10.4", "10.2", "10.9", "10.3", "10.11", "14.10", "10.1",
    "8.2", "8.4", "8.3", "8.7", "8.5", "8.1", "8.6",
    "12.1", "12.2", "12.3", "12.4",
    "7.2", "7.4", "7.5", "7.6", "7.7", "7.8", "7.3", "7.1",
    "16.3", "16.1", "16.2",
    "5.1", "5.3", "5.2", "5.6", "5.4", "5.5",
    "2.2", "2.6", "2.1 and 2.5", "2.4", "2.3",
    "1.4", "1.2", "1.9", "1.3", "1.8", "1.6", "1.1", "1.5", "1.7",
    "3.2", "3.1", "3.3",
    "6.1", "6.3", "6.2",
    "15.2", "15.4", "15.3", "15.1",
    "9.1", "9.2", "9.3",
    "13.1", "13.4", "13.5", "13.2", "13.3",
    "4.3", "4.2", "4.4", "4.1",
    "11.2", "11.3", "11.1", "11.4",
]
# Final group sizes in Electronic Supplementary Materials Table 3 (groups 1-16).
final_group_sizes = {1: 9, 2: 7, 3: 3, 4: 4, 5: 6, 6: 3, 7: 8, 8: 7,
                     9: 3, 10: 11, 11: 4, 12: 6, 13: 5, 14: 10, 15: 4, 16: 3}
final_numbers = []
for group in range(1, 17):
    for i in range(1, final_group_sizes[group] + 1):
        final_numbers.append(f"{group}.{i}")

tokens = []
for bracket in table5_brackets:
    for part in bracket.split(" and "):
        tokens.append(part.strip())

duplicates = sorted({t for t in tokens if tokens.count(t) > 1})
missing = [n for n in final_numbers if n not in tokens]

print("Table 5 bracket entries:", len(table5_brackets))
print("Table 5 bracket number tokens (expanding '2.1 and 2.5'):", len(tokens))
print("Unique final-BCT numbers appearing in Table 5:", len(set(tokens)))
print("Duplicate Table 5 bracket numbers:", duplicates)
print("Final 93-BCT numbers never appearing in Table 5:", missing, "count =", len(missing))
print("Final total from group sizes:", len(final_numbers))
print("Figure 1 caption clustered count hardcoded from paper: 85")
print("85 unique Table 5 numbers +", len(missing), "missing = 93")
