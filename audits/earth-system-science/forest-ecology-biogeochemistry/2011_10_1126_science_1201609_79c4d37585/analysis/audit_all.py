import math
import numpy as np

print("=" * 80)
print("1. TABLE 1 AUDIT")
print("=" * 80)

# (mean, unc) for 1990-1999 (10 yr), 2000-2007 (8 yr), 1990-2007 (18 yr)
t1 = {
    "Boreal":           ((0.50, 0.08), (0.50, 0.08), (0.50, 0.08)),
    "Temperate":        ((0.67, 0.08), (0.78, 0.09), (0.72, 0.08)),
    "TropicalIntact":   ((1.33, 0.35), (1.02, 0.47), (1.19, 0.41)),
    "Established":      ((2.50, 0.36), (2.30, 0.49), (2.41, 0.42)),
    "TropicalRegrowth": ((1.57, 0.50), (1.72, 0.54), (1.64, 0.52)),
    "TropicalGrossDef": ((-3.03, 0.49), (-2.82, 0.45), (-2.94, 0.47)),
    "TropicalLUC":      ((-1.46, 0.70), (-1.10, 0.70), (-1.30, 0.70)),
    "GlobalGross":      ((4.07, 0.62), (4.02, 0.73), (4.05, 0.67)),
    "GlobalNet":        ((1.04, 0.79), (1.20, 0.85), (1.11, 0.82)),
}

periods = ["1990-1999", "2000-2007", "1990-2007"]

def quad(*xs):
    return math.sqrt(sum(x*x for x in xs))

print("\n--- Equations 1-4 in Table 1 ---")
for i, p in enumerate(periods):
    print(f"\nPeriod: {p}")
    # Eq 1
    m = t1["Boreal"][i][0] + t1["Temperate"][i][0] + t1["TropicalIntact"][i][0]
    u = quad(t1["Boreal"][i][1], t1["Temperate"][i][1], t1["TropicalIntact"][i][1])
    rm, ru = t1["Established"][i]
    print(f"  Eq1 Established: calc={m:.3f}±{u:.3f} vs rep={rm:.2f}±{ru:.2f} (diff m={m-rm:+.3f}, u={u-ru:+.3f})")
    # Eq 2
    m = t1["TropicalGrossDef"][i][0] + t1["TropicalRegrowth"][i][0]
    u = quad(t1["TropicalGrossDef"][i][1], t1["TropicalRegrowth"][i][1])
    rm, ru = t1["TropicalLUC"][i]
    print(f"  Eq2 TropicalLUC: calc={m:.3f}±{u:.3f} vs rep={rm:.2f}±{ru:.2f} (diff m={m-rm:+.3f}, u={u-ru:+.3f})")
    # Eq 3
    m = t1["Established"][i][0] + t1["TropicalRegrowth"][i][0]
    u = quad(t1["Established"][i][1], t1["TropicalRegrowth"][i][1])
    rm, ru = t1["GlobalGross"][i]
    print(f"  Eq3 GlobalGross: calc={m:.3f}±{u:.3f} vs rep={rm:.2f}±{ru:.2f} (diff m={m-rm:+.3f}, u={u-ru:+.3f})")
    # Eq 4 (via Established + LUC)
    m = t1["Established"][i][0] + t1["TropicalLUC"][i][0]
    u = quad(t1["Established"][i][1], t1["TropicalLUC"][i][1])
    rm, ru = t1["GlobalNet"][i]
    print(f"  Eq4 GlobalNet (Est+LUC): calc={m:.3f}±{u:.3f} vs rep={rm:.2f}±{ru:.2f} (diff m={m-rm:+.3f}, u={u-ru:+.3f})")
    # Eq 4b (via Gross + GrossDef)
    m2 = t1["GlobalGross"][i][0] + t1["TropicalGrossDef"][i][0]
    u2 = quad(t1["GlobalGross"][i][1], t1["TropicalGrossDef"][i][1])
    print(f"  Eq4b GlobalNet (Gross+Def): calc={m2:.3f}±{u2:.3f} vs rep={rm:.2f}±{ru:.2f} (diff m={m2-rm:+.3f}, u={u2-ru:+.3f})")

