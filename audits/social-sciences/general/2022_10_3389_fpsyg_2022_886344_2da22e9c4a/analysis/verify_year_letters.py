# Standalone verification for year-of-study post-hoc spin ticket.
# Hardcoded facts extracted from the paper itself:
# - Figure 4 caption: "Different letters for PAS scores indicate different
#   statistical groupings (p < 0.05)." Letters shown on PAS bars:
#   Year1 = A, Year2 = B, Year3 = AB, Year4 = AB. No letters are shown
#   for SWEMWBS bars in Figure 4.
# - Results text: "Third- and fourthyear students were intermediate and
#   not statistically different from the other two groups (Figure 4)";
#   there were only two significant Tukey instances in total.
# Letter-group rule: shared letter = not significantly different;
# disjoint letter sets = significantly different.

pas_year = {
    "Year1": {"A"},
    "Year2": {"B"},
    "Year3": {"A", "B"},
    "Year4": {"A", "B"},
}
# Figure 4 annotates letters for PAS only; SWEMWBS by year has no letters.
swemwbs_year = {}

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

sig, ns = significant_pairs(pas_year)
print("PAS by year, significant (disjoint-letter) pairs:", sig)
print("PAS by year, non-significant (shared-letter) pairs:", ns)
sig_swem, ns_swem = significant_pairs(swemwbs_year)
print("SWEMWBS by year, significant pairs (no SWEMWBS letters in Figure 4):", sig_swem)
print("Claim check: Year2 vs Year3 PAS significant?", ("Year2", "Year3") in sig)
print("Claim check: Year2 vs Year4 PAS significant?", ("Year2", "Year4") in sig)
print("Claim check: any SWEMWBS year pair significant?", len(sig_swem) > 0)
