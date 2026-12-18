# Survey Table 3: RandomNAS 97.15% acc, 2.7 GPU days, no +c/o marker.
# Survey Table 3: ENAS+micro+c/o 97.11%, 0.45 GPU days; DARTS(second order)+c/o 97.23%, 4 GPU days.
# Li & Talwalkar (Random Search and Reproducibility for NAS, UAI 2020/arXiv:1902.07638) Table 1:
#  caption: models for all methods are trained with cutout; costs are for Tesla P100 GPUs.
#  Random search WS: best test error 2.71, average 2.85 +/- 0.08, 4.3M params,
#   Stage 1 cost 2.7, Stage 2 cost 6, Total 9.7 GPU days.
#  DARTS (second order) published: average test error 2.76 +/- 0.09, 3.3M params,
#   Stage 1 cost 4, Stage 2 cost 1, Total 5 GPU days.
#  ENAS (Pham et al.): best test error 2.89, 4.6M params, Stage 1 cost 0.5 GPU days.
#  ASHA (random search with early stopping): best 2.85, average 3.03 +/- 0.13, total 9 GPU days.
randomnas_survey_acc = 97.15
darts_survey_acc = 97.23
enas_survey_acc = 97.11
randomnas_avg_error = 2.85
darts_avg_error = 2.76
enas_best_error = 2.89
randomnas_total_cost = 9.7
randomnas_stage1_cost = 2.7
darts_total_cost = 5.0
print(f"RandomNAS survey acc - DARTS(second order) = {randomnas_survey_acc-darts_survey_acc:.2f} pp (negative: DARTS ahead)")
print(f"RandomNAS survey acc - ENAS+micro = {randomnas_survey_acc-enas_survey_acc:.2f} pp")
print(f"Original averages: RandomNAS acc = {100-randomnas_avg_error:.2f}, DARTS acc = {100-darts_avg_error:.2f}, ENAS best acc = {100-enas_best_error:.2f}")
print(f"0.01 pp on a 10000-image test set = 0.01*10000/100 = {0.01*10000/100:.0f} images; 0.08 pp = {0.08*10000/100:.0f} images, 0.04 pp = {0.04*10000/100:.0f} images")
print(f"RandomNAS total cost / survey cost = {randomnas_total_cost/randomnas_stage1_cost:.2f}x")
print(f"RandomNAS total cost / DARTS total cost (same original Table 1) = {randomnas_total_cost/darts_total_cost:.2f}x")
print(f"ASHA average acc = {100-3.03:.2f} vs ENAS best acc = {100-enas_best_error:.2f}: early-stopping average is below ENAS best")
