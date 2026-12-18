# Table 2 counts: BMJ 10 justifying of 21; BJHP 26 of 53; SHI 24 of 140.
# Paper reports odds ratios 4.8 (BJHP vs SHI) and 4.5 (BMJ vs SHI).
def odds(justifying, total):
    return justifying / (total - justifying)

or_bjhp_shi = odds(26, 53) / odds(24, 140)
or_bmj_shi = odds(10, 21) / odds(24, 140)
print(f"BJHP odds = 26/27 = {odds(26,53):.4f}")
print(f"SHI odds = 24/116 = {odds(24,140):.4f}")
print(f"BMJ odds = 10/11 = {odds(10,21):.4f}")
print(f"Odds ratio BJHP vs SHI = {or_bjhp_shi:.4f} -> {or_bjhp_shi:.1f} to one decimal (paper reports 4.8)")
print(f"Odds ratio BMJ vs SHI = {or_bmj_shi:.4f} -> {or_bmj_shi:.1f} to one decimal (paper reports 4.5)")
