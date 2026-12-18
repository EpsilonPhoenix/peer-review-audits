# Section 3.8.2, North: year-to-year swings over northern land, 1990-2022 average.
# The paper calls the two estimates similar and prints them as
# inversions 0.28-0.35 vs DGVMs 0.8-0.64 Gt C yr-1.
inv_lo, inv_hi = 0.28, 0.35
dgvm_a, dgvm_b = 0.8, 0.64
dgvm_lo, dgvm_hi = min(dgvm_a, dgvm_b), max(dgvm_a, dgvm_b)
inv_mid = (inv_lo + inv_hi) / 2
dgvm_mid = (dgvm_a + dgvm_b) / 2
overlap = max(inv_lo, dgvm_lo) <= min(inv_hi, dgvm_hi)
gap = dgvm_lo - inv_hi
print(f"inversion range as printed: [{inv_lo:.2f}, {inv_hi:.2f}], midpoint {inv_mid:.3f}")
print(f"DGVM range as printed: {dgvm_a}-{dgvm_b} (a range written high-to-low: {dgvm_a} > {dgvm_b})")
print(f"DGVM range sorted: [{dgvm_lo:.2f}, {dgvm_hi:.2f}], midpoint {dgvm_mid:.3f}")
print(f"ranges overlap: {overlap}; gap between them = {gap:.2f} Gt C yr-1")
print(f"midpoint ratio DGVM/inversions = {dgvm_mid / inv_mid:.2f}")
