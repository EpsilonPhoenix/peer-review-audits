# Standalone stdlib check of Table 2 (Ruvolo & Eaton, ICML 2013) speedup ratios
# New Task speedup = T_max * All Tasks speedup
rows = [
    ("Land Mine",    29,  1350,   39150,  22,   638,   3342,   96918),
    ("Facial Expr.", 21,  1828,   38400, 948, 19900,   8511,  178719),
    ("Syn. Data",   100,  5026,  502600, None, None, 156489,   1.6e6),
    ("London Sch.", 139,  2721,  378219, None, None,  36000,   5.0e6),
]
for name, t, ea, en, oa, on, sa, sn in rows:
    print(f"{name:12s} (T={t:3d}): ELLA ratio={en/ea:6.2f}, STL ratio={sn/sa:6.2f}"
          + (f", OMTL ratio={on/oa:6.2f}" if oa else ""))
print(f"Syn. Data STL expected New Task speedup = 156489 * 100 = {156489*100:.2e} (SD = {17564*100:.2e})")
print("Table 2 reports: 1.6E6 ± 1.8E5 (exact factor-of-10 typo; should be 1.6E7 ± 1.8E6).")
