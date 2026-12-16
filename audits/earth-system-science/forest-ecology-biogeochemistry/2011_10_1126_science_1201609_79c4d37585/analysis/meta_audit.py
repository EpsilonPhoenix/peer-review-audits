"""Independent comprehensive meta-review audit of Pan et al. (2011), Science 10.1126/science.1201609."""
import json
import math
from pathlib import Path

BASE = Path("..")

def to_num(s):
    s = s.replace("‐", "-").replace("–", "-").strip()
    if s in ("ND", "[1]", ""):
        return None
    return float(s)

print("=== 1. TABLE 1 FULL AUDIT ===")
# (mean_90s, unc_90s, mean_00s, unc_00s, mean_all, unc_all)
t1 = {
    "Boreal": (0.50, 0.08, 0.50, 0.08, 0.50, 0.08),
    "Temperate": (0.67, 0.08, 0.78, 0.09, 0.72, 0.08),
    "Tropical_intact": (1.33, 0.35, 1.02, 0.47, 1.19, 0.41),
    "Established": (2.50, 0.36, 2.30, 0.49, 2.41, 0.42),
    "Tropical_regrowth": (1.57, 0.50, 1.72, 0.54, 1.64, 0.52),
    "Tropical_gross_defor": (-3.03, 0.49, -2.82, 0.45, -2.94, 0.47),
    "Tropical_LUC": (-1.46, 0.70, -1.10, 0.70, -1.30, 0.70),
    "Global_gross_sink": (4.07, 0.62, 4.02, 0.73, 4.05, 0.67),
    "Global_net_sink": (1.04, 0.79, 1.20, 0.85, 1.11, 0.82),
}

# Check 1990-2007 weighted average (10 years 1990-1999, 8 years 2000-2007 -> weights 10/18, 8/18)
for k, (m1, u1, m2, u2, mall, uall) in t1.items():
    w_mean = (10*m1 + 8*m2) / 18
    # Uncertainties for 1990-2007: check linear weighted avg vs quadrature weighted avg
    w_unc_lin = (10*u1 + 8*u2) / 18
    w_unc_quad = math.sqrt((10/18 * u1)**2 + (8/18 * u2)**2)
    print(f"{k:22s}: w_mean={w_mean:+.3f} (rep {mall:+.2f}, diff={w_mean-mall:+.4f}) | w_unc_lin={w_unc_lin:.3f}, w_unc_quad={w_unc_quad:.3f} (rep {uall:.2f})")

print("\nTable 1 Equation checks:")
for idx, label in [(0, "1990-1999"), (2, "2000-2007"), (4, "1990-2007")]:
    u_idx = idx + 1
    # Eq 1: Established = Boreal + Temperate + Tropical_intact
    est_m = t1["Boreal"][idx] + t1["Temperate"][idx] + t1["Tropical_intact"][idx]
    est_u = math.sqrt(t1["Boreal"][u_idx]**2 + t1["Temperate"][u_idx]**2 + t1["Tropical_intact"][u_idx]**2)
    # Eq 2: LUC = Gross_defor + Regrowth
    luc_m = t1["Tropical_gross_defor"][idx] + t1["Tropical_regrowth"][idx]
    luc_u = math.sqrt(t1["Tropical_gross_defor"][u_idx]**2 + t1["Tropical_regrowth"][u_idx]**2)
    # Eq 3: Gross_sink = Established + Regrowth
    gs_m = t1["Established"][idx] + t1["Tropical_regrowth"][idx]
    gs_u = math.sqrt(t1["Established"][u_idx]**2 + t1["Tropical_regrowth"][u_idx]**2)
    # Eq 4: Net_sink = Established + LUC
    ns_m = t1["Established"][idx] + t1["Tropical_LUC"][idx]
    ns_u = math.sqrt(t1["Established"][u_idx]**2 + t1["Tropical_LUC"][u_idx]**2)
    print(f"  {label}:")
    print(f"    Eq1 Est : calc={est_m:.2f}±{est_u:.3f} vs rep={t1['Established'][idx]:.2f}±{t1['Established'][u_idx]:.2f}")
    print(f"    Eq2 LUC : calc={luc_m:.2f}±{luc_u:.3f} vs rep={t1['Tropical_LUC'][idx]:.2f}±{t1['Tropical_LUC'][u_idx]:.2f}")
    print(f"    Eq3 GS  : calc={gs_m:.2f}±{gs_u:.3f} vs rep={t1['Global_gross_sink'][idx]:.2f}±{t1['Global_gross_sink'][u_idx]:.2f}")
    print(f"    Eq4 Net : calc={ns_m:.2f}±{ns_u:.3f} vs rep={t1['Global_net_sink'][idx]:.2f}±{t1['Global_net_sink'][u_idx]:.2f}")

