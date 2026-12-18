# Standalone check of job-satisfaction subgroup counts.
# Numbers hardcoded from the paper: Table 3 total (k=14, N=6,678),
# Table 4 job-satisfaction rows, and Table 2 rows for the omitted studies.
# Table 4 country: North America 6 effects / 3,624 teachers;
#                  Other countries 7 effects / 2,844 teachers.
# Table 4 domain:  Secondary 5 / 2,916; Tertiary 3 / 995; Mixed 2 / 1,420.
# Table 2 omitted from domain rows: Ladebo (2005) primary, N=165;
#   Cross & Billingsley (1994) domain '-', N=498;
#   Hoigaard et al. (2012) domain '-', N=191; Li (2013) domain '-', N=493.
# Table 2 omitted from country rows: Latif et al. (2017) country '-', N=210.

total_k, total_n = 14, 6678  # Table 3, Job Satisfaction row

country_k = 6 + 7
country_n = 3624 + 2844
print(f"Country rows in Table 4: k={country_k} (vs total {total_k}), N={country_n} (vs total {total_n})")
print(f"  missing from country rows: {total_k-country_k} effect(s), {total_n-country_n} teachers (= Latif et al. 2017, N=210, country '-')")

domain_k = 5 + 3 + 2
domain_n = 2916 + 995 + 1420
print(f"Domain rows in Table 4: k={domain_k} (vs total {total_k}), N={domain_n} (vs total {total_n})")
print(f"  missing from domain rows: {total_k-domain_k} effect(s), {total_n-domain_n} teachers")
print(f"  omitted studies check: 165+498+191+493 = {165+498+191+493} teachers, 4 studies (1 primary + 3 domain '-')")
print("Conclusion: Table 4 job-satisfaction rows do not sum to the Table 3 totals and show no 'unclear'/primary rows.")
