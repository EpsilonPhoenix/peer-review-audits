# Numbers hardcoded from Table 4 (Section 4.3), n = 80 items:
# GPT-4: MEC (k=6) 60.9%, MEC (k=3)+BPC (k=3) 62.5%.
# ChatGPT: MEC (k=6) 55.6%, MEC (k=3)+BPC (k=3) 58.7%.
n = 80
rows = [
    ("GPT-4", 60.9, 62.5),
    ("ChatGPT", 55.6, 58.7),
]
for name, mec6_pct, bpc_pct in rows:
    diff_pp = bpc_pct - mec6_pct
    item_equiv = diff_pp * n / 100
    mec6_items = mec6_pct * n / 100
    bpc_items = bpc_pct * n / 100
    # Closest integer correct-counts (floor and ceil) for each reported percentage.
    import math
    mec6_options = sorted({math.floor(mec6_items), math.ceil(mec6_items)})
    bpc_options = sorted({math.floor(bpc_items), math.ceil(bpc_items)})
    nets = sorted({b - m for b in bpc_options for m in mec6_options if b - m > 0})
    # Best case for significance: every discordant item favours MEC+BPC,
    # so discordant pairs are (d, 0); exact two-sided McNemar p = 2 * 0.5**d.
    best_p = min(1.0, 2 * 0.5 ** max(nets))
    print(f"{name}: MEC(k=6) {mec6_pct}% vs MEC+BPC {bpc_pct}% = {diff_pp:.1f} pp = {item_equiv:.2f} items out of 80")
    print(f"  nearest integer nets (MEC+BPC minus MEC k=6): {nets}; best-case exact McNemar p = {best_p:.2f}")
