"""Verify Table 3 Panel (a) & (b) aggregation identities against Eq. (3.4)-(3.13), Table 1, and Figure 1."""
from __future__ import annotations

import itertools

import numpy as np
import pymupdf
import sympy as sp


def verify_pure_table3_panel_b_contradiction() -> None:
    # Symbolic verification of the two exact identities from Table 1 / Eqs. (3.4)-(3.11)
    p4, p6, p7 = sp.symbols("p4 p6 p7", positive=True)
    a44, a45, a46, a47, a66, a67, a77 = sp.symbols("a44 a45 a46 a47 a66 a67 a77")
    w4 = p4 / (p4 + p6)

    g04 = (a44 + a45 + a46 + a47) / 4
    g06 = (a66 + a67) / 2
    g07 = a77
    g_ov = p4 * g04 + p6 * g06 + p7 * g07
    e0 = p4 * a44 + p6 * a66 + p7 * a77
    t07 = p4 * a47 + p6 * a67 + p7 * a77
    eb0 = w4 * a44 + (1 - w4) * a66
    t06 = w4 * a46 + (1 - w4) * a66

    # Identity 1: e0 + t07 - 2*g_ov == p4 * (a44 + a47 - 2*g04)
    id1_diff = sp.simplify((e0 + t07 - 2 * g_ov) - p4 * (a44 + a47 - 2 * g04))
    assert id1_diff == 0, f"Identity 1 failed: {id1_diff}"

    # Identity 2: t06 - eb0 == w4 * (a46 - a44)
    id2_diff = sp.simplify((t06 - eb0) - w4 * (a46 - a44))
    assert id2_diff == 0, f"Identity 2 failed: {id2_diff}"

    # Plug Table 3 Panel (b) reported entries (exact rounding hypercube +/-0.0005 on EVERY entry):
    eps = 0.0005

    # Bound on p4 purely from Group-Specific row: g_ov = p4*g04 + (1-p4)*g67
    p4_group = [
        (g_ov_v - g67_v) / (g04_v - g67_v)
        for g04_v, g67_v, g_ov_v in itertools.product(
            [-0.044 - eps, -0.044 + eps], [-0.029 - eps, -0.029 + eps], [-0.031 - eps, -0.031 + eps]
        )
    ]
    p4_group_min, p4_group_max = min(p4_group), max(p4_group)

    # Bound on p4 purely from Identity 1: e0 + t07 - 2*g_ov = p4*(a44 + a47 - 2*g04)
    p4_id1 = [
        (e0_v + t07_v - 2 * g_ov_v) / (a44_v + a47_v - 2 * ((a44_v + a45_v + a46_v + a47_v) / 4))
        for e0_v, t07_v, g_ov_v, a44_v, a45_v, a46_v, a47_v in itertools.product(
            [-0.024 - eps, -0.024 + eps],
            [-0.049 - eps, -0.049 + eps],
            [-0.031 - eps, -0.031 + eps],
            [-0.030 - eps, -0.030 + eps],
            [-0.025 - eps, -0.025 + eps],
            [-0.050 - eps, -0.050 + eps],
            [-0.071 - eps, -0.071 + eps],
        )
        if abs((a44_v + a45_v + a46_v + a47_v) / 4 - (-0.044)) <= eps + 1e-12
    ]
    p4_id1_min = min(p4_id1)
    p4_id1_mid = (-0.024 - 0.049 - 2 * (-0.031)) / (-0.030 - 0.071 - 2 * (-0.044))

    assert p4_group_max < p4_id1_min, "Expected disjoint p4 intervals!"

    # Bound on w4 = p4/(p4+p6) purely from Identity 2: t06 - eb0 = w4*(a46 - a44)
    w4_id2 = [
        (t06_v - eb0_v) / (a46_v - a44_v)
        for t06_v, eb0_v, a46_v, a44_v in itertools.product(
            [-0.030 - eps, -0.030 + eps],
            [-0.016 - eps, -0.016 + eps],
            [-0.050 - eps, -0.050 + eps],
            [-0.030 - eps, -0.030 + eps],
        )
    ]
    w4_id2_min, w4_id2_max = min(w4_id2), max(w4_id2)

    # Bound on w4 from eb0 = -0.016 and text p. 30 ATT(2006,2006) = -0.009:
    w4_eb0 = [
        (eb0_v - a66_v) / (a44_v - a66_v)
        for eb0_v, a44_v, a66_v in itertools.product(
            [-0.016 - eps, -0.016 + eps],
            [-0.030 - eps, -0.030 + eps],
            [-0.009 - eps, -0.009 + eps],
        )
    ]
    w4_eb0_min, w4_eb0_max = min(w4_eb0), max(w4_eb0)
    assert w4_eb0_max < w4_id2_min, "Expected disjoint w4 intervals!"

    print("=== Pure Table 3 Panel (b) Algebraic Contradiction (exact +/-0.0005 hypercube) ===")
    print(f"Identity 1 symbolic check: residual = {id1_diff}")
    print(f"Identity 2 symbolic check: residual = {id2_diff}")
    print(f"p4 from Group-Specific row alone:  [{p4_group_min:.4f}, {p4_group_max:.4f}] (mid 0.1333)")
    print(f"p4 from Identity 1 (t=2007):       [{p4_id1_min:.4f}, 1.0000] (mid {p4_id1_mid:.4f})")
    print(f"w4 from eb0 + text ATT(2006,2006): [{w4_eb0_min:.4f}, {w4_eb0_max:.4f}] (mid 0.3333)")
    print(f"w4 from Identity 2 (t=2006):       [{w4_id2_min:.4f}, {w4_id2_max:.4f}] (mid 0.7000)")


