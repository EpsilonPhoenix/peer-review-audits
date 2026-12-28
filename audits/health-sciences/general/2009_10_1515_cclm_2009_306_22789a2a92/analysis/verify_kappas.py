# Standalone verification of Cohen's kappa (unweighted, linear, quadratic) for Tables 3-5
# Matrices from Simundic et al. (2009), Clin Chem Lab Med 47(11):1361-1365
def kappas(mat):
    n = sum(sum(r) for r in mat)
    k = len(mat)
    rs = [sum(r) for r in mat]
    cs = [sum(mat[i][j] for i in range(k)) for j in range(k)]
    po_u = sum(mat[i][i] for i in range(k)) / n
    pe_u = sum(rs[i] * cs[i] for i in range(k)) / (n * n)
    ku = (po_u - pe_u) / (1.0 - pe_u)
    wl = [[abs(i - j) / (k - 1) for j in range(k)] for i in range(k)]
    kl = 1.0 - sum(wl[i][j] * mat[i][j] / n for i in range(k) for j in range(k)) / sum(wl[i][j] * rs[i] * cs[j] / (n * n) for i in range(k) for j in range(k))
    wq = [[((i - j) / (k - 1)) ** 2 for j in range(k)] for i in range(k)]
    kq = 1.0 - sum(wq[i][j] * mat[i][j] / n for i in range(k) for j in range(k)) / sum(wq[i][j] * rs[i] * cs[j] / (n * n) for i in range(k) for j in range(k))
    return n, rs, cs, ku, kl, kq

t3_printed = [[1642, 27, 0], [5, 27, 7], [0, 1, 1]]
t3_fixed   = [[1642, 27, 0], [5, 21, 7], [0, 1, 1]]
t4 = [[1586, 41, 3], [17, 31, 11], [0, 7, 8]]
t5 = [[1529, 26, 1], [27, 59, 18], [2, 25, 17]]

n3, rs3, cs3, *_ = kappas(t3_printed)
print(f"Table 3 (printed): N={n3} (printed 1704), row1={rs3[1]} (printed 33), col1={cs3[1]} (printed 49)")
for label, mat, rep in [
    ("Table 3 Lipemia (cell 1,1=21)", t3_fixed, 0.555),
    ("Table 4 Icteria", t4, 0.529),
    ("Table 5 Hemolysis", t5, 0.638),
]:
    n, rs, cs, ku, kl, kq = kappas(mat)
    print(f"{label:30s}: N={n}, unwt={ku:.3f}, lin_wt={kl:.3f}, quad_wt={kq:.3f} (reported 'weighted k'={rep:.3f})")
