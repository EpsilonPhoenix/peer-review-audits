# Page 1: stock 861 +/-66 PgC; biomes 471+/-93, 272+/-23, 119+/-6.
import math

total, sig_total = 861, 66
biomes = [471, 272, 119]
sig_biome = [93, 23, 6]  # tropical, boreal, temperate (p. 1)
pools_sig = [30, 28, 6, 3]  # soil, biomass, deadwood, litter (p. 1)
quad = math.sqrt(sum(s * s for s in sig_biome))
sig_nt = math.sqrt(sig_biome[1] ** 2 + sig_biome[2] ** 2)
rho = (sig_total**2 - 93**2 - sig_nt**2) / (2 * 93 * sig_nt)
pool_quad = math.sqrt(sum(s * s for s in pools_sig))
print(f"biome stocks sum={sum(biomes)} vs total {total} PgC")
print(f"biome quadrature sigma={quad:.2f} vs reported 66 PgC")
print(f"excess={quad - 66:.1f} PgC ({(quad / 66 - 1):.1%} higher)")
print(f"tropical alone 93 PgC exceeds global 66 by {93 - 66} PgC")
print(f"sigma(boreal+temperate)={sig_nt:.2f}; required rho={rho:.4f}")
print(f"pool quadrature={pool_quad:.2f}; pool linear sum={sum(pools_sig)}")
print("Conclusion: required rho < -1 is impossible (Cauchy-Schwarz).")