print("\n=== 2. TABLE 2 FULL AUDIT ===")
t2 = json.loads((BASE / "parsed/tables/table_2.json").read_text())
# Parse every data row cleanly
rows_parsed = []
section = None
for r in t2["rows"][4:]:
    name = r[0].strip()
    if not r[1].strip():
        section = name
        continue
    # Cols 1,2,3, 4(split into soil, hwp), 5(tot), 6(unc), 7(per_area) for 90s
    # Cols 8,9,10, 11(split into soil, hwp), 12(tot), 13(unc), 14(per_area) for 00s
    s90, h90 = r[4].split()
    s00, h00 = r[11].split()
    rec = {
        "section": section,
        "name": name,
        "90s": {
            "bio": to_num(r[1]), "dw": to_num(r[2]), "lit": to_num(r[3]),
            "soil": to_num(s90), "hwp": to_num(h90),
            "tot": to_num(r[5]), "unc": to_num(r[6]), "per_area": to_num(r[7])
        },
        "00s": {
            "bio": to_num(r[8]), "dw": to_num(r[9]), "lit": to_num(r[10]),
            "soil": to_num(s00), "hwp": to_num(h00),
            "tot": to_num(r[12]), "unc": to_num(r[13]), "per_area": to_num(r[14])
        }
    }
    rows_parsed.append(rec)

print("Row sum checks (5 pools vs Total):")
for rec in rows_parsed:
    for per in ("90s", "00s"):
        d = rec[per]
        pool_vals = [d[k] for k in ("bio", "dw", "lit", "soil", "hwp") if d[k] is not None]
        s = sum(pool_vals)
        diff = s - d["tot"]
        if abs(diff) > 1.5:
            print(f"  LARGE DIFF: {rec['section']} | {rec['name']} ({per}): sum={s}, rep_tot={d['tot']}, diff={diff}")
        elif abs(diff) > 0.5:
            print(f"  rounding ±1: {rec['section']} | {rec['name']} ({per}): sum={s}, rep_tot={d['tot']}, diff={diff}")

print("\nSubtotal column sum and uncertainty quadrature checks:")
from collections import defaultdict
by_sec = defaultdict(list)
for rec in rows_parsed:
    by_sec[rec["section"]].append(rec)

for sec, items in by_sec.items():
    sub = [x for x in items if x["name"] == "Subtotal"]
    if not sub:
        continue
    sub = sub[0]
    members = [x for x in items if x["name"] not in ("Subtotal", "Global Subtotal (7)", "Global Total (9)")]
    print(f"  Section: {sec}")
    for per in ("90s", "00s"):
        for col in ("bio", "dw", "lit", "soil", "hwp", "tot"):
            vals = [m[per][col] for m in members if m[per][col] is not None]
            csum = sum(vals)
            rep = sub[per][col]
            if abs(csum - rep) > 1.5:
                print(f"    COL DIFF {per} {col}: sum={csum}, rep={rep}, diff={csum-rep}")
        # Quadrature uncertainty
        uncs = [m[per]["unc"] for m in members]
        quad = math.sqrt(sum(u**2 for u in uncs))
        rep_u = sub[per]["unc"]
        print(f"    {per} Unc: quad={quad:.2f}, rep={rep_u} (diff={quad-rep_u:+.2f})")

# Check Global Subtotal (7) = Boreal + Temperate + Tropical Intact
gs = next(x for x in rows_parsed if x["name"] == "Global Subtotal (7)")
gt = next(x for x in rows_parsed if x["name"] == "Global Total (9)")
b_sub = next(x for x in by_sec["Boreal (4)"] if x["name"] == "Subtotal")
t_sub = next(x for x in by_sec["Temperate(4)"] if x["name"] == "Subtotal")
ti_sub = next(x for x in by_sec["Tropical Intact"] if x["name"] == "Subtotal")
tr_sub = next(x for x in by_sec["Tropical Regrowth"] if x["name"] == "Subtotal")
at_sub = next(x for x in by_sec["All Tropics (8)"] if x["name"] == "Subtotal")

