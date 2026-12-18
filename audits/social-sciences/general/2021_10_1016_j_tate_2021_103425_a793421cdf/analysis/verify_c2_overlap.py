# Standalone check: the job-satisfaction subgroup intervals quoted in the
# Results (country and domain) and what overlap of those intervals can show.
# Hardcoded from Results, Moderator Analysis (Job satisfaction):
#   North America = -.40 [-.48, -.31]; Other Countries = -.41 [-.55, -.26]
#   Tertiary = -.35 [-.65, .05]; Secondary = -.38 [-.50, -.25]; Mixed = -.51 [-.87, .21]
# Table 4 gives k per subgroup (6, 7, 3, 5, 2), so df = k-1 and the
# 97.5% t critical values below are the ones that reproduce these intervals.
# Pure stdlib: convert each interval to Fisher's Z, recover its standard
# error from the interval width, and form a difference interval.
import math

# name, r, lower, upper, t_{.975, k-1}
groups = [
    ("North America (k=6)", -0.40, -0.48, -0.31, 2.571),
    ("Other countries (k=7)", -0.41, -0.55, -0.26, 2.447),
    ("Tertiary (k=3)", -0.35, -0.65, 0.05, 4.303),
    ("Secondary (k=5)", -0.38, -0.50, -0.25, 2.776),
    ("Mixed (k=2)", -0.51, -0.87, 0.21, 12.706),
]
ses = {}
for name, r, lo, hi, tcrit in groups:
    zlo, zhi = math.atanh(lo), math.atanh(hi)
    se = (zhi - zlo) / (2.0 * tcrit)
    ses[name] = (math.atanh(r), se)
    print(f"{name}: r={r} [{lo}, {hi}] width={hi-lo:.2f} "
          f"includes_zero={lo < 0 < hi} implied_SE(Fisher Z)={se:.3f}")

# Overlap of the three domain intervals in r units
print("Domain overlap (Tertiary & Mixed): "
      f"[{max(-0.65, -0.87)}, {min(0.05, 0.21)}]")

# Difference between Tertiary and Mixed subgroup means (independent subgroups)
z_t, se_t = ses["Tertiary (k=3)"]
z_m, se_m = ses["Mixed (k=2)"]
diff = z_t - z_m
se_diff = math.sqrt(se_t ** 2 + se_m ** 2)
print(f"Tertiary minus Mixed (Fisher Z): diff={diff:.3f}, SE={se_diff:.3f}, "
      f"approx. 95% interval for the difference [{diff-1.96*se_diff:.2f}, {diff+1.96*se_diff:.2f}]")
print("Conclusion: these intervals overlap, two domain intervals even include zero, and the")
print("difference interval is wide enough to include large subgroup differences. Overlap of")
print("the intervals therefore does not test, let alone prove, that subgroup effects are equal.")
