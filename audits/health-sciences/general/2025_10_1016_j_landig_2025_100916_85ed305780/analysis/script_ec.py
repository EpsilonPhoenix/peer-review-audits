# Paper numbers hardcoded (ADNEX case study).
# Confusion counts at t=0.1 before recalibration (Classification measures section):
TP, FP, TN, FN = 414, 164, 296, 20
N = TP + FP + TN + FN
malignant = TP + FN
benign = TN + FP
print(f"N = {N}, malignant = {malignant}, benign = {benign}")

# Normalised costs stated in the paper: false negative 0.9, false positive 0.1 (sum to 1)
c_fn, c_fp = 0.9, 0.1
ec_norm_at_01 = (c_fn * FN + c_fp * FP) / N
ec_unnorm_at_01 = (9 * FN + FP) / N
print(f"normalised EC at t=0.1 = (0.9*{FN} + 0.1*{FP})/{N} = {ec_norm_at_01:.5f}")
print(f"unnormalised (9:1) EC at t=0.1 = (9*{FN} + {FP})/{N} = {ec_unnorm_at_01:.5f}")
print(f"text: minimised EC = 0.35 at normalised FN cost 0.9, t=0.06")
print(f"0.35 <= EC at t=0.1 (required for a minimum)? {0.35 <= ec_norm_at_01}")
print(f"Table 1 EC = 0.355; ratio to normalised EC at t=0.1 upper bound = {0.355/ec_norm_at_01:.2f}")

# Correct normalised expected costs of the two default strategies at FN cost 0.9:
# treat all: FN=0, FP=benign; treat none: FN=malignant, FP=0
ec_all_09 = (c_fn * 0 + c_fp * benign) / N
ec_none_09 = (c_fn * malignant + c_fp * 0) / N
print(f"correct normalised EC treat-all at FN cost 0.9 = 0.1*{benign}/{N} = {ec_all_09:.5f}")
print(f"correct normalised EC treat-none at FN cost 0.9 = 0.9*{malignant}/{N} = {ec_none_09:.5f}")
# At FN cost 0.47 (where Figure 4C 'None' line reaches the 0.5 axis top):
print(f"correct normalised EC treat-none at FN cost 0.47 = 0.47*{malignant}/{N} = {0.47*malignant/N:.5f}")
print(f"correct normalised EC treat-all at FN cost 0.47 = 0.53*{benign}/{N} = {0.53*benign/N:.5f}")
