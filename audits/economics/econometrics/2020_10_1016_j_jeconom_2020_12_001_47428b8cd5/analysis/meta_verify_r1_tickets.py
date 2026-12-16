"""Independent Meta-Reviewer cross-examination script for all three Round 1 tickets."""

import numpy as np
import pymupdf
import sympy as sp
from scipy.optimize import minimize


def check_ticket_1():
    print("=== Cross-Check Ticket 1 (tkt_923265b9d14b): Table 3 Panel (b) Calendar Time Effects ===")
    # Pure algebraic identities using only Table 3 Panel (b)
    p4, p6, p7 = sp.symbols("p4 p6 p7", positive=True)
    a44, a45, a46, a47, a66, a67, a77 = sp.symbols("a44 a45 a46 a47 a66 a67 a77")
    w4 = p4 / (p4 + p6)
    w6 = p6 / (p4 + p6)
    sel4 = (a44 + a45 + a46 + a47) / 4
    sel6 = (a66 + a67) / 2
    sel7 = a77
    selO = p4 * sel4 + p6 * sel6 + p7 * sel7
    es0 = p4 * a44 + p6 * a66 + p7 * a77
    c06 = w4 * a46 + w6 * a66
    c07 = p4 * a47 + p6 * a67 + p7 * a77
    bal0 = w4 * a44 + w6 * a66

    id1_res = sp.simplify((es0 + c07 - 2 * selO) - p4 * (a44 + a47 - 2 * sel4))
    id2_res = sp.simplify((c06 - bal0) - w4 * (a46 - a44))
    assert id1_res == 0 and id2_res == 0

    # Rounding hypercube (+/- 0.0005 on every cell of Table 3 Panel (b)):
    # Id1: lhs = (-0.024) + (-0.049) - 2*(-0.031) = -0.011, in [-0.013, -0.009]
    #      coef = (a44 + a47 - a45 - a46)/2 = (-0.030 - 0.071 + 0.025 + 0.050)/2 = -0.013, in [-0.014, -0.012]
    p4_id1_lo, p4_id1_hi = (-0.009) / (-0.014), min(1.0, (-0.013) / (-0.012))
    # Group-Specific row: selO = p4*sel4 + (1-p4)*sel67 where sel6=sel7=-0.029
    # -0.031 - (-0.029) = p4 * (-0.044 - (-0.029)) => p4 = 0.002 / 0.015 = 0.1333
    # Worst-case over +/- 0.0005: numerator in [0.001, 0.003], denominator in [0.014, 0.016]
    # Exact check with sel6, sel7 in [-0.0295, -0.0285], sel4 in [-0.0445, -0.0435], selO in [-0.0315, -0.0305]
    p4_sel_lo = (0.001) / (0.015)  # (-0.0305 - (-0.0295)) / (-0.0445 - (-0.0295)) = -0.001 / -0.015 = 0.0667
    p4_sel_hi = (0.003) / (0.015)  # (-0.0315 - (-0.0285)) / (-0.0435 - (-0.0285)) = -0.003 / -0.015 = 0.2000
    assert p4_sel_hi < p4_id1_lo
    print(f"  Pure Panel (b) contradiction: p4 in [{p4_sel_lo:.4f}, {p4_sel_hi:.4f}] vs [{p4_id1_lo:.4f}, {p4_id1_hi:.4f}] (DISJOINT)")

    # Independent Figure 1 vector extraction from raw/paper.pdf
    doc = pymupdf.open("../raw/paper.pdf")
    page = doc[28]
    drawings = page.get_drawings()
    blue_bars = []
    for d in drawings:
        col = d.get("color")
        r = d["rect"]
        if col and col[2] > 0.6 and col[0] < 0.2 and r.height > 5 and r.width < 1.5:
            blue_bars.append((r.x0, (r.y0 + r.y1) / 2.0))
    ticks = [d["rect"] for d in drawings if 1.5 < d["rect"].width < 5 and d["rect"].height < 1.0]
    boxes = []
    for d in drawings:
        r = d["rect"]
        if r.width > 150 and 50 < r.height < 100:
            if not any(abs(r.x0 - b.x0) < 2 and abs(r.y0 - b.y0) < 2 for b in boxes):
                boxes.append(r)
    boxes.sort(key=lambda r: (round(r.x0 / 200), r.y0))
    assert len(boxes) == 6
    extracted = []
    for box in boxes:
        bticks = sorted(set(round((t.y0 + t.y1) / 2.0, 4) for t in ticks if abs(t.x1 - box.x0) < 3 and box.y0 <= t.y0 <= box.y1))
        assert len(bticks) == 5
        m, c = np.polyfit(bticks, [0.2, 0.1, 0.0, -0.1, -0.2], 1)
        bars = sorted([b for b in blue_bars if box.x0 <= b[0] <= box.x1 and box.y0 <= b[1] <= box.y1], key=lambda b: b[0])
        extracted.append([float(m * b[1] + c) for b in bars])

    a = dict(zip(["a44", "a45", "a46", "a47"], extracted[0]))
    a.update(zip(["a66", "a67"], extracted[1]))
    a["a77"] = extracted[2][0]
    b = dict(zip(["a44", "a45", "a46", "a47"], extracted[3]))
    b.update(zip(["a66", "a67"], extracted[4]))
    b["a77"] = extracted[5][0]

    p4v, p6v, p7v = 0.110, 0.245, 0.645
    w4v, w6v = p4v / (p4v + p6v), p6v / (p4v + p6v)
    c06_w = w4v * b["a46"] + w6v * b["a66"]
    c07_w = p4v * b["a47"] + p6v * b["a67"] + p7v * b["a77"]
    cO_w = (b["a44"] + b["a45"] + c06_w + c07_w) / 4.0
    c06_u = (b["a46"] + b["a66"]) / 2.0
    c07_u = (b["a47"] + b["a67"] + b["a77"]) / 3.0
    cO_u = (b["a44"] + b["a45"] + c06_u + c07_u) / 4.0
    print(f"  Figure 1 Panel (b) weighted:   c06={c06_w:.5f} (rep -0.030), c07={c07_w:.5f} (rep -0.049), cO={cO_w:.5f} (rep -0.033)")
    print(f"  Figure 1 Panel (b) unweighted: c06={c06_u:.5f}, c07={c07_u:.5f}, cO={cO_u:.5f}")
    assert abs(c06_w - (-0.030)) > 0.007 and abs(c07_w - (-0.049)) > 0.010
    assert abs(c06_u - (-0.030)) < 0.0005 and abs(c07_u - (-0.049)) < 0.0005 and abs(cO_u - (-0.033)) < 0.0005


