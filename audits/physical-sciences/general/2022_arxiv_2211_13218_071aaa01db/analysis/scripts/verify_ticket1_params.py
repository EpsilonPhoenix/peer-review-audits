# Standalone check of the parameter-count claim for CODA-P-S vs DualPrompt.
# Numbers are trainable/final parameters as % of the ViT backbone, transcribed
# from the paper's appendix results tables:
#   5-task ImageNet-R: DualPrompt 0.5/100.5, CODA-P-S 0.7/100.7
#   10-task CIFAR-100: DualPrompt 0.7/100.7, CODA-P-S 0.6/100.6

settings = {
    "5-task ImageNet-R": {"dual_train": 0.5, "dual_final": 100.5, "s_train": 0.7, "s_final": 100.7},
    "10-task CIFAR-100": {"dual_train": 0.7, "dual_final": 100.7, "s_train": 0.6, "s_final": 100.6},
}

for name, v in settings.items():
    train_diff = v["s_train"] - v["dual_train"]
    train_rel = 100.0 * train_diff / v["dual_train"]
    final_diff = v["s_final"] - v["dual_final"]
    print(
        f"{name}: CODA-P-S trainable {v['s_train']:.1f}% vs DualPrompt {v['dual_train']:.1f}%; "
        f"difference {train_diff:+.2f} percentage points ({train_rel:+.1f}% relative); "
        f"final {v['s_final']:.1f}% vs {v['dual_final']:.1f}% (difference {final_diff:+.2f} points)"
    )
print("Exact match would require both differences to be 0.0; neither setting satisfies this.")
