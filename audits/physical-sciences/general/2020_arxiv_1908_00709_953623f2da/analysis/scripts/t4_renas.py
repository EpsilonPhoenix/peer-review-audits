# Survey Table 3: RENASNet+c/o, 3.5M params, 91.12% acc, 1.5 GPU days, 4 GPUs, EA+RL.
# RENAS paper (CVPR 2019, arXiv:1808.00193) Table 1:
#  RENASNet (6, 32) + cutout: 4 GPUs, 1.5 days, 3.5M params, error 2.88 +/- 0.02%.
# Accuracy = 100 - error rate.
survey_acc = 91.12
original_error = 2.88
original_acc = 100 - original_error
print(f"Original RENASNet accuracy = 100 - {original_error:.2f} = {original_acc:.2f}%")
print(f"Survey accuracy = {survey_acc:.2f}%")
print(f"Discrepancy = {original_acc-survey_acc:.2f} percentage points")
print("All other survey fields (3.5M params, 1.5 GPU days, 4 GPUs, cutout) match the original row")
