"""Verify Canada biomass and total C flux in Table 2 vs. main text claim ('reduced by half')."""
import json
from pathlib import Path

t2 = json.loads(Path("../parsed/tables/table_2.json").read_text())
canada_row = next(r for r in t2["rows"] if r[0].strip() == "Canada")
boreal_sub = next(r for r in t2["rows"] if r[0].strip() == "Subtotal")

def to_int(s: str) -> int:
    return int(s.replace("‐", "-").replace("–", "-").strip())

bio_90s = to_int(canada_row[1])
dw_90s = to_int(canada_row[2])
lit_90s = to_int(canada_row[3])
soil_90s, hwp_90s = [to_int(x) for x in canada_row[4].split()]
tot_90s = to_int(canada_row[5])
unc_90s = to_int(canada_row[6])

bio_00s = to_int(canada_row[8])
dw_00s = to_int(canada_row[9])
lit_00s = to_int(canada_row[10])
soil_00s, hwp_00s = [to_int(x) for x in canada_row[11].split()]
tot_00s = to_int(canada_row[12])
unc_00s = to_int(canada_row[13])

bio_change = bio_00s - bio_90s
bio_pct = (bio_00s - bio_90s) / bio_90s * 100.0
tot_change = tot_00s - tot_90s
tot_pct = (tot_00s - tot_90s) / tot_90s * 100.0
eco_90s = bio_90s + dw_90s + lit_90s + soil_90s
eco_00s = bio_00s + dw_00s + lit_00s + soil_00s

print(f"Canada 1990-1999: Biomass={bio_90s:+d}, DW={dw_90s:+d}, Litter={lit_90s:+d}, Soil={soil_90s:+d}, HWP={hwp_90s:+d}, Total={tot_90s}±{unc_90s} Tg C yr-1")
print(f"Canada 2000-2007: Biomass={bio_00s:+d}, DW={dw_00s:+d}, Litter={lit_00s:+d}, Soil={soil_00s:+d}, HWP={hwp_00s:+d}, Total={tot_00s}±{unc_00s} Tg C yr-1")
print(f"Biomass change: {bio_90s:+d} -> {bio_00s:+d} Tg C yr-1 (delta = {bio_change:+d} Tg C yr-1, {bio_pct:+.1f}%; sign reversal from sink to large source)")
print(f"Total stock change: {tot_90s} -> {tot_00s} Tg C yr-1 (delta = {tot_change:+d} Tg C yr-1, {tot_pct:+.1f}%)")
print(f"Forest ecosystem excl. HWP: {eco_90s:+d} -> {eco_00s:+d} Tg C yr-1 (sign reversal to net source)")

# Verify Boreal Subtotal biomass consistency confirms -53 (not +3) was used in the subtotal
boreal_rows = [r for r in t2["rows"][5:9]]
sum_bio_90s = sum(to_int(r[1]) for r in boreal_rows)
sum_bio_00s = sum(to_int(r[8]) for r in boreal_rows)
sub_bio_90s = to_int(boreal_sub[1])
sub_bio_00s = to_int(boreal_sub[8])
print(f"Boreal biomass subtotal check: 90s sum={sum_bio_90s} (rep {sub_bio_90s}), 00s sum={sum_bio_00s} (rep {sub_bio_00s})")

assert bio_90s == 6 and bio_00s == -53
assert tot_90s == 26 and tot_00s == 10
assert sum_bio_00s == sub_bio_00s == 120
print("VERIFICATION PASSED: Table 2 Canada biomass reversed from +6 to -53 Tg C yr-1 (-983.3%), contradicting prose 'reduced by half'.")