print("\nGlobal Subtotal (7) check (Boreal + Temp + Trop Intact):")
for per in ("90s", "00s"):
    for col in ("bio", "dw", "lit", "soil", "hwp", "tot"):
        csum = b_sub[per][col] + t_sub[per][col] + ti_sub[per][col]
        rep = gs[per][col]
        if abs(csum - rep) > 1:
            print(f"  DIFF {per} {col}: sum={csum}, rep={rep}")
    q = math.sqrt(b_sub[per]["unc"]**2 + t_sub[per]["unc"]**2 + ti_sub[per]["unc"]**2)
    print(f"  {per} Unc: quad={q:.2f}, rep={gs[per]['unc']}")

print("\nGlobal Total (9) check (Global Subtotal + Trop Regrowth):")
for per in ("90s", "00s"):
    for col in ("bio", "dw", "lit", "soil", "hwp", "tot"):
        csum = gs[per][col] + tr_sub[per][col]
        rep = gt[per][col]
        if abs(csum - rep) > 1:
            print(f"  DIFF {per} {col}: sum={csum}, rep={rep}")
    q = math.sqrt(gs[per]["unc"]**2 + tr_sub[per]["unc"]**2)
    print(f"  {per} Unc: quad={q:.2f}, rep={gt[per]['unc']}")

print("\nAll Tropics (8) check (Tropical Intact + Tropical Regrowth):")
for region in ("Asia", "Africa", "Americas", "Subtotal"):
    ti = next(x for x in by_sec["Tropical Intact"] if x["name"] == region)
    tr = next(x for x in by_sec["Tropical Regrowth"] if x["name"] == region)
    at = next(x for x in by_sec["All Tropics (8)"] if x["name"] == region)
    for per in ("90s", "00s"):
        tot_sum = ti[per]["tot"] + tr[per]["tot"]
        q = math.sqrt(ti[per]["unc"]**2 + tr[per]["unc"]**2)
        if abs(tot_sum - at[per]["tot"]) > 1 or abs(q - at[per]["unc"]) > 1.5:
            print(f"  DIFF {region} {per}: tot {tot_sum} vs {at[per]['tot']}, unc quad {q:.2f} vs {at[per]['unc']}")
        else:
            print(f"  OK {region} {per}: tot {tot_sum} vs {at[per]['tot']}, unc quad {q:.2f} vs {at[per]['unc']}")

print("\n=== 3. IMPLIED AREAS FROM TABLE 2 (tot / per_area) ===")
for rec in rows_parsed:
    a90 = rec["90s"]["tot"] / rec["90s"]["per_area"]
    a00 = rec["00s"]["tot"] / rec["00s"]["per_area"]
    print(f"{rec['section']:18s} | {rec['name']:22s}: A90={a90:7.1f} Mha, A00={a00:7.1f} Mha, pct_chg={(a00-a90)/a90*100:+6.1f}%")

print("\n=== 4. TABLE 3 AUDIT ===")
# 1990-1999: Sources 6.5±0.4 + 1.5±0.7 = 8.0±0.8; Sinks 3.2±0.1 + 2.2±0.4 + 2.5±0.4 = 7.9±0.6; Res = 0.1±1.0
# 2000-2007: Sources 7.6±0.4 + 1.1±0.7 = 8.7±0.8; Sinks 4.1±0.1 + 2.3±0.4 + 2.3±0.5 = 8.7±0.7; Res = 0.0±1.0
for per, ff, luc, ts, atm, oc, ter, tk, res in [
    ("1990-1999", (6.5,0.4), (1.5,0.7), (8.0,0.8), (3.2,0.1), (2.2,0.4), (2.5,0.4), (7.9,0.6), (0.1,1.0)),
    ("2000-2007", (7.6,0.4), (1.1,0.7), (8.7,0.8), (4.1,0.1), (2.3,0.4), (2.3,0.5), (8.7,0.7), (0.0,1.0)),
]:
    ts_m = ff[0]+luc[0]; ts_u = math.sqrt(ff[1]**2+luc[1]**2)
    tk_m = atm[0]+oc[0]+ter[0]; tk_u = math.sqrt(atm[1]**2+oc[1]**2+ter[1]**2)
    r_m = ts_m - tk_m; r_u = math.sqrt(ts_u**2 + tk_u**2)
    r_u_from_rounded = math.sqrt(ts[1]**2 + tk[1]**2)
    print(f"{per}: Sources={ts_m:.1f}±{ts_u:.3f} (rep {ts[0]}±{ts[1]}), Sinks={tk_m:.1f}±{tk_u:.3f} (rep {tk[0]}±{tk[1]}), Res={r_m:.1f}±{r_u:.3f} (from rounded: {r_u_from_rounded:.3f}, rep {res[0]}±{res[1]})")

