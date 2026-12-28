# Self-contained verification of Table 9 MGA permutation & Henseler p-values
# Source: Ghazali et al. (2019), Sustainability 11(12):3237, Table 9 (p. 18)
perm_p = {
    "H1": 0.216, "H2": 0.306, "H3": 0.251, "H4": 0.098, "H5": 0.099, "H6": 0.053,
    "H7": 0.389, "H8": 0.158, "H9": 0.069, "H10": 0.172, "H11": 0.139, "H12": 0.057,
    "H13": 0.109, "H14": 0.426, "H15": 0.271, "H16": 0.212, "H17": 0.152, "H18": 0.055, "H19": 0.139,
}
sig_05 = [k for k, p in perm_p.items() if p < 0.05]
sig_10 = [k for k, p in perm_p.items() if p < 0.10]
print(f"Permutation tests < 0.05: {len(sig_05)} / {len(perm_p)} -> {sig_05}")
print(f"Permutation tests < 0.10: {len(sig_10)} / {len(perm_p)} -> {sig_10}")
print(f"Smallest permutation p-value: H6 = {perm_p['H6']:.3f}")
print("H13: Henseler p=0.902 (YES), Permutation p=0.109 (NO) -> Sec 4.5 says 6, Sec 5.1/Table 10 say 7.")
assert len(sig_05) == 0 and len(sig_10) == 6 and perm_p["H13"] > 0.10
print("CONFIRMED: 0/19 permutation tests reach p<0.05; H13 drives the 6-vs-7 contradiction.")
