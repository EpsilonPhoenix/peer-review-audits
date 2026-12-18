"""Standalone RVL-CDIP Table 5 audit. Hardcoded numbers from paper Table 5 / text."""
import math

# Table 5 accuracies (%) in order: text-only (4), Text+Layout MVLM BASE (4),
# MVLM+MDC BASE (2), Text+Layout LARGE (2), Text+Layout+Image BASE (2), baselines (7)
acc = [89.81, 90.06, 89.92, 90.11,
       91.25, 91.48, 91.65, 91.78,
       91.74, 91.78,
       91.88, 91.90,
       94.31, 94.42,
       90.97, 91.11, 92.21, 92.63, 92.77, 93.03, 93.07]
print(f"rows={len(acc)} sum={sum(acc):.2f} (per-model accuracies, not shares; must NOT sum to 100)")

n_test = 40000  # RVL-CDIP test split stated in paper
counts = [round(a / 100 * n_test) for a in acc]
grim_ok = all(abs(a / 100 * n_test - c) < 1e-6 for a, c in zip(acc, counts))
print(f"GRIM on n=40000: all 21 accuracies give integer correct counts: {grim_ok}")
print(f"dataset: 16 classes x 25000 = {16*25000}; splits 320000+40000+40000 = {320000+40000+40000}")

best = 94.42; best_baseline = 93.07; no_image_11m = 91.78; no_image_1m = 91.48; image_1m = 94.31
print(f"headline gap vs best prior baseline: {best-best_baseline:.2f} pp")
print(f"image-modality jump 11M: {best-no_image_11m:.2f} pp; 1M: {image_1m-no_image_1m:.2f} pp")

# Worst-case McNemar bound for paired comparison on same 40,000 test images:
# net discordant = correct-count difference; discordant total is maximal when
# overlap of correct sets is minimal. z_min uses maximal discordant count.
def worst_case_z(p_high_pct, p_low_pct):
    ch, cl = round(p_high_pct/100*n_test), round(p_low_pct/100*n_test)
    net = ch - cl
    # max b+c: a = ch+cl-n (both correct, minimal), b=ch-a, c=cl-a
    a = ch + cl - n_test
    max_disc = (ch - a) + (cl - a)
    return net, max_disc, net / math.sqrt(max_disc)

for hi, lo, label in [(94.42, 93.07, "vs best baseline"), (94.42, 91.78, "vs no-image 11M")]:
    net, md, zmin = worst_case_z(hi, lo)
    print(f"{label}: net correct diff={net}, max discordant={md}, worst-case McNemar z={zmin:.2f} (>1.96)")

# Text+Layout (no image) ceiling vs baselines, for the loose 'single model' sentence
print(f"best Text+Layout 91.90 vs VGG-16 90.97 diff={91.90-90.97:+.2f} pp; vs Stacked CNN Single 91.11 diff={91.90-91.11:+.2f} pp")
print(f"best Text+Layout 91.90 vs Multimodal Ensemble 93.07 diff={91.90-93.07:+.2f} pp (main claim uses +image row, 94.42)")