def extract_figure1_post_atts(pdf_path: str) -> tuple[dict[tuple[int, int], float], dict[tuple[int, int], float]]:
    doc = pymupdf.open(pdf_path)
    page = doc[28]  # Page 29 (Figure 1)
    drawings = page.get_drawings()

    boxes = [
        d["rect"]
        for d in drawings
        if d.get("color") and abs(d["color"][0] - 0.2) < 0.01 and d["rect"].width > 100 and d["rect"].height > 40
    ]
    boxes.sort(key=lambda r: (round(r.x0, 0), round(r.y0, 0)))
    assert len(boxes) == 6

    att_a: dict[tuple[int, int], float] = {}
    att_b: dict[tuple[int, int], float] = {}

    for bi, b in enumerate(boxes):
        target = att_a if b.x0 < 300 else att_b
        group = [2004, 2006, 2007][bi % 3]

        yticks = sorted({
            round((d["rect"].y0 + d["rect"].y1) / 2, 4)
            for d in drawings
            if d.get("color") and abs(d["color"][0] - 0.2) < 0.01
            and abs(d["rect"].x1 - b.x0) < 3 and d["rect"].width < 5 and d["rect"].height < 0.5
            and b.y0 <= d["rect"].y0 <= b.y1
        })
        xticks = sorted({
            round((d["rect"].x0 + d["rect"].x1) / 2, 4)
            for d in drawings
            if d.get("color") and abs(d["color"][0] - 0.2) < 0.01
            and abs(d["rect"].y0 - b.y1) < 3 and d["rect"].height < 5 and d["rect"].width < 0.5
            and b.x0 <= d["rect"].x0 <= b.x1
        })
        y_top, y_bot = yticks[0], yticks[-1]

        for d in drawings:
            c = d.get("color")
            if not c or not (c[0] < 0.1 and c[2] > 0.7):  # Post-treatment teal bars
                continue
            r = d["rect"]
            if r.x0 >= b.x0 - 1 and r.x1 <= b.x1 + 1 and r.y0 >= b.y0 - 1 and r.y1 <= b.y1 + 1:
                if r.width < 0.5 and r.height > 2:
                    x_mid = (r.x0 + r.x1) / 2
                    yr = 2002 + min(range(len(xticks)), key=lambda j: abs(xticks[j] - x_mid))
                    hi = 0.2 - 0.4 * (r.y0 - y_top) / (y_bot - y_top)
                    lo = 0.2 - 0.4 * (r.y1 - y_top) / (y_bot - y_top)
                    target[(group, yr)] = (hi + lo) / 2
    return att_a, att_b


def compute_all_aggs(att: dict[tuple[int, int], float], p4: float, p6: float, p7: float) -> dict[str, float]:
    w4, w6 = p4 / (p4 + p6), p6 / (p4 + p6)
    g04 = float(np.mean([att[(2004, t)] for t in (2004, 2005, 2006, 2007)]))
    g06 = float(np.mean([att[(2006, 2006)], att[(2006, 2007)]]))
    g07 = att[(2007, 2007)]
    g_ov = p4 * g04 + p6 * g06 + p7 * g07
    e0 = p4 * att[(2004, 2004)] + p6 * att[(2006, 2006)] + p7 * att[(2007, 2007)]
    e1 = w4 * att[(2004, 2005)] + w6 * att[(2006, 2007)]
    e2 = att[(2004, 2006)]
    e3 = att[(2004, 2007)]
    es_ov = float(np.mean([e0, e1, e2, e3]))
    t04 = att[(2004, 2004)]
    t05 = att[(2004, 2005)]
    t06 = w4 * att[(2004, 2006)] + w6 * att[(2006, 2006)]
    t07 = p4 * att[(2004, 2007)] + p6 * att[(2006, 2007)] + p7 * att[(2007, 2007)]
    cal_ov = float(np.mean([t04, t05, t06, t07]))
    eb0 = w4 * att[(2004, 2004)] + w6 * att[(2006, 2006)]
    eb1 = e1
    eb_ov = float(np.mean([eb0, eb1]))
    simple = (4 * p4 * g04 + 2 * p6 * g06 + p7 * g07) / (4 * p4 + 2 * p6 + p7)
    return dict(
        simple=simple, g04=g04, g06=g06, g07=g07, g_ov=g_ov,
        e0=e0, e1=e1, e2=e2, e3=e3, es_ov=es_ov,
        t04=t04, t05=t05, t06=t06, t07=t07, cal_ov=cal_ov,
        eb0=eb0, eb1=eb1, eb_ov=eb_ov,
    )


