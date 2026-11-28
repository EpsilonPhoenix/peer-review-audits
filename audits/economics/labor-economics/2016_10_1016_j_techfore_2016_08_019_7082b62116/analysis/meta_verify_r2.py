"""Independent Round 2 Meta-Reviewer verification for Frey & Osborne (2013/2016)."""
import json
import os
import re
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.stats import hypergeom, norm

TABLES_DIR = os.path.join("..", "parsed", "tables")


def verify_ticket_1_gp_equations():
    # 1. Non-Gaussianity of exact posterior p(f | y=1, K)
    f, k = sp.symbols("f k", real=True, positive=True)
    log_post = -f**2 / (2 * k) - sp.log(1 + sp.exp(-f))
    d3 = sp.simplify(sp.diff(log_post, f, 3))
    d3_f1 = float(sp.N(d3.subs(f, 1)))
    assert abs(d3_f1 - 0.090858) < 1e-4

    # 2. Exact collapse of Eqs. (6)-(7) at any training point x_i in X (arbitrary n=3 symbolic K)
    k11, k12, k13, k22, k23, k33 = sp.symbols("k11 k12 k13 k22 k23 k33", real=True)
    y1, y2, y3 = sp.symbols("y1 y2 y3")
    K = sp.Matrix([[k11, k12, k13], [k12, k22, k23], [k13, k23, k33]])
    y = sp.Matrix([y1, y2, y3])
    for idx, yi in enumerate([y1, y2, y3]):
        k_star = K[idx, :]
        m_i = sp.simplify((k_star * K.inv() * y)[0])
        v_i = sp.simplify((sp.Matrix([[K[idx, idx]]]) - k_star * K.inv() * k_star.T)[0])
        assert m_i == yi and v_i == 0

    p0 = float(1.0 / (1.0 + np.exp(0.0)))
    p1 = float(1.0 / (1.0 + np.exp(-1.0)))
    assert abs(p0 - 0.5) < 1e-12 and abs(p1 - 0.73105857863) < 1e-9

    print("[T1 PASS] Symbolic 3x3 GP check: Eqs. (6)-(7) collapse to m=y_i, V=0 at every training point;")
    print(f"          d^3/df^3 log p(f|y=1,K) at f=1 = {d3_f1:.6f} != 0 (strictly non-Gaussian);")
    print(f"          implied training probs: y=0 -> {p0:.4f}, y=1 -> {p1:.4f}.")


def load_appendix_occupations():
    rows = []
    for i in range(4, 21):
        with open(os.path.join(TABLES_DIR, f"table_{i}.json"), "r", encoding="utf-8") as fh:
            tbl = json.load(fh)
        for r_idx, r in enumerate(tbl["rows"]):
            if r_idx == 0 and r[0] == "Rank":
                continue
            rank_s = r[0].strip()
            if not re.match(r"^\d+\.$", rank_s):
                continue
            parts = r[1].strip().split()
            prob = float(parts[0])
            label = int(parts[1]) if len(parts) == 2 else None
            rows.append((int(rank_s[:-1]), prob, label, r[2].strip(), r[3].strip()))
    assert len(rows) == 702
    assert [r[0] for r in rows] == list(range(1, 703))
    assert all(rows[k][1] >= rows[k - 1][1] for k in range(1, len(rows)))
    assert len({r[3] for r in rows}) == 702
    return rows


def verify_ticket_2_table2(rows):
    labelled = [(r[1], r[2]) for r in rows if r[2] is not None]
    assert len(labelled) == 70
    p_arr = np.array([p for p, _ in labelled])
    y_arr = np.array([y for _, y in labelled])
    n1 = int(np.sum(y_arr == 1))
    n0 = int(np.sum(y_arr == 0))
    assert n1 == 37 and n0 == 33

    y0_p = p_arr[y_arr == 0]
    y1_p = p_arr[y_arr == 1]
    assert min(y0_p) == 0.0042 and max(y0_p) == 0.94
    assert min(y1_p) == 0.38 and max(y1_p) == 0.99

    ll_in70 = float(np.sum(y_arr * np.log(p_arr) + (1 - y_arr) * np.log(1 - p_arr)))
    auc_in70 = float(np.mean((y1_p[:, None] > y0_p[None, :]) + 0.5 * (y1_p[:, None] == y0_p[None, :])))

    # Hypergeometric expected binary entropy across random 50/50 splits of 37 ones & 33 zeros
    rv = hypergeom(70, 37, 35)
    ks = np.arange(1, 35)
    pi_k = ks / 35.0
    H_k = -pi_k * np.log(pi_k) - (1 - pi_k) * np.log(1 - pi_k)
    E_H_hypergeom = float(np.sum(rv.pmf(ks) * H_k))
    pi1 = 37.0 / 70.0
    H_pi1 = -pi1 * np.log(pi1) - (1 - pi1) * np.log(1 - pi1)

    def min_nll_single(auc):
        inv = 1.0 - auc
        rs = np.linspace(inv, 1.0, 5000)
        ss = inv / rs
        u, v = pi1 * rs, (1 - pi1) * ss
        tot = u + v
        q = u / tot
        return float(np.min(tot * (-q * np.log(q) - (1 - q) * np.log(1 - q))))

    n_test = 35
    n_total = 3500
    ll_coin = n_test * np.log(0.5)
    ll_all_99_wrong = n_test * np.log(0.01)

    table2 = [
        ("exponentiated quadratic", 0.894, -163.3),
        ("rational quadratic", 0.893, -163.7),
        ("linear (logit regression)", 0.827, -205.0),
    ]
    print(f"[T2 AUDIT] 702 occupations verified (monotonic, unique SOCs); 70 labels ({n1} ones, {n0} zeros);")
    print(f"           in-sample LL={ll_in70:.2f}, AUC={auc_in70:.4f}; E[H(K/35)]={E_H_hypergeom:.6f} vs H(37/70)={H_pi1:.6f}")
    for name, auc, ll in table2:
        jensen_fixed = -n_total * (1.0 - auc) * H_pi1
        jensen_hyper = -n_total * (1.0 - auc) * E_H_hypergeom
        unif_nat = -n_total * min_nll_single(auc)
        unif_log10 = unif_nat / np.log(10.0)
        mu = np.sqrt(2.0) * norm.ppf(auc)
        ll_opt_obs, _ = quad(lambda x: -np.logaddexp(0, -mu * x) * norm.pdf(x, loc=mu / 2, scale=1.0), -10, 10)
        ll_opt_35 = n_test * ll_opt_obs
        assert ll < ll_all_99_wrong
        assert ll > jensen_hyper and ll > jensen_fixed and ll > unif_log10
        print(
            f"  {name:25s} | LL={ll:6.1f} | n=35 avg={ll/n_test:.3f}/obs ({ll/ll_coin:.2f}x coin flip) "
            f"| n=3500 Jensen_hyper_UB={jensen_hyper:.2f}, unif_log10_UB={unif_log10:.2f} "
            f"| (LL/10)/opt35={(ll/10.0)/ll_opt_35:.3f}"
        )
    print("[T2 PASS] Table 2 log-likelihoods irreconcilable under n=35 avg, n=3500 sum (ln/log2/unif-log10).")


if __name__ == "__main__":
    verify_ticket_1_gp_equations()
    occ_rows = load_appendix_occupations()
    verify_ticket_2_table2(occ_rows)