print("\n=== 5. PROSE CLAIMS & PERCENTAGES AUDIT ===")
# Check all percentages mentioned in text
print("C stock pool shares:")
for name, val, rep_pct in [("soil", 383, 44), ("biomass", 363, 42), ("deadwood", 73, 8), ("litter", 43, 5)]:
    print(f"  {name}: {val}/861 = {val/861*100:.2f}% (rep {rep_pct}%)")
print(f"  Sum of pool pcts: {44+42+8+5}% = 99% (rounding)")
print(f"  Non-biomass pools (soil+dw+lit) stock: {(383+73+43)}/861 = {(383+73+43)/861*100:.2f}% (text p.3 says '60% of the global forest C stock'! Wait: 499/861 = 57.96%!)")

print("\nC stock biome shares and densities:")
# Text p.1-2: 471 (55%) tropical, 272 (32%) boreal, 119 (13%) temperate
# Densities: tropical 242, boreal 239, temperate 155 Mg C ha-1
# Areas in text: tropical 1949 Mha (1392 intact + 557 regrowth), boreal 1135 Mha, temperate 767 Mha
# Sum of areas: 1949 + 1135 + 767 = 3851 Mha (~3.9 billion ha!)
print(f"  Total area from biome areas in text: {1949+1135+767} Mha (text says 3.9 billion ha)")
for name, stock, area, rep_dens, rep_pct in [
    ("tropical", 471, 1949, 242, 55),
    ("boreal", 272, 1135, 239, 32),
    ("temperate", 119, 767, 155, 13),
]:
    calc_dens = stock * 1000 / area  # PgC * 1000 Tg/Pg / Mha = Mg/ha
    print(f"  {name:10s}: {stock}/861={stock/861*100:.2f}% (rep {rep_pct}%), calc_dens={calc_dens:.2f} (rep {rep_dens})")
print(f"  Temperate density vs tropical/boreal: 155/242={155/242*100:.1f}%, 155/239={155/239*100:.1f}% (text says 'about 60%')")

print("\nBiome sink % changes (Table 1 & Table 2):")
print(f"  Temperate T1: (0.78-0.67)/0.67 = {(0.78-0.67)/0.67*100:.2f}%, T2: (777-673)/673 = {(777-673)/673*100:.2f}% (text says +17%)")
print(f"  Tropical intact T1: (1.02-1.33)/1.33 = {(1.02-1.33)/1.33*100:.2f}%, T2: (1017-1328)/1328 = {(1017-1328)/1328*100:.2f}% (text says -23%)")
print(f"  Boreal share of established: 90s={493/2494*100:.1f}%, 00s={499/2294*100:.1f}% (text says 20 and 22%)")
print(f"  European Russia sink increase: (199-146)/146 = {(199-146)/146*100:.2f}% (text says 35%!)")
print(f"  Temperate share of established: 90s={673/2494*100:.1f}%, 00s={777/2294*100:.1f}% (text says 27% and 34%)")
print(f"  US sink increase: (239-179)/179 = {(239-179)/179*100:.2f}% (text says 33%)")
print(f"  Europe temperate biomass increase: (137-117)/117 = {(137-117)/117*100:.2f}% (text says +17%)")
print(f"  China sink increase: (182-135)/135 = {(182-135)/135*100:.2f}% (text says 34%), biomass: 60->115 ({115/60:.2f}x, 'almost doubling')")
print(f"  Tropical intact biomass share of established biomass:")
bio_ti_avg = (10*1167 + 8*870)/18
bio_gs_avg = (10*1630 + 8*1444)/18
print(f"    avg 90-07: TI={bio_ti_avg/1000:.3f} vs GS={bio_gs_avg/1000:.3f} PgC/yr ({bio_ti_avg/bio_gs_avg*100:.1f}%, text says 'about two-thirds ... 1.0 versus 1.5 PgC yr-1')")

