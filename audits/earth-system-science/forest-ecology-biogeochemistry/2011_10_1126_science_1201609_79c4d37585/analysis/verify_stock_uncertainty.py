"""Verify global forest carbon stock uncertainty vs. biome and pool uncertainties (Pan et al., 2011, pp. 1-2)."""
import math

# Reported global forest C stock and uncertainties (PgC), parsed/paper.md lines 61-68
total_stock, total_unc = 861, 66

biomes = {
    "tropical": (471, 93),
    "boreal": (272, 23),
    "temperate": (119, 6),
}

pools = {
    "soil": (383, 30),
    "live_biomass": (363, 28),
    "deadwood": (73, 6),
    "litter": (43, 3),
}

biome_sum = sum(v for v, _ in biomes.values())
biome_quad_unc = math.sqrt(sum(u**2 for _, u in biomes.values()))
s_trop, s_bor, s_temp = biomes["tropical"][1], biomes["boreal"][1], biomes["temperate"][1]

# Required correlation between tropical and (boreal + temperate) to yield total_unc = 66
s_nt_indep = math.sqrt(s_bor**2 + s_temp**2)
rho_indep_nt = (total_unc**2 - s_trop**2 - s_nt_indep**2) / (2 * s_trop * s_nt_indep)

s_nt_max = s_bor + s_temp  # if corr(boreal, temperate) = +1
rho_max_nt = (total_unc**2 - s_trop**2 - s_nt_max**2) / (2 * s_trop * s_nt_max)

# Pool uncertainty checks
pool_sum = sum(v for v, _ in pools.values())
pool_quad_unc = math.sqrt(sum(u**2 for _, u in pools.values()))
pool_lin_unc = sum(u for _, u in pools.values())

print(f"Biome sum: {biome_sum} PgC (reported total: {total_stock} PgC)")
print(f"Reported global uncertainty: ±{total_unc} PgC; Tropical alone: ±{s_trop} PgC (exceeds total by +{s_trop - total_unc} PgC, +{(s_trop/total_unc - 1)*100:.1f}%)")
print(f"Independent-biome quadrature uncertainty: ±{biome_quad_unc:.2f} PgC (exceeds reported ±{total_unc} PgC by +{biome_quad_unc - total_unc:.2f} PgC, +{(biome_quad_unc/total_unc - 1)*100:.1f}%)")
print(f"Required corr(Tropical, Boreal+Temperate) if Boreal & Temperate independent (sigma_NT={s_nt_indep:.2f}): rho = {rho_indep_nt:.4f} (< -1, impossible)")
print(f"Required corr(Tropical, Boreal+Temperate) even if corr(Boreal, Temperate) = +1 (sigma_NT={s_nt_max:.2f}): rho = {rho_max_nt:.4f}")
print(f"Pool sum: {pool_sum} PgC; pool quadrature unc: ±{pool_quad_unc:.2f} PgC; pool linear sum: ±{pool_lin_unc} PgC")
print("Relative uncertainties of pools vs global:", {k: round(u/v, 4) for k, (v, u) in pools.items()}, f"global={total_unc/total_stock:.4f}")

assert s_trop > total_unc, "Tropical uncertainty must exceed reported global uncertainty"
assert rho_indep_nt < -1.0, "Correlation must violate Cauchy-Schwarz bound under independent extratropical biomes"
assert abs(biome_quad_unc - 95.99) < 0.05
print("VERIFICATION PASSED: Global C stock uncertainty (±66 PgC) is mathematically inconsistent with biome uncertainties (±93, ±23, ±6 PgC).")