def check_ticket_2():
    print("\n=== Cross-Check Ticket 2 (tkt_6bda6b6c427c): M^{dr,nev,2} Quotient Rule Error ===")
    rng = np.random.default_rng(12345)
    n, R = 2000, 600
    atts, vt, vp, m2t_all, m2p_all = [], [], [], [], []
    for _ in range(R):
        X = rng.uniform(-1.0, 1.0, size=n)
        p_true = 1.0 / (1.0 + np.exp(-(-1.2 + 0.8 * X)))
        G = rng.binomial(1, p_true)
        C = 1 - G
        dY = 2.0 + 3.0 * (X**2) + 1.0 * G + rng.normal(0.0, 1.0, size=n)
        Z = np.column_stack([np.ones(n), X])
        res = minimize(
            lambda pi: np.sum(np.logaddexp(0, Z @ pi) - G * (Z @ pi)),
            np.zeros(2),
            jac=lambda pi: Z.T @ (1.0 / (1.0 + np.exp(-(Z @ pi))) - G),
            method="BFGS",
        )
        p_hat = 1.0 / (1.0 + np.exp(-(Z @ res.x)))
        beta_hat = np.linalg.lstsq(Z[C == 1], dY[C == 1], rcond=None)[0]
        Delta = dY - Z @ beta_hat
        w_t = G / np.mean(G)
        A = p_hat * C / (1.0 - p_hat)
        w_c = A / np.mean(A)
        atts.append(np.mean((w_t - w_c) * Delta))
        H_ps = (Z.T * (p_hat * (1.0 - p_hat))) @ Z / n
        l_ps = np.linalg.solve(H_ps, (Z * (G - p_hat)[:, None]).T).T
        H_or = (Z.T * C) @ Z / n
        l_or = np.linalg.solve(H_or, (Z * (C * Delta)[:, None]).T).T
        psi_t = w_t * (Delta - np.mean(w_t * Delta))
        psi_c = w_c * (Delta - np.mean(w_c * Delta))
        M1 = np.mean((w_t - w_c)[:, None] * Z, axis=0)
        alpha_ps = C / (((1.0 - p_hat) ** 2) * np.mean(A))
        p_dot = (p_hat * (1.0 - p_hat))[:, None] * Z
        M2_true = np.mean((alpha_ps * Delta)[:, None] * p_dot, axis=0) - np.mean(w_c * Delta) * np.mean(alpha_ps[:, None] * p_dot, axis=0)
        M2_paper = np.mean((alpha_ps * Delta)[:, None] * p_dot, axis=0) - np.mean((alpha_ps * w_c * Delta)[:, None] * p_dot, axis=0)
        vt.append(np.mean((psi_t - psi_c - l_or @ M1 - l_ps @ M2_true) ** 2))
        vp.append(np.mean((psi_t - psi_c - l_or @ M1 - l_ps @ M2_paper) ** 2))
        m2t_all.append(M2_true)
        m2p_all.append(M2_paper)
    emp = n * np.var(atts, ddof=1)
    mt, mp = float(np.mean(vt)), float(np.mean(vp))
    print(f"  Emp n*Var(ATT_hat)={emp:.4f}, True IF Var={mt:.4f} ({mt/emp:.3f}x), Paper IF Var={mp:.4f} ({mp/emp:.3f}x)")
    print(f"  Mean M2_true={np.mean(m2t_all, axis=0)}, Mean M2_paper={np.mean(m2p_all, axis=0)}")
    assert abs(mt / emp - 1.0) < 0.15 and mp / emp > 1.5