print("\n--- Time-weighted average (10/18 and 8/18) for 1990-2007 ---")
for name, ((m1, u1), (m2, u2), (m3, u3)) in t1.items():
    wm = (10*m1 + 8*m2) / 18.0
    wu_lin = (10*u1 + 8*u2) / 18.0
    wu_quad = math.sqrt((10*u1)**2 + (8*u2)**2) / 18.0
    print(f"  {name:18s}: wt_mean={wm:6.3f} (rep {m3:6.2f}, diff={wm-m3:+.3f}) | wt_u_lin={wu_lin:.3f}, wt_u_quad={wu_quad:.3f} (rep {u3:.2f})")

print("\n" + "=" * 80)
print("2. TABLE 2 AUDIT")
print("=" * 80)

# Data structure: (name, p1_pools[5], p1_tot, p1_unc, p1_per_area, p2_pools[5], p2_tot, p2_unc, p2_per_area)
# None represents ND or [1]
boreal_rows = [
    ("Asian Russia",    [61, 66, 63, 45, 19], 255, 64, 0.39, [69, 97, 43, 42, 13], 264, 66, 0.39),
    ("European Russia", [37, 10, 22, 36, 41], 146, 37, 0.93, [84, 19, 35, 35, 26], 199, 50, 1.21),
    ("Canada",          [6, -24, 14, 6, 23],  26,  6,  0.11, [-53, 16, 19, 7, 21], 10,  3,  0.04),
    ("European boreal", [13, 0, 3, 38, 11],   65,  16, 1.12, [20, 0, 4, -10, 13],  27,  7,  0.45),
]
boreal_sub = ("Boreal Subtotal", [117, 53, 103, 125, 94], 493, 76, 0.45, [120, 132, 100, 73, 73], 499, 83, 0.44)

temperate_rows = [
    ("United States",   [118, 6, 13, 9, 33],   179, 34, 0.72, [147, 9, 18, 37, 28],  239, 45, 0.94),
    ("Europe",          [117, 2, 8, 81, 24],   232, 58, 1.71, [137, 2, 8, 65, 27],   239, 60, 1.68),
    ("China",           [60, 22, 15, 31, 7],   135, 34, 0.96, [115, 24, 8, 28, 7],   182, 45, 1.22),
    ("Japan",           [24, 9, 0, 19, 2],     54,  13, 2.28, [23, 5, 0, 8, 2],      37,  9,  1.59),
    ("South Korea",     [6, 2, 0, 5, 0],       14,  3,  2.14, [12, 2, 0, 4, 0],      18,  5,  2.86),
    ("Australia",       [17, 0, 10, 15, 8],    50,  12, 0.33, [17, 0, 10, 14, 10],   51,  13, 0.34),
    ("New Zealand",     [1, 0, 0, 1, 5],       7,   2,  0.91, [1, 0, 0, 1, 6],       9,   2,  1.05),
    ("Other countries", [1, 0, 0, 0, 0],       1,   1,  0.07, [2, 0, 0, 0, 0],       3,   1,  0.18),
]
temperate_sub = ("Temperate Subtotal", [345, 42, 46, 160, 80], 673, 78, 0.91, [454, 42, 45, 156, 80], 777, 89, 1.03)

trop_intact_rows = [
    ("TI Asia",     [125, 13, 2, 0, 5],   144, 38,  0.88, [100, 10, 1, 0, 6],  117, 30,  0.90),
    ("TI Africa",   [469, 48, 7, 0, 9],   532, 302, 0.94, [425, 43, 6, 0, 8],  482, 274, 0.94),
    ("TI Americas", [573, 48, 9, 0, 22],  652, 166, 0.77, [345, 45, 5, 0, 23], 418, 386, 0.53),
]
trop_intact_sub = ("TI Subtotal", [1167, 108, 17, 0, 35], 1328, 347, 0.84, [870, 98, 13, 0, 36], 1017, 474, 0.71)

global_sub = ("Global Subtotal (7)", [1630, 204, 166, 286, 209], 2494, 363, 0.73, [1444, 273, 158, 230, 188], 2294, 489, 0.69)

trop_regrowth_rows = [
    ("TR Asia",     [498, 0, 0, 27, 0],  526, 263, 3.52, [564, 0, 0, 29, 0],  593, 297, 3.53),
    ("TR Africa",   [169, 0, 0, 73, 0],  242, 121, 1.48, [188, 0, 0, 83, 0],  271, 135, 1.47),
    ("TR Americas", [694, 0, 0, 112, 0], 807, 403, 4.67, [745, 0, 0, 113, 0], 858, 429, 4.56),
]
trop_regrowth_sub = ("TR Subtotal", [1361, 0, 0, 213, 0], 1574, 496, 3.24, [1497, 0, 0, 226, 0], 1723, 539, 3.19)

