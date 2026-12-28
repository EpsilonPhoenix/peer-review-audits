# Standalone arithmetic verification for Turan/Orazani et al. (BMC Public Health 2018)
# Numbers embedded verbatim from Abstract and Results (sec:sec9, sec:sec10, sec:sec11, sec:sec13)
n_total = 98
n_mental = 60
n_hiv = 34
n_phys = 3
n_all3 = 1
print(f"Total condition sum: {n_mental}+{n_hiv}+{n_phys}+{n_all3} = {n_mental+n_hiv+n_phys+n_all3}")

# 1. Intersectionality headline error
print(f"Intersectionality: 13/{n_total} = {100*13/n_total:.2f}% (Abstract & Results claim: 17%, diff={17 - 100*13/n_total:+.2f} pp)")

# 2. Swapped denominators in sec:sec11
print(f"PLWHA (n=22) over HIV (34): {100*22/n_hiv:.2f}% | over Mental (60): {100*22/n_mental:.2f}% (text claims: 37%)")
print(f"Mental (n=17) over Mental (60): {100*17/n_mental:.2f}% | over HIV (34): {100*17/n_hiv:.2f}% (text claims: 50%)")

# 3. Review type counts in sec:sec9
type_counts = [37, 17, 20, 19, 4, 4, 1, 1, 1, 1, 1]
print(f"Review types listed: {len(type_counts)}, sum={sum(type_counts)} (vs N={n_total}, excess={sum(type_counts)-n_total})")
