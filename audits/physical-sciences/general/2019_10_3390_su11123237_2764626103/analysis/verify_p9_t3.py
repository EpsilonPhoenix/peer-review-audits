# Self-contained verification of Section 3.3 and Section 4.1 counts vs Table 3
# Source: Ghazali et al. (2019), Sustainability 11(12):3237, Sections 3.3, 4.1 & Table 3
malay_m, malay_f = 88, 219
chin_m, chin_f = 112, 162
print(f"Table 3 Malays: {malay_m}+{malay_f}={malay_m+malay_f}; Section 4.1 states female=291 (diff={291-malay_f})")
print(f"Table 3 Chinese: {chin_m}+{chin_f}={chin_m+chin_f}; Section 3.3 states n=278 (307+278={307+278} != 581)")
assert malay_m + malay_f == 307 and chin_m + chin_f == 274
print("CONFIRMED: Section 4.1 transposes Malay females (291 vs 219); Section 3.3 states Chinese n=278 vs 274.")
