# Standalone check: how many of the 14 job-satisfaction studies (Table 2)
# actually have each moderator coded, and do meta-regressions on those
# complete-case subsets reproduce the reported null results?
# Hardcoded from Table 2 (N, Sat-Int r, Age, Experience, %Female) and
# publication years from study citations. '-' in Table 2 is coded None.
# Pure stdlib. DerSimonian-Laird tau from the intercept-only model,
# weighted regression of Fisher's Z on the moderator, standardized beta
# = slope * SD(moderator) / SD(Fisher's Z), two-sided normal p-value.
import math

# (name, N, r, age, experience, pct_female, year)
studies = [
    ("Bukhari & Kamal (2017)", 450, -0.42, 35.84, None, 38.22, 2017),
    ("Chughtai & Zafar (2006)", 125, -0.14, 39.00, 13.00, 34.00, 2006),
    ("Conley & You (2009)", 178, -0.25, None, None, None, 2009),
    ("Conley & You (2014)", 177, -0.45, None, 16.37, None, 2014),
    ("Conley & You (2017)", 2060, -0.48, None, 13.80, 74.80, 2017),
    ("Cross & Billingsley (1994)", 498, -0.33, None, 9.48, 94.10, 1994),
    ("Eldor & Shoshani (2017)", 423, -0.56, 42.47, 16.08, 88.00, 2017),
    ("Hoigaard et al. (2012)", 191, -0.57, 33.70, 3.30, 65.60, 2012),
    ("Jamal & Baba (2001)", 420, -0.42, 42.00, 15.00, 43.00, 2001),
    ("Ladebo (2005)", 165, -0.44, 36.40, 10.00, 74.54, 2005),
    ("Latif et al. (2017)", 210, -0.28, 35.00, None, 100.00, 2017),
    ("Li (2013)", 493, -0.20, None, None, 57.20, 2013),
    ("Litt & Turk (1985)", 291, -0.39, None, None, None, 1985),
    ("Vekeman et al. (2017)", 997, -0.47, 38.16, 12.29, 88.60, 2017),
]
reported = {  # Results, Moderator Analysis (Job satisfaction): beta, p
    "age": (-0.08, 0.81), "pct_female": (-0.26, 0.35),
    "experience": (0.09, 0.75), "year": (-0.24, 0.34),
}
total_n = sum(s[1] for s in studies)
print(f"All Table 2 studies: k={len(studies)}, N={total_n}")

def sd(vals):
    m = sum(vals) / len(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1))

for idx, label in [(3, "age"), (5, "pct_female"), (4, "experience"), (6, "year")]:
    rows = [s for s in studies if s[idx] is not None]
    n_sum = sum(s[1] for s in rows)
    z = [math.atanh(s[2]) for s in rows]
    v = [1.0 / (s[1] - 3) for s in rows]
    x = [float(s[idx]) for s in rows]
    w0 = [1.0 / vi for vi in v]
    mu0 = sum(wi * zi for wi, zi in zip(w0, z)) / sum(w0)
    q = sum(wi * (zi - mu0) ** 2 for wi, zi in zip(w0, z))
    df = len(rows) - 1
    denom = sum(w0) - sum(wi ** 2 for wi in w0) / sum(w0)
    tau2 = max(0.0, (q - df) / denom)
    wr = [1.0 / (vi + tau2) for vi in v]
    # weighted least squares z ~ 1 + x (2x2 normal equations)
    s0 = sum(wr); s1 = sum(wi * xi for wi, xi in zip(wr, x)); s2 = sum(wi * xi * xi for wi, xi in zip(wr, x))
    t0 = sum(wi * zi for wi, zi in zip(wr, z)); t1 = sum(wi * xi * zi for wi, xi, zi in zip(wr, x, z))
    det = s0 * s2 - s1 * s1
    slope = (s0 * t1 - s1 * t0) / det
    se_slope = math.sqrt(s0 / det)
    std_beta = slope * sd(x) / sd(z)
    p_val = math.erfc(abs(slope / se_slope) / math.sqrt(2.0))
    rb, rp = reported[label]
    print(f"{label}: k={len(rows)}/14 studies, N={n_sum}/{total_n} ({100.0*n_sum/total_n:.1f}% of teachers) "
          f"| reproduced standardized beta={std_beta:.2f}, p={p_val:.2f} | paper reports beta={rb}, p={rp}")
print("Conclusion: age/experience/female tests are complete-case analyses on 8-11 studies,")
print("not 14; the paper's Results give no per-test k or N for these meta-regressions.")