def check_ticket_3():
    print("\n=== Cross-Check Ticket 3 (tkt_18f2144464a7): Appendix B w^{comp}_{ny}(a,b,s) & Theorem B.1(ii) ===")
    mu2, mu3, mu_inf, tau = sp.symbols("mu2 mu3 mu_inf tau")
    # G in {2, 3, inf} equally likely (never-treated exists => Assumption 6 holds strictly for all t in {2,3}).
    # Parallel trends with E[Y_t(0)|G=g] = mu_g, ATT(2,3) = tau.
    # For g=2, t=3, delta=0: b_post = 3, b_pre = 1, s = 3.
    # Treated difference: E[Y|G=2,T=3] - E[Y|G=2,T=1] = (mu2 + tau) - mu2 = tau.
    treat_diff = (mu2 + tau) - mu2
    # Paper's w^{comp}_{ny}(a,b,s) uses (1 - D_b)(1 - G_a):
    # At b=3: (1-D_3)(1-G_2) = 1{G=inf} -> mean mu_inf
    # At b=1: (1-D_1)(1-G_2) = 1{G in {3,inf}} -> mean (mu3 + mu_inf)/2
    comp_post_paper = mu_inf
    comp_pre_paper = (mu3 + mu_inf) / 2
    att_ipw_paper = sp.simplify(treat_diff - (comp_post_paper - comp_pre_paper))
    # DR with exact m^{rc,ny}_{3,3} = m^{rc,ny}_{3,1} = mu_inf:
    # OR term = tau; treat aug = 0; comp aug = -[ (mu_inf - mu_inf) - ((mu3 + mu_inf)/2 - mu_inf) ] = (mu3 - mu_inf)/2
    att_dr_paper = sp.simplify(tau - ((mu_inf - mu_inf) - (comp_pre_paper - mu_inf)))
    # Fixed weight using (1 - D_s)(1 - G_a) = 1{G=inf} at both b=3 and b=1:
    att_ipw_fixed = sp.simplify(treat_diff - (mu_inf - mu_inf))
    att_dr_fixed = sp.simplify(tau - ((mu_inf - mu_inf) - (mu_inf - mu_inf)))
    print(f"  Paper IPW_rc = {att_ipw_paper}, Paper DR_rc = {att_dr_paper} (bias = {sp.simplify(att_dr_paper - tau)})")
    print(f"  Fixed IPW_rc = {att_ipw_fixed}, Fixed DR_rc = {att_dr_fixed}")
    assert sp.simplify(att_ipw_paper - tau) == (mu3 - mu_inf) / 2
    assert sp.simplify(att_dr_paper - tau) == (mu3 - mu_inf) / 2
    assert att_ipw_fixed == tau and att_dr_fixed == tau


if __name__ == "__main__":
    check_ticket_1()
    check_ticket_2()
    check_ticket_3()
    print("\nALL THREE R1 TICKETS INDEPENDENTLY CONFIRMED.")
