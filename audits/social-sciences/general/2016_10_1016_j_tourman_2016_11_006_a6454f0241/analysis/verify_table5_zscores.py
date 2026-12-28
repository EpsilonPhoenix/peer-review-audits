import math

# Verify Table 5 (p. 27, "Critical Ratios Differences of regression weights")
# z = (b_UK - b_RU) / sqrt(SE_UK^2 + SE_RU^2)
# SE recovered from Table 4 (pp. 25-26) C.R. = b / SE (unstandardized).
rows = [
    ("Holistic Image <- Cognitive Image",    0.498,  12.778,  0.437,  8.368, 0.000),
    ("Holistic Image <- Affective Image",    0.341,  13.262,  0.201,  6.429, 0.000),
    ("Holistic Image <- Conative Image",     0.284,   7.026,  0.466,  9.419, 0.000),
    ("Holistic Image <- CnI_x_PA",          -0.010,  -0.376,  0.008,  0.226, 0.000),
    ("Holistic Image <- Place Attachment",   0.052,   1.943,  0.072,  2.276, 0.000),
    ("Holistic Image <- AI_x_PA",           -0.163,  -3.640, -0.086, -2.278, 0.000),
    ("Holistic Image <- CI_x_PA",           -0.152,  -3.594, -0.117, -2.203, 0.000),
    ("Revisit Intention <- Holistic Image",  0.108,   6.019,  0.108,  2.475, 0.000),
    ("Revisit Intention <- Place Att.",      0.361,  13.615,  0.212,  5.989, 0.000),
    ("Revisit Intention <- HI_x_PA",        -0.086,  -5.454, -0.059, -2.646, 0.000),
    ("Revisit Intention <- Conative Image",  0.219,   5.519,  0.380,  6.514, 0.000),
    ("Revisit Intention <- Cognitive Image", 0.043,   1.139,  0.012,  0.213, 0.000),
    ("Revisit Intention <- Affective Image",-0.017,  -0.658, -0.012, -0.343, 0.000),
]
mismatches = 0
for name, b1, cr1, b2, cr2, z_rep in rows:
    se1 = abs(b1 / cr1)
    se2 = abs(b2 / cr2)
    z_calc = (b1 - b2) / math.sqrt(se1 ** 2 + se2 ** 2)
    flag = " <-- IMPOSSIBLE .000" if abs(z_calc - z_rep) > 0.05 else ""
    if flag:
        mismatches += 1
    print(f"{name:38s}: z_calc={z_calc:+.3f}, z_rep={z_rep:.3f}{flag}")
print(f"Total rows with |z_calc - 0.000| > 0.05: {mismatches} / {len(rows)}")
