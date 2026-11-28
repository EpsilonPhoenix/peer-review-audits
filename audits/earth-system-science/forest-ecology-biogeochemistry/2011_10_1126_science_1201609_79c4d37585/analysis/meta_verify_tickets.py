"""Independent Round 2 Meta-Reviewer verification script for tkt_d712e5dc1b68 and tkt_1641588ca058."""
import json
import math
from pathlib import Path

BASE = Path("..")
t2 = json.loads((BASE / "parsed/tables/table_2.json").read_text())

def to_int(s: str) -> int:
    return int(s.replace("‐", "-").replace("–", "-").strip())

print("=== TICKET 1 (tkt_d712e5dc1b68): Global C stock uncertainty vs biome & pool uncertainties ===")
G_val, G_u = 861, 66
T_val, T_u = 471, 93
B_val, B_u = 272, 23
M_val, M_u = 119, 6

biome_quad = math.sqrt(T_u**2 + B_u**2 + M_u**2)
nt_indep = math.sqrt(B_u**2 + M_u**2)
rho_indep = (G_u**2 - T_u**2 - nt_indep**2) / (2 * T_u * nt_indep)
nt_max = B_u + M_u
rho_max = (G_u**2 - T_u**2 - nt_max**2) / (2 * T_u * nt_max)

# Adversarial check: could a 1-sigma vs 1.96-sigma / 2-sigma mismatch explain 66?
quad_trop_half = math.sqrt((T_u / 2)**2 + B_u**2 + M_u**2)
quad_trop_196 = math.sqrt((T_u / 1.96)**2 + B_u**2 + M_u**2)
quad_all_196 = biome_quad / 1.96
quad_all_2 = biome_quad / 2.0

# Pool uncertainties
pools = [(383, 30), (363, 28), (73, 6), (43, 3)]
pool_quad = math.sqrt(sum(u**2 for _, u in pools))
pool_lin = sum(u for _, u in pools)

print(f"Reported global: {G_val} ± {G_u} PgC ({G_u/G_val*100:.2f}%)")
print(f"Biomes: Tropical {T_val}±{T_u}, Boreal {B_val}±{B_u}, Temperate {M_val}±{M_u} (sum={T_val+B_val+M_val})")
print(f"Biome quadrature: ±{biome_quad:.2f} PgC (+{(biome_quad/G_u - 1)*100:.1f}% vs ±{G_u})")
print(f"Required rho(T, B+M): {rho_indep:.4f} (indep B,M; impossible < -1), {rho_max:.4f} (even if corr(B,M)=+1)")
print(f"Scale-factor counter-tests: T/2->±{quad_trop_half:.2f}, T/1.96->±{quad_trop_196:.2f}, all/1.96->±{quad_all_196:.2f}, all/2->±{quad_all_2:.2f} (none matches ±66)")
print(f"Pools: quadrature=±{pool_quad:.2f} PgC, linear sum=±{pool_lin} PgC")

# Confirm quadrature is used across Table 2 subtotals
boreal_rows = t2["rows"][5:9]
boreal_sub = t2["rows"][9]
q_b90 = math.sqrt(sum(to_int(r[6])**2 for r in boreal_rows))
q_b00 = math.sqrt(sum(to_int(r[13])**2 for r in boreal_rows))
assert abs(q_b90 - to_int(boreal_sub[6])) < 1.0 and abs(q_b00 - to_int(boreal_sub[13])) < 1.0
assert T_u > G_u and rho_indep < -1.0

print("\n=== TICKET 2 (tkt_1641588ca058): Canada biomass flux reversal vs 'reduced by half' ===")
row_map = {r[0].strip(): r for r in t2["rows"][5:] if r[1].strip()}
can = row_map["Canada"]
eur_b = row_map["European boreal (5)"]
ar = row_map["Asian Russia"]
er = row_map["European Russia"]
b_sub = t2["rows"][9]

c_bio_90, c_dw_90, c_lit_90 = to_int(can[1]), to_int(can[2]), to_int(can[3])
c_soil_90, c_hwp_90 = [to_int(x) for x in can[4].split()]
c_tot_90 = to_int(can[5])

c_bio_00, c_dw_00, c_lit_00 = to_int(can[8]), to_int(can[9]), to_int(can[10])
c_soil_00, c_hwp_00 = [to_int(x) for x in can[11].split()]
c_tot_00 = to_int(can[12])

eb_bio_90, eb_tot_90 = to_int(eur_b[1]), to_int(eur_b[5])
eb_bio_00, eb_tot_00 = to_int(eur_b[8]), to_int(eur_b[12])

# Horizontal and vertical checks confirming -53 is exact
horiz_00 = c_bio_00 + c_dw_00 + c_lit_00 + c_soil_00 + c_hwp_00
vert_bio_00 = to_int(ar[8]) + to_int(er[8]) + c_bio_00 + eb_bio_00
sub_bio_00 = to_int(b_sub[8])

print(f"Canada 1990-1999: bio={c_bio_90:+d}, dw={c_dw_90:+d}, lit={c_lit_90:+d}, soil={c_soil_90:+d}, hwp={c_hwp_90:+d}, tot={c_tot_90}")
print(f"Canada 2000-2007: bio={c_bio_00:+d}, dw={c_dw_00:+d}, lit={c_lit_00:+d}, soil={c_soil_00:+d}, hwp={c_hwp_00:+d}, tot={c_tot_00} (horiz sum={horiz_00})")
print(f"Canada biomass change: {c_bio_90:+d} -> {c_bio_00:+d} Tg C yr-1 (delta={c_bio_00 - c_bio_90:+d}, {(c_bio_00 - c_bio_90)/c_bio_90*100:+.1f}%)")
print(f"Canada total change: {c_tot_90} -> {c_tot_00} Tg C yr-1 ({(c_tot_00 - c_tot_90)/c_tot_90*100:+.1f}%)")
print(f"Canada ecosystem excl. HWP: {c_bio_90+c_dw_90+c_lit_90+c_soil_90:+d} -> {c_bio_00+c_dw_00+c_lit_00+c_soil_00:+d} Tg C yr-1")
print(f"Boreal biomass subtotal 2000-2007: {to_int(ar[8])}+{to_int(er[8])}+({c_bio_00})+{eb_bio_00} = {vert_bio_00} (reported {sub_bio_00})")
print(f"European boreal contrast: biomass {eb_bio_90} -> {eb_bio_00} (+{(eb_bio_00-eb_bio_90)/eb_bio_90*100:.1f}%), total {eb_tot_90} -> {eb_tot_00} ({(eb_tot_00-eb_tot_90)/eb_tot_90*100:.1f}%)")

assert horiz_00 == c_tot_00 == 10
assert vert_bio_00 == sub_bio_00 == 120
assert eb_bio_00 > eb_bio_90 and eb_tot_00 < eb_tot_90
print("\nALL META-REVIEW VERIFICATION CHECKS PASSED.")