all_trop_rows = [
    ("AT Asia",     [623, 13, 2, 27, 5],   670, 266, 2.14, [664, 10, 1, 29, 6],   711, 298, 2.38),
    ("AT Africa",   [638, 48, 7, 73, 9],   774, 325, 1.06, [613, 43, 6, 83, 8],   753, 305, 1.08),
    ("AT Americas", [1267, 48, 9, 112, 22],1458, 436, 1.42, [1090, 45, 5, 113, 23],1276, 577, 1.30),
]
all_trop_sub = ("AT Subtotal", [2529, 108, 17, 213, 35], 2903, 605, 1.40, [2367, 98, 13, 226, 36], 2740, 718, 1.38)

global_tot = ("Global Total (9)", [2991, 204, 166, 498, 209], 4068, 615, 1.04, [2941, 273, 158, 456, 188], 4017, 728, 1.04)

all_rows = (boreal_rows + [boreal_sub] + temperate_rows + [temperate_sub] +
            trop_intact_rows + [trop_intact_sub, global_sub] +
            trop_regrowth_rows + [trop_regrowth_sub] +
            all_trop_rows + [all_trop_sub, global_tot])

print("\n--- Row horizontal sum checks (sum of 5 pools vs Total stock change) ---")
for r in all_rows:
    name, p1, t1v, u1, a1, p2, t2v, u2, a2 = r
    s1 = sum(p1)
    s2 = sum(p2)
    d1 = s1 - t1v
    d2 = s2 - t2v
    area1 = t1v / a1 if a1 else 0
    area2 = t2v / a2 if a2 else 0
    rel1 = u1 / t1v if t1v else 0
    rel2 = u2 / t2v if t2v else 0
    flag = " <<<" if (abs(d1) > 2 or abs(d2) > 2) else ""
    print(f"  {name:20s} | 90s: sum={s1:4d} rep={t1v:4d} (diff={d1:+2d}) relU={rel1:.3f} A={area1:6.1f} | 00s: sum={s2:4d} rep={t2v:4d} (diff={d2:+2d}) relU={rel2:.3f} A={area2:6.1f}{flag}")

def check_group(group_name, rows, sub):
    print(f"\n--- Column sum check: {group_name} ---")
    for idx, label in [(1, "1990-1999"), (5, "2000-2007")]:
        pool_sums = [sum(r[idx][k] for r in rows) for k in range(5)]
        tot_sum = sum(r[idx+1] for r in rows)
        unc_quad = math.sqrt(sum(r[idx+2]**2 for r in rows))
        area_sum = sum(r[idx+1]/r[idx+3] for r in rows)
        sub_pools = sub[idx]
        sub_tot = sub[idx+1]
        sub_unc = sub[idx+2]
        sub_pa = sub[idx+3]
        sub_area = sub_tot / sub_pa
        p_diffs = [pool_sums[k] - sub_pools[k] for k in range(5)]
        print(f"  {label}: pools calc={pool_sums} rep={sub_pools} diffs={p_diffs}")
        print(f"          tot calc={tot_sum} rep={sub_tot} (diff={tot_sum-sub_tot:+d}) | unc_quad={unc_quad:.2f} rep={sub_unc} (diff={unc_quad-sub_unc:+.2f})")
        print(f"          implied area sum={area_sum:.1f} vs sub_area={sub_area:.1f} (tot/area_sum={tot_sum/area_sum:.3f} vs rep_pa={sub_pa:.2f})")

check_group("Boreal", boreal_rows, boreal_sub)
check_group("Temperate", temperate_rows, temperate_sub)
check_group("Tropical Intact", trop_intact_rows, trop_intact_sub)
check_group("Global Subtotal (B+T+TI)", [boreal_sub, temperate_sub, trop_intact_sub], global_sub)
check_group("Tropical Regrowth", trop_regrowth_rows, trop_regrowth_sub)
check_group("All Tropics (rows)", all_trop_rows, all_trop_sub)
check_group("All Tropics (TI+TR)", [trop_intact_sub, trop_regrowth_sub], all_trop_sub)
check_group("Global Total (GlobalSub+TR)", [global_sub, trop_regrowth_sub], global_tot)
check_group("Global Total (B+T+AT)", [boreal_sub, temperate_sub, all_trop_sub], global_tot)

