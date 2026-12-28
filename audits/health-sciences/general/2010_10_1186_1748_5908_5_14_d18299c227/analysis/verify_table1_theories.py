# Table 1 column counts: (theory, explicit, conceptual_basis, total)
conceptual_counts = [8, 8, 7, 8, 4, 2, 2, 2, 1, 0, 2, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0]
explicit_counts =   [3, 0, 1, 0, 0, 1, 0, 0, 1, 2, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1]
distinct_conc = sum(1 for c in conceptual_counts if c > 0)
distinct_expl = sum(1 for e in explicit_counts if e > 0)
print(f"Table 1 rows: {len(conceptual_counts)}")
print(f"Explicit: sum={sum(explicit_counts)}, distinct={distinct_expl} (text: 14, 11)")
print(f"Conceptual basis: sum={sum(conceptual_counts)}, distinct={distinct_conc} (text: 39 studies, 16 theories)")
assert distinct_conc == 18 and sum(conceptual_counts) == 52 and distinct_expl == 11
print("CONFIRMED: Table 1 shows 18 distinct theories with some conceptual basis, not 16.")
