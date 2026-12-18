# Table 6 times (seconds): [4]=432, [9]=226, Fast=3.8, Quality=17.
t4, t9, fast, quality = 432, 226, 3.8, 17
ratios = {
    "Fast vs [4]": t4 / fast,
    "Fast vs [9]": t9 / fast,
    "Quality vs [4]": t4 / quality,
    "Quality vs [9]": t9 / quality,
}
for name, r in ratios.items():
    print(f"{name} = {r:.2f}")
print(f"full range = {min(ratios.values()):.2f} to {max(ratios.values()):.2f}")
print("conclusion states range 13 to 59")