print("\n--- All Tropics row-by-row check (TI + TR == AT) ---")
for ti, tr, at in zip(trop_intact_rows, trop_regrowth_rows, all_trop_rows):
    for idx, label in [(1, "1990-1999"), (5, "2000-2007")]:
        ps = [ti[idx][k] + tr[idx][k] for k in range(5)]
        ts = ti[idx+1] + tr[idx+1]
        uq = quad(ti[idx+2], tr[idx+2])
        pdiff = [ps[k] - at[idx][k] for k in range(5)]
        print(f"  {at[0]:12s} {label}: pdiff={pdiff} tdiff={ts-at[idx+1]:+d} uq={uq:.2f} vs rep={at[idx+2]} (diff={uq-at[idx+2]:+.2f})")

print("\n--- Table 1 vs Table 2 correspondence (Pg = Tg / 1000) ---")
t1_t2_pairs = [
    ("Boreal", t1["Boreal"], boreal_sub),
    ("Temperate", t1["Temperate"], temperate_sub),
    ("TropicalIntact", t1["TropicalIntact"], trop_intact_sub),
    ("Established", t1["Established"], global_sub),
    ("TropicalRegrowth", t1["TropicalRegrowth"], trop_regrowth_sub),
    ("GlobalGross", t1["GlobalGross"], global_tot),
]
for name, t1row, t2row in t1_t2_pairs:
    print(f"  {name:18s}: 90s T1={t1row[0][0]:.2f}±{t1row[0][1]:.2f} vs T2={t2row[2]/1000:.3f}±{t2row[3]/1000:.3f} | 00s T1={t1row[1][0]:.2f}±{t1row[1][1]:.2f} vs T2={t2row[6]/1000:.3f}±{t2row[7]/1000:.3f}")

print("\n" + "=" * 80)
print("3. TABLE 3 AUDIT")
print("=" * 80)
for label, ff, ff_u, luc, luc_u, ts, ts_u, atm, atm_u, oc, oc_u, ter, ter_u, tsk, tsk_u, res, res_u in [
    ("1990-1999", 6.5, 0.4, 1.5, 0.7, 8.0, 0.8, 3.2, 0.1, 2.2, 0.4, 2.5, 0.4, 7.9, 0.6, 0.1, 1.0),
    ("2000-2007", 7.6, 0.4, 1.1, 0.7, 8.7, 0.8, 4.1, 0.1, 2.3, 0.4, 2.3, 0.5, 8.7, 0.7, 0.0, 1.0),
]:
    cs = ff + luc
    cs_u = quad(ff_u, luc_u)
    csk = atm + oc + ter
    csk_u = quad(atm_u, oc_u, ter_u)
    cres = cs - csk
    cres_u_from_rounded = quad(ts_u, tsk_u)
    cres_u_from_components = quad(ff_u, luc_u, atm_u, oc_u, ter_u)
    print(f"  {label}:")
    print(f"    Sources: calc={cs:.2f}±{cs_u:.3f} vs rep={ts:.1f}±{ts_u:.1f}")
    print(f"    Sinks:   calc={csk:.2f}±{csk_u:.3f} vs rep={tsk:.1f}±{tsk_u:.1f}")
    print(f"    Resid:   calc={cres:.2f}±{cres_u_from_rounded:.3f} (comp quad={cres_u_from_components:.3f}) vs rep={res:.1f}±{res_u:.1f}")

print("\n--- Table 3 with unrounded Table 1/2 terrestrial & LUC values ---")
# 90s: LUC = 1.46±0.70, Est = 2.50±0.36 (or 2.494±0.363)
# 00s: LUC = 1.10±0.70, Est = 2.30±0.49 (or 2.294±0.489)
print(f"  90s Sinks unrounded u: {quad(0.1, 0.4, 0.363):.3f}; Resid u: {quad(0.4, 0.70, 0.1, 0.4, 0.363):.3f}")
print(f"  00s Sinks unrounded u: {quad(0.1, 0.4, 0.489):.3f}; Resid u: {quad(0.4, 0.70, 0.1, 0.4, 0.489):.3f}")
