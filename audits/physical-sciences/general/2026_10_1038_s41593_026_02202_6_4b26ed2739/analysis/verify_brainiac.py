# Standalone verification of BrainIAC (Nat. Neurosci. 2026, doi:10.1038/s41593-026-02202-6)
# 1. Time-to-stroke few-shot K=5 MAE (lower is better; Sec. 'Few-shot adaptation analysis')
k5_mae = {"BrainIAC": 69.46, "Scratch": 65.63, "BrainSegFounder": 65.15, "MedicalNet": 85.15}
best_k5 = min(k5_mae, key=k5_mae.get)
print(f"Stroke K=5 MAE (lower=better): {k5_mae}")
print(f"Best model at K=5: {best_k5} ({k5_mae[best_k5]} days)")
print(f"BrainIAC vs BrainSegFounder: {k5_mae['BrainIAC'] - k5_mae['BrainSegFounder']:+.2f} days (WORSE)")
print(f"BrainIAC vs Scratch:         {k5_mae['BrainIAC'] - k5_mae['Scratch']:+.2f} days (WORSE)")

# 2. Curated MRI pool sum (Methods -> Dataset)
seq_counts = {"T1W": 24504, "T2W": 5389, "T2FLAIR": 15372, "T1CE": 3254}
seq_sum = sum(seq_counts.values())
print(f"\nMRI pool stated: 48965 | sum of 4 sequences: {seq_sum} | missing: {48965 - seq_sum}")

# 3. UPENN-GBM overall survival split (Results -> Overall survival vs Fig. 2d / Fig. 4 captions)
print(f"\nUPENN-GBM total: 671, included: 668 | text split: 534 + 134 = {534 + 134}")
print(f"Fig. 2d / Fig. 4a-c captions: 545 + 134 = {545 + 134} (exceeds total 671 by {545 + 134 - 671})")
