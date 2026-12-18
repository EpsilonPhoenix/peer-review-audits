# Standalone verification for gender post-hoc spin ticket.
# Hardcoded facts extracted from the paper itself:
# - Figure 2 caption: "Different letters for SWEMWBS scores indicate different
#   statistical groupings (p < 0.05)." Letters shown on SWEMWBS bars:
#   Female = AB, Male = A, Nonbinary = B. No letters are shown for PAS bars.
# - Results text: women were intermediate between men (high) and
#   non-binary individuals (low) and not significantly different from
#   either group (Figure 2); there were only two instances in which
#   Tukey's post-hoc tests were significant in total.
# Letter-group rule: two groups sharing a letter are NOT significantly
# different; groups with disjoint letter sets are significantly different.

swemwbs_gender = {
    "Female": {"A", "B"},
    "Male": {"A"},
    "Nonbinary": {"B"},
}
# Figure 2 annotates letters for SWEMWBS only; PAS gender has no letters.
pas_gender = {}

def significant_pairs(groups):
    names = list(groups)
    sig = []
    ns = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = names[i], names[j]
            if groups[a] & groups[b]:
                ns.append((a, b))
            else:
                sig.append((a, b))
    return sig, ns

sig, ns = significant_pairs(swemwbs_gender)
print("SWEMWBS by gender, significant (disjoint-letter) pairs:", sig)
print("SWEMWBS by gender, non-significant (shared-letter) pairs:", ns)
sig_pas, ns_pas = significant_pairs(pas_gender)
print("PAS by gender, significant pairs (no PAS letters in Figure 2):", sig_pas)
print("Claim check: Nonbinary vs Female SWEMWBS significant?", ("Female", "Nonbinary") in sig or ("Nonbinary", "Female") in sig)
print("Claim check: Female vs Male SWEMWBS significant?", ("Female", "Male") in sig)
print("Claim check: any PAS gender pair significant?", len(sig_pas) > 0)