def main() -> None:
    verify_pure_table3_panel_b_contradiction()

    att_a, att_b = extract_figure1_post_atts("../raw/paper.pdf")
    rep_a = dict(
        simple=-0.052, g04=-0.091, g06=-0.047, g07=-0.028, g_ov=-0.039,
        e0=-0.027, e1=-0.071, e2=-0.125, e3=-0.136, es_ov=-0.090,
        t04=-0.034, t05=-0.071, t06=-0.055, t07=-0.050, cal_ov=-0.052,
        eb0=-0.027, eb1=-0.071, eb_ov=-0.049,
    )
    rep_b = dict(
        simple=-0.033, g04=-0.044, g06=-0.029, g07=-0.029, g_ov=-0.031,
        e0=-0.024, e1=-0.041, e2=-0.050, e3=-0.071, es_ov=-0.046,
        t04=-0.030, t05=-0.025, t06=-0.030, t07=-0.049, cal_ov=-0.033,
        eb0=-0.016, eb1=-0.041, eb_ov=-0.028,
    )

    # Consistent group weights (p4, p6, p7) = (0.110, 0.245, 0.645)
    p4, p6, p7 = 0.110, 0.245, 0.645
    ca = compute_all_aggs(att_a, p4, p6, p7)
    cb = compute_all_aggs(att_b, p4, p6, p7)

    max_err_a = max(abs(ca[k] - rep_a[k]) for k in rep_a)
    max_err_b_other = max(abs(cb[k] - rep_b[k]) for k in rep_b if k not in ("t06", "t07", "cal_ov"))
    assert max_err_a < 0.0005, f"Panel (a) max_err = {max_err_a}"
    assert max_err_b_other <= 0.00055, f"Panel (b) non-calendar max_err = {max_err_b_other}"

    # Unweighted calendar means in Panel (b)
    unw_t06 = float(np.mean([att_b[(2004, 2006)], att_b[(2006, 2006)]]))
    unw_t07 = float(np.mean([att_b[(2004, 2007)], att_b[(2006, 2007)], att_b[(2007, 2007)]]))
    unw_cal_ov = float(np.mean([att_b[(2004, 2004)], att_b[(2004, 2005)], unw_t06, unw_t07]))

    print("\n=== Figure 1 Vector Extraction Cross-Check (p4=0.110, p6=0.245, p7=0.645) ===")
    print(f"Panel (a) all 18 entries max |calc - reported|:           {max_err_a:.5f} (within 0.0005 rounding)")
    print(f"Panel (b) 15 non-calendar entries max |calc - reported|:  {max_err_b_other:.5f} (within 0.0005 rounding)")
    print(f"Panel (b) t=2006: weighted={cb['t06']:+.5f}, reported={rep_b['t06']:+.3f}, diff={cb['t06']-rep_b['t06']:+.5f} (unweighted={unw_t06:+.5f})")
    print(f"Panel (b) t=2007: weighted={cb['t07']:+.5f}, reported={rep_b['t07']:+.3f}, diff={cb['t07']-rep_b['t07']:+.5f} (unweighted={unw_t07:+.5f})")
    print(f"Panel (b) cal_ov: weighted={cb['cal_ov']:+.5f}, reported={rep_b['cal_ov']:+.3f}, diff={cb['cal_ov']-rep_b['cal_ov']:+.5f} (unweighted={unw_cal_ov:+.5f})")

    assert abs(cb["t06"] - rep_b["t06"]) > 0.008
    assert abs(cb["t07"] - rep_b["t07"]) > 0.010
    assert abs(cb["cal_ov"] - rep_b["cal_ov"]) > 0.004
    print("CONFIRMED: Table 3 Panel (b) Calendar Time Effects (t=2006, t=2007, Single) violate Eq. (3.8) / Table 1.")


if __name__ == "__main__":
    main()
