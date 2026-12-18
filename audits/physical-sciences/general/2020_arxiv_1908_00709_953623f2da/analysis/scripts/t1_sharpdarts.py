# Survey Table 3 row: sharpDARTS, 3.6M params, 98.07% acc, 0.8 GPU days, 1 2080Ti, no +c/o marker.
# Original sharpDARTS paper (arXiv:1903.09900) Table 2:
#  SharpSepConvDARTS (AutoAugment on): val error 1.98 +/- 0.07, 3.6M params, 0.8 GPU days.
#  SharpSepConvDARTS (AutoAugment off): val error 2.45, 3.6M params, 0.8 GPU days.
#  sharpDARTS (AutoAugment on): val error 2.29 +/- 0.06, 1.98M params, 1.8 GPU days.
#  sharpDARTS (AutoAugment off): val error 2.97, 1.98M params, 1.8 GPU days.
#  Caption: bold/AutoAugment rows use 2000-epoch training; non-bold rows use 1000 epochs
#  and AutoAugment disabled to better match past work; all algorithms use Cutout except ProgressiveNAS.
#  Text: best single SharpSepConvDARTS run has 1.93% validation error (mean 1.98 +/- 0.07).
survey_acc = 98.07
survey_params = 3.6
survey_gpu_days = 0.8
best_single_error = 1.93
sepsconv_mean_error_autoaug = 1.98
sepsconv_error_no_autoaug = 2.45
sharpdarts_error_autoaug = 2.29
sharpdarts_error_no_autoaug = 2.97
sharpdarts_params = 1.98
sharpdarts_gpu_days = 1.8
print(f"100-best_single_error = {100-best_single_error:.2f} (survey 98.07, matches best single run, not mean)")
print(f"SharpSepConvDARTS mean acc with AutoAugment = {100-sepsconv_mean_error_autoaug:.2f}")
print(f"SharpSepConvDARTS acc without AutoAugment = {100-sepsconv_error_no_autoaug:.2f}")
print(f"Survey overstatement vs no-AutoAugment row = {survey_acc-(100-sepsconv_error_no_autoaug):.2f} pp")
print(f"Actual sharpDARTS acc without AutoAugment = {100-sharpdarts_error_no_autoaug:.2f}, with AutoAugment = {100-sharpdarts_error_autoaug:.2f}")
print(f"Survey params/GPU-days {survey_params}M/{survey_gpu_days} match SharpSepConvDARTS, not sharpDARTS {sharpdarts_params}M/{sharpdarts_gpu_days} days")
