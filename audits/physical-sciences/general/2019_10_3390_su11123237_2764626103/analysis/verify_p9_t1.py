# Self-contained verification of Table 7 t-values vs significance stars (* p<0.05, ** p<0.01)
# Source: Ghazali et al. (2019), Sustainability 11(12):3237, Table 7 (p. 16)
import math
def norm_p2(z): return math.erfc(abs(z) / math.sqrt(2.0))
rows = [
    ("H3 Full (EG->AC)",    0.065, 0.036, 1.829, "*"),
    ("H10 Full (PN->GP)",  -0.070, 0.045, 1.577, "**"),
    ("H10a Malay (PN->GP)",-0.115, 0.058, 1.976, "*"),
    ("H19 Full (SN->US)",   0.179, 0.071, 2.517, "none"),
    ("H19a Malay (SN->US)", 0.248, 0.130, 1.904, "** (Not Supp.)"),
]
for label, b, se, t_rep, star in rows:
    p2 = norm_p2(t_rep)
    p1 = p2 / 2.0
    print(f"{label:22s}: |b/se|={abs(b)/se:.3f}, t={t_rep:.3f}, p(2t)={p2:.4f}, p(1t)={p1:.4f}, reported={star}")
assert norm_p2(1.577) > 0.10 and norm_p2(2.517) < 0.02 and norm_p2(1.904) > 0.05
print("CONFIRMED: H10 Full (t=1.577, p2=0.115) marked **; H19 Full (t=2.517, p2=0.012) unstarred; H19a (t=1.904) marked **.")