print("\nPool shares of global sink (text p.3):")
# "Deadwood, litter, soil, and harvested wood products altogether accounted for 35% of the global sink"
for label, row in [("Global Subtotal (established)", gs), ("Global Total (gross)", gt)]:
    nonbio_90 = row["90s"]["dw"] + row["90s"]["lit"] + row["90s"]["soil"] + row["90s"]["hwp"]
    nonbio_00 = row["00s"]["dw"] + row["00s"]["lit"] + row["00s"]["soil"] + row["00s"]["hwp"]
    tot_90 = row["90s"]["tot"]
    tot_00 = row["00s"]["tot"]
    avg_nonbio = (10*nonbio_90 + 8*nonbio_00)/18
    avg_tot = (10*tot_90 + 8*tot_00)/18
    print(f"  {label}: 90s={nonbio_90/tot_90*100:.1f}%, 00s={nonbio_00/tot_00*100:.1f}%, 90-07={avg_nonbio/avg_tot*100:.1f}%")
    # Soil share
    avg_soil = (10*row["90s"]["soil"] + 8*row["00s"]["soil"])/18
    print(f"    Soil share: 90s={row['90s']['soil']/tot_90*100:.1f}%, 00s={row['00s']['soil']/tot_00*100:.1f}%, 90-07={avg_soil/avg_tot*100:.1f}%")
    # HWP share
    avg_hwp = (10*row["90s"]["hwp"] + 8*row["00s"]["hwp"])/18
    print(f"    HWP share: 90s={row['90s']['hwp']/tot_90*100:.1f}%, 00s={row['00s']['hwp']/tot_00*100:.1f}%, 90-07={avg_hwp/avg_tot*100:.1f}%")

# Boreal deadwood and litter shares
print("  Boreal deadwood share: 90s=", 53/493*100, "%, 00s=", 132/499*100, "% (text says 27% 'over the last decade')")
print("  Boreal litter share: 90s=", 103/493*100, "%, 00s=", 100/499*100, "% (text says 20%)")

print("\nCumulative C sinks 1990-2007 (18 years):")
print(f"  Established: 10*2.50 + 8*2.30 = {10*2.50 + 8*2.30:.2f} PgC (or 18*2.41 = {18*2.41:.2f} PgC; text says ~43 PgC)")
print(f"  Gross (est + regrowth): 10*4.07 + 8*4.02 = {10*4.07 + 8*4.02:.2f} PgC (or 18*4.05 = {18*4.05:.2f} PgC; text says 73 PgC)")
print(f"  Cumulative fossil fuel 1990-2007 from Table 3: 10*6.5 + 8*7.6 = {10*6.5 + 8*7.6:.2f} PgC (text says 126 PgC)")
print(f"  Ratio 73 / 126 = {73/126*100:.2f}% (text says 60%!)")

print("\n=== 6. FIGURE 1 vs TABLE 1 & TABLE 2 CHECK ===")
fig1 = {
    # (90s_fig1, 00s_fig1, 90s_T2_Pg, 00s_T2_Pg)
    "Canada": (0.03, 0.01, 0.026, 0.010),
    "US": (0.18, 0.24, 0.179, 0.239),
    "Europe_temp": (0.23, 0.24, 0.232, 0.239),
    "N_Europe": (0.07, 0.03, 0.065, 0.027),
    "Eur_Russia": (0.15, 0.20, 0.146, 0.199),
    "Asian_Russia": (0.26, 0.26, 0.255, 0.264),
    "China": (0.14, 0.18, 0.135, 0.182),
    "Japan_Korea": (0.07, 0.06, 0.054+0.014, 0.037+0.018),
    "Aust_NZ": (0.06, 0.06, 0.050+0.007, 0.051+0.009),
    "Trop_Amer_intact": (0.65, 0.42, 0.652, 0.418),
    "Trop_Afr_intact": (0.53, 0.48, 0.532, 0.482),
    "Trop_Asia_intact": (0.14, 0.12, 0.144, 0.117),
    "Trop_Amer_regrowth": (0.81, 0.83, 0.807, 0.858),
    "Trop_Afr_regrowth": (0.24, 0.27, 0.242, 0.271),
    "Trop_Asia_regrowth": (0.53, 0.59, 0.526, 0.593),
}
for k, (f90, f00, t90, t00) in fig1.items():
    r90 = round(t90, 2)
    r00 = round(t00, 2)
    flag90 = "MISMATCH!" if abs(f90 - r90) > 0.005 else "ok"
    flag00 = "MISMATCH!" if abs(f00 - r00) > 0.005 else "ok"
    if "MISMATCH" in (flag90, flag00):
        print(f"  {k:20s}: 90s Fig1={f90:.2f} vs T2={t90:.3f} ({flag90}) | 00s Fig1={f00:.2f} vs T2={t00:.3f} ({flag00})")
print("  Tropical regrowth sums in Fig1: 90s=", 0.81+0.24+0.53, "(T1 1.57), 00s=", 0.83+0.27+0.59, "(T1 1.72, T2 1.723)")
print("  Tropical gross defor sums in Fig1: 90s=", 1.51+0.55+0.97, "(T1 3.03), 00s=", 1.37+0.59+0.85, "(T1 2.82)")
