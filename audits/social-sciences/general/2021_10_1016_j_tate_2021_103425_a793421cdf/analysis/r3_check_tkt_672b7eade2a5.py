# New R3 check (ticket tkt_672b7eade2a5): after accepting the meta-reviewer's
# explanation (Sample Characteristics k counts + at-least-two-effects rule),
# does Table 4 itself reconcile with the Table 3 total, or is it still partial?
# Hardcoded: Table 3 job satisfaction k=14, N=6,678; Table 4 rows;
# Table 2 omitted Ns; Sample Characteristics domain k (primary 1,
# secondary 5, tertiary 3, mixed 2, unclear 3) and country k
# (North America 6, other 7, unclear 1).
total_k, total_n = 14, 6678
country_k, country_n = 6 + 7, 3624 + 2844
domain_k, domain_n = 5 + 3 + 2, 2916 + 995 + 1420
prose_domain_k = 1 + 5 + 3 + 2 + 3
prose_country_k = 6 + 7 + 1
omitted_domain_n = 165 + 498 + 191 + 493
omitted_country_n = 210
print(f"Table 3 total: k={total_k}, N={total_n}")
print(f"Table 4 country rows: k={country_k} ({100*country_k/total_k:.1f}% of effects), "
      f"N={country_n} ({100*country_n/total_n:.1f}% of teachers); prose adds unclear k=1 -> {prose_country_k}; "
      f"omitted N={total_n-country_n} (Table 2 Latif N={omitted_country_n})")
print(f"Table 4 domain rows: k={domain_k} ({100*domain_k/total_k:.1f}% of effects), "
      f"N={domain_n} ({100*domain_n/total_n:.1f}% of teachers); prose accounts k={prose_domain_k} "
      f"only by adding primary k=1 + unclear k=3, which have no Table 4 rows")
print(f"Omitted domain teachers rebuilt from Table 2: 165+498+191+493={omitted_domain_n} "
      f"(= {total_n-domain_n} missing from Table 4 domain rows)")
print("Conclusion: prose explains the identities of the missing studies, but Table 4 rows")
print("remain partial (no primary/unclear/total rows) and do not sum to the Table 3 total.")
