import math

# 2023 components and 1-sigma uncertainties (GtC yr-1), Abstract / Table 7 / Sect. 3.9.1
# Sources: EFOS 10.1 +- 0.5, ELUC 1.0 +- 0.7  -> total 11.1 +- 0.9 (printed)
# Sinks:   GATM 5.9 +- 0.2, SOCEAN 2.9 +- 0.4, SLAND 2.3 +- 1.0 -> total 11.1 +- 0.9 (printed in Sect. 3.9.1)
sources_unc = math.sqrt(0.5**2 + 0.7**2)
sinks_unc = math.sqrt(0.2**2 + 0.4**2 + 1.0**2)
print(f"Sources uncertainty sqrt(0.5^2+0.7^2) = {sources_unc:.4f} -> rounds to {sources_unc:.1f} (printed 0.9: correct)")
print(f"Sinks uncertainty sqrt(0.2^2+0.4^2+1.0^2) = {sinks_unc:.4f} -> rounds to {sinks_unc:.1f} (printed 0.9: incorrect)")
# Robustness: even if every sink-component uncertainty were rounded down by 0.05
# (0.15, 0.35, 0.95 instead of 0.2, 0.4, 1.0), quadrature still exceeds 0.9.
sinks_unc_min = math.sqrt(0.15**2 + 0.35**2 + 0.95**2)
print(f"Minimum possible sinks uncertainty (components rounded down by 0.05) = {sinks_unc_min:.4f} "
      f"-> rounds to {sinks_unc_min:.1f}, still not 0.9")
print(f"Central sink total = 5.9+2.9+2.3 = {5.9+2.9+2.3:.1f} GtC yr-1; "
      f"correct uncertainty is about {sinks_unc:.2f} GtC yr-1, not 0.9")
