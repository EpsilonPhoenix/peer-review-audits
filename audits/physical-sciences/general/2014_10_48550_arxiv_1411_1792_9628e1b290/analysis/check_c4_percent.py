# Standalone check: are Figure 3's "8% vs 25%" relative percents or percentage points?
# Similar-task base: 0.625 top-1 accuracy (Section 4.1, interpretation 1).
# Man-made/natural bases and final drops are read from Figure 3 top-left markers (n=0 and n=7).
sim_base = 0.625
sim_drop_text = 0.08          # "only 8%" in Section 4.3; bottom axis is in accuracy units (0.00 to -0.30)
nat_base, nat_drop = 0.653, 0.254   # natural target, 449 classes
man_base, man_drop = 0.537, 0.246   # man-made target, 551 classes
print(f"similar: base {sim_base:.3f} - drop {sim_drop_text:.3f} = final {sim_base - sim_drop_text:.3f}; relative drop {sim_drop_text / sim_base * 100:.1f}%")
for label, base, drop in [("natural", nat_base, nat_drop), ("man-made", man_base, man_drop)]:
    print(f"{label}: base {base:.3f} - drop {drop:.3f} = final {base - drop:.3f}; relative drop {drop / base * 100:.1f}%")
mean_base = (nat_base + man_base) / 2
mean_drop = (nat_drop + man_drop) / 2
print(f"dissimilar mean: base {mean_base:.3f}, drop {mean_drop:.3f}, relative drop {mean_drop / mean_base * 100:.1f}%")
print(f"chance levels: 1/449 = {1/449 * 100:.3f}%, 1/551 = {1/551 * 100:.3f}%, difference {abs(1/449 - 1/551) * 100:.3f} percentage points")
print("Conclusion: 0.08 and 0.25 on the bottom-panel axis are accuracy-unit (percentage-point) drops,")
print("not 8% and 25% relative drops; the relative dissimilar drop is larger, so the direction of the claim is unchanged.")
