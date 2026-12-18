# Standalone check: small ablation gaps vs sampling scale.
# Numbers hardcoded from the paper's KITTI val car ablation tables (IoU 0.7):
# normalization table: rot+cent 71.5 -> +T-Net 74.3
# loss table: cls-reg 71.8 -> normalized 72.2 -> +corner loss 74.3
# The paper reports one accuracy per setting, with no repeat runs, no
# spread/interval, and no paired discordant counts, so a paired test
# cannot be reconstructed. The unpaired standard-error calculation below
# is only a scale check on how large the gaps are relative to binomial
# sampling noise; it is not a claim that the true effect is zero.
import math

comparisons = [
    ("T-Net on top of rot+cent (Table for normalization)", 71.5, 74.3),
    ("normalized vs plain cls-reg (loss table)", 71.8, 72.2),
    ("corner loss on top of normalized cls-reg (loss table)", 72.2, 74.3),
]

for name, low, high in comparisons:
    p1, p2 = low / 100.0, high / 100.0
    diff_pp = high - low
    n = 1929  # a fixed-validation-set size used elsewhere in the paper; sensitivity only
    se_pp = 100.0 * math.sqrt(p1 * (1 - p1) / n + p2 * (1 - p2) / n)
    required_n = (1.96 ** 2) * (p1 * (1 - p1) + p2 * (1 - p2)) / ((p2 - p1) ** 2)
    print(f"{name}: {low:.1f} -> {high:.1f}, gap={diff_pp:.1f} pp")
    print(f"  unpaired SE at N=1929: {se_pp:.2f} pp, z={diff_pp / se_pp:.2f}, required N/arm for z=1.96: {required_n:.0f}")
