# Standalone check of ANOVA degrees of freedom for N=197, k=3 groups
# Numbers embedded verbatim from Abstract and Resultados (Ferreira & Assmar, RAC 2006)
n_total = 197
k_groups = 3
df_between = k_groups - 1
df_within_expected = n_total - k_groups
df_total = n_total - 1
print(f"N={n_total}, k={k_groups} -> df_between={df_between}, df_within={df_within_expected}, df_total={df_total}")
print(f"Paper reports F({df_between}, {df_total}) on all 6 one-way ANOVAs (total df used instead of within-group df={df_within_expected})")
print(f"Wait: F(2, 196) would imply N = 196 + 3 = {196 + 3} (vs Abstract N={n_total})")
