# Standalone check: reconstructed auxiliary weights for mu_{-2}
# Numbers hardcoded from the paper (no file reads):
# - Cohort sizes derived from Table 1 (Summary Statistics of the HRS Sample), Panel D:
#   Wave 7 N=656, Wave 8 N=404, Wave 9 N=228, Wave 10 N=65
#   => cohort 1 (wave 8): 656-404=252; cohort 2 (wave 9): 404-228=176;
#      cohort 3 (wave 10): 228-65=163; cohort 4 (wave 11): 65.
# - FE specification in the Empirical Illustration: balanced calendar panel
#   t=0,...,4 (waves 7-11), included relative waves l=-3,-2,0,1,2,3,
#   excluded l=-4,-1, no survey weights.
# - Plotted marker values below were read from the figure
#   "Estimated Weights for mu_{-2}" by calibrating marker-center pixel
#   coordinates against its gridlines (0 at the middle gridline,
#   0.2 gridlines); reading error is about +/-0.003 per marker.
import numpy as np

cohort_counts = [252, 176, 163, 65]  # cohorts 1-4, Table 1 Panel D above
included = [-3, -2, 0, 1, 2, 3]       # FE relative-wave indicators

fig = {  # (cohort e, relative wave l) -> plotted weight on CATT_{e,l} in mu_{-2}
    (4, -4): -0.238,
    (3, -3): 0.004, (4, -3): -0.004,
    (2, -2): 0.395, (3, -2): 0.304, (4, -2): 0.304,
    (1, -1): -0.158, (2, -1): -0.293, (3, -1): -0.283, (4, -1): -0.096,
    (1, 0): -0.004, (2, 0): -0.042, (3, 0): 0.016, (4, 0): 0.034,
    (1, 1): 0.024, (2, 1): 0.020, (3, 1): -0.041,
    (1, 2): 0.063, (2, 2): -0.065,
    (1, 3): 0.075,
}

N = sum(cohort_counts)
rows_e, rows_t = [], []
for e, c in enumerate(cohort_counts, start=1):
    for _ in range(c):
        for t in range(5):
            rows_e.append(e)
            rows_t.append(t)
E = np.array(rows_e)
T = np.array(rows_t)
REL = T - E

def double_demean(x):
    # Balanced panel ordered unit-by-unit: exact unit+time FE demeaning.
    if x.ndim == 2:
        X = x.reshape(N, 5, x.shape[1])
        return (X - X.mean(axis=1, keepdims=True) - X.mean(axis=0, keepdims=True)
                + X.mean(axis=(0, 1), keepdims=True)).reshape(-1, x.shape[1])
    X = x.reshape(N, 5)
    return (X - X.mean(axis=1, keepdims=True) - X.mean(axis=0, keepdims=True)
            + X.mean()).reshape(-1)

X = np.zeros((len(E), len(included)))
for j, g in enumerate(included):
    X[:, j] = (REL == g)
Xd = double_demean(X)
j_m2 = included.index(-2)

print("Reconstructed weights vs plotted markers (cohort, l): calc vs fig, diff")
diffs = []
recon = {}
for (e, l), fval in sorted(fig.items(), key=lambda kv: (kv[0][1], kv[0][0])):
    y = ((E == e) & (REL == l)).astype(float)
    beta, *_ = np.linalg.lstsq(Xd, double_demean(y), rcond=None)
    w = beta[j_m2]
    recon[(e, l)] = w
    diffs.append(abs(w - fval))
    print(f"e={e} l={l:+d} calc={w:+.3f} fig={fval:+.3f} diff={w-fval:+.3f}")
print(f"mean_abs_diff={np.mean(diffs):.3f} max_abs_diff={np.max(diffs):.3f} n={len(diffs)}")
print("sums over cohorts by relative wave (reconstructed calc | plotted fig):")
for l in range(-4, 4):
    cs = sum(recon.get((e, l), 0.0) for e in range(1, 5) if (e, l) in recon)
    fs = sum(fig.get((e, l), 0.0) for e in range(1, 5) if (e, l) in fig)
    print(f"l={l:+d} calc_sum={cs:+.3f} fig_sum={fs:+.3f}")
print("key invariants under the stated specification:")
print(f"omega_{{1,3}} calc={recon[(1,3)] if (1,3) in recon else 0.0:+.3f} fig=+0.075")
print(f"omega_{{4,-4}} calc={recon[(4,-4)]:+.3f} fig=-0.238")
print("post-treatment (l>=0) reconstructed weights that are negative:")
for (e, l), w in sorted(recon.items()):
    if l >= 0 and w < -0.01:
        print(f"e={e} l={l:+d} w={w:+.3f}")
