# Exact verification of theme counts, Table 1 vs Results prose, and platform counts
# Paper: Tsao et al. (2021), Lancet Digital Health, PMC7906737

# 1. Results prose theme counts (Sections sec:cesec70, sec:cesec80, sec:cesec90)
prose_themes = {
    "Infodemics": 12,
    "Public attitudes": 48,
    "Mental health": 2,
    "Detection or prediction": 6,
    "Government responses": 6,       # cites refs 23, 27, 28, 29, 30, 31
    "Prevention education videos": 8 # cites refs 24, 25, 26, 46, 47, 48, 49, 50
}
# 2. Table 1 row counts by section header (total study rows = 81)
table1_themes = {
    "Infodemics": 12,
    "Public attitudes": 48,
    "Mental health": 2,
    "Detection or prediction": 6,    # includes Zhu et al (ref 23)
    "Government responses": 8,       # includes Basch24, Basch25, Khatri26 + refs 27-31
    "Prevention education videos": 5 # refs 46-50 only
}
print(f"Results prose theme sum: {sum(prose_themes.values())} (paper total N=81; diff={sum(prose_themes.values())-81:+d})")
print(f"Table 1 theme sum: {sum(table1_themes.values())} (paper total N=81; diff={sum(table1_themes.values())-81:+d})")
for k in prose_themes:
    if prose_themes[k] != table1_themes[k]:
        print(f"  Mismatch in '{k}': prose={prose_themes[k]} vs Table 1={table1_themes[k]}")

# 3. Twitter + Sina Weibo union (Table 1 vs Discussion)
n_twitter = 45
n_weibo = 16
n_both = 1  # Su et al (ref 87): 'Sina Weibo and Twitter'
n_union = n_twitter + n_weibo - n_both
print(f"Twitter={n_twitter}, Sina Weibo={n_weibo}, both={n_both} -> union={n_union}/81 ({n_union/81*100:.1f}%)")
print(f"Discussion reports: 59/81 ({59/81*100:.1f}%) (diff={n_union-59:+d})")
