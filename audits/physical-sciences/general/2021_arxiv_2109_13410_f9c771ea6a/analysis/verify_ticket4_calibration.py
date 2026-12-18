# Standalone verification: what the confidence-filtering numbers do and do
# not show. Paper reports Full Model semantic accuracy at 100/90/80/70%
# pixels kept (most confident): 93.1 / 96.0 / 97.6 / 98.4, mIoU 81.2 / 88.3 /
# 92.5 / 94.3. The text calls this proof the uncertainty estimates are
# "well calibrated". The decomposition below shows the numbers only
# demonstrate a ranking (kept pixels are easier than dropped pixels):
# overall accuracy = coverage*kept_acc + (1-coverage)*dropped_acc.
# Calibration (predicted confidence vs empirical accuracy in confidence
# bins) cannot be recovered from these four aggregate accuracies.
# Numbers hardcoded from the paper. No file reads.
coverage = [1.00, 0.90, 0.80, 0.70]
acc = [93.1, 96.0, 97.6, 98.4]
miou = [81.2, 88.3, 92.5, 94.3]
full_acc = acc[0]
print("coverage kept | semantic Acc on kept pixels | semantic mIoU on kept pixels")
for c, a, m in zip(coverage, acc, miou):
    print(f"  {c:.0%} | {a} | {m}")
# Implied accuracy on the DROPPED pixels at 70% coverage:
# 93.1 = 0.70*98.4 + 0.30*x  ->  x = (93.1 - 68.88)/0.30
dropped_acc_70 = (full_acc - 0.70 * acc[3]) / 0.30
print(f"Implied accuracy on the dropped 30% of pixels at 70% coverage: ({full_acc} - 0.70*{acc[3]})/0.30 = {dropped_acc_70:.2f}%")
print("Kept 98.4% vs dropped ~80.7% shows the entropy ranking separates easy from hard pixels (discrimination).")
print("No per-confidence-bin predicted-vs-empirical accuracy is reported, so calibration is not demonstrated.")
print(f"SELECTIVITY DECOMPOSITION AT 70%: kept=98.4 dropped={dropped_acc_70:.1f} overall=93.1")
