# Standalone check for Figure 3 (top-right), "Random, untrained filters".
# Accuracies below are read from the plotted markers in Figure 3.
# The 1000-class base accuracy is 1 - 0.425 = 0.575 (42.5% top-1 error, Training Details).
random_acc = [0.576, 0.492, 0.403, 0.001, 0.019, 0.050, 0.015, 0.015]
chance_1000 = 1 / 1000
base1000 = 1 - 0.425
print(f"chance (1000 classes) = {chance_1000:.4f}")
print(f"1000-class base accuracy = {base1000:.3f}; Figure 3 random-panel n=0 marker = {random_acc[0]:.3f}")
for n, acc in enumerate(random_acc):
    print(f"n={n}: random accuracy {acc:.3f}, drop vs n=0 {random_acc[0] - acc:.3f}, accuracy/chance {acc / chance_1000:.1f}x")
print(f"n=5 minus n=4 = {random_acc[5] - random_acc[4]:+.3f} (non-monotonic)")
rel3 = random_acc[3] - random_acc[0]
print(f"n=3 relative to its base = {rel3:.3f}; bottom-panel axis stops at -0.30")
print(f"excess beyond bottom axis at n=3 = {abs(rel3) - 0.30:.3f}")
print("Figure 3 bottom dissimilar-task drops at n=1,2 are about -0.003 and 0.009 (i.e. ~0), versus random drops 0.084 and 0.173")
