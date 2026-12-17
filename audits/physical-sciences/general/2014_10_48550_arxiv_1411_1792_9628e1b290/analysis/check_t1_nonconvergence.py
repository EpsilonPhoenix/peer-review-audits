# Standalone check of Table S1 (supplement: reduced examples-per-class experiment).
# Accuracies below are hardcoded exactly as printed in Table S1 / Figure S1.
data = {
    1300: 0.55176,
    1000: 0.54094,
    750: 0.51470,
    500: 0.47568,
    250: 0.38428,
    100: 0.00110,
    50: 0.00111,
    25: 0.00107,
    10: 0.00106,
    5: 0.00108,
    2: 0.00444,
    1: 0.00379,
}
chance = 1 / 1000  # 1000 classes, so random guessing is 0.001
print(f"chance_level_1000class = {chance:.5f}")
print(f"acc_250 = {data[250]:.5f}")
print(f"acc_100 = {data[100]:.5f}")
drop = data[100] - data[250]
print(f"change_250_to_100 = {drop:.5f} ({drop*100:.3f} percentage points)")
print(f"acc_100_minus_chance = {data[100]-chance:.5f}")
print(f"acc_5 = {data[5]:.5f}")
print(f"acc_2 = {data[2]:.5f}")
print(f"acc_1 = {data[1]:.5f}")
print(f"acc_2_minus_acc_5 = {data[2]-data[5]:.5f}")
print(f"acc_2_divided_by_acc_5 = {data[2]/data[5]:.3f}")
print(f"acc_1_divided_by_acc_5 = {data[1]/data[5]:.3f}")
sorted_ns = sorted(data)
violations = []
for lo, hi in zip(sorted_ns, sorted_ns[1:]):
    if data[hi] < data[lo]:
        violations.append((lo, hi, data[lo], data[hi]))
print(f"nonmonotonic_steps_as_n_increases = {violations}")
print(f"count_nonmonotonic_steps = {len(violations)}")
