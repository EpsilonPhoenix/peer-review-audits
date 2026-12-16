"""Verify Figure 6 Friedel-pair merging physics, monoclinic counts, and Fig 3/5/6 stoichiometry."""
import numpy as np

print("=" * 70)
print("1. FIGURE 6 POINT GROUP MERGING & FRIEDEL PAIR CHECK")
print("=" * 70)
# Barkley et al. (2011) published in P-62c (point group -62m).
# When reflections are merged in point group -62m (keeping Friedel pairs unmerged,
# i.e. merging only under operations of -62m, NOT adding -I), which of the other
# non-centrosymmetric hexagonal point groups (6mm, -6m2, -62m, 622) still have
# unmerged Friedel pairs?
#
# Wait: what does it mean to have Friedel pairs for a candidate space group G?
# In a candidate point group P_cand, two reflections h and h' are equivalent if
# h' = h R for some R in P_cand.
# A Friedel pair for h is (h, -h). It is a non-trivial (Bijvoet) pair in P_cand
# if -h is NOT equivalent to h under P_cand (i.e. -I is not in P_cand and h is not
# in a centric zone of P_cand).
#
# Now suppose the deposited .hkl file was ALREADY merged in point group P_dep = -62m!
# That means the file contains only ONE representative per P_dep-orbit (keeping
# Friedel mates h and -h separate ONLY when they lie in different P_dep-orbits).
# Wait: in SHELXT, the data are first read from .hkl. For Flack parameter calculation
# by the quotient method, SHELXT needs intensities for BOTH h (or an equivalent in P_cand)
# AND -h (or an equivalent in P_cand) to be present as DISTINCT reflections in the input
# dataset (or for both I(h) and I(-h) to be present)!
# Let's test for general reflection h = (h, k, l) with h,k,l generic (e.g. (1, 2, 3)):
# Given ONLY one representative per P_dep-orbit (say, the asymmetric unit of -62m),
# Wait: when data are merged in P_dep = -62m WITHOUT Friedel merging, BOTH the P_dep-orbit
# of h AND the P_dep-orbit of -h are in the file (as two separate merged reflections,
# I(h) and I(-h), because -I is not in -62m!).
# Wait: what if we check whether P_cand-equivalents of h and -h are equal or distinct?!
# Let's compute the orbits of general h = (1, 2, 3) under all 4 point groups!

R_6 = np.array([[1, -1, 0], [1, 0, 0], [0, 0, 1]])  # 6+ along c
R_3 = R_6 @ R_6                                      # 3+ along c
R_inv = -np.eye(3, dtype=int)
R_2_110 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, -1]]) # 2 along [110] -> wait check!

def gen_pg(gens):
    mats = set()
    queue = []
    for M in gens:
        k = tuple(M.flatten())
        if k not in mats:
            mats.add(k)
            queue.append(M)
    while queue:
        A = queue.pop()
        for k in list(mats):
            B = np.array(k).reshape(3, 3)
            C = A @ B
            kc = tuple(C.flatten())
            if kc not in mats:
                mats.add(kc)
                queue.append(C)
    return [np.array(k).reshape(3, 3) for k in mats]

PG_6mmm = gen_pg([R_6, R_2_110, R_inv])
assert len(PG_6mmm) == 24

# Extract the 4 index-2 non-centrosymmetric hexagonal point groups inside 6/mmm:
# Note: in P63/mmc (No. 194):
#   P6322 -> point group 622 (det = +1)
#   P63mc -> point group 6mm (R[2,2] = +1)
#   P-6m2 -> point group -6m2 (from our previous script: vertical mirrors had normal [1,0,0],[0,1,0],[1,1,0])
#   P-62c -> point group -62m (from our previous script: vertical glides had normal [1,-1,0],[1,0.5,0],[0.5,1,0])
PG_622 = [M for M in PG_6mmm if round(np.linalg.det(M)) == 1]
PG_6mm = [M for M in PG_6mmm if M[2, 2] == 1]

# Vertical mirrors in P63/mmc (e.g. [[-1,1,0],[0,1,0],[0,0,1]]) and m_z = diag(1,1,-1)
R_mz = np.diag([1, 1, -1])
R_vm = np.array([[-1, 1, 0], [0, 1, 0], [0, 0, 1]])  # mirror in 2nd position (in P-6m2)
R_vg = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])   # c-glide plane in 3rd position (in P-62c)
PG_bar6m2 = gen_pg([R_3, R_mz, R_vm])
PG_bar62m = gen_pg([R_3, R_mz, R_vg])

pgs = {
    "6/mmm (P63/mmc)": PG_6mmm,
    "6mm   (P63mc)":   PG_6mm,
    "-6m2  (P-6m2)":   PG_bar6m2,
    "-62m  (P-62c)":   PG_bar62m,
    "622   (P6322)":   PG_622,
}
for name, pg in pgs.items():
    print(f"  {name}: order = {len(pg)}")

# Now! In reciprocal space, symmetry operation R acts on h as h' = h R.
# Suppose the deposited data was merged in point group P_dep = -62m (from Barkley et al. 2011, P-62c)!
# Wait: what does a standard SHELXL / CIF reflection list merged in P-62c (point group -62m) contain?
# Let's check TWO things:
# (A) Take a general h = (1, 2, 3) and its Friedel mate -h = (-1, -2, -3).
#     Orbit of h under P_dep = -62m: O_dep(h) = { h R : R in -62m }.
#     Orbit of -h under P_dep = -62m: O_dep(-h) = { -h R : R in -62m }.
#     Notice: O_dep(h) and O_dep(-h) are DISJOINT sets of size 12, whose union is O_{6/mmm}(h) (size 24)!
# (B) Now look at the TWO orbits of h and -h under a CANDIDATE point group P_cand:
#     O_cand(h) and O_cand(-h) (each of size 12, disjoint, union = O_{6/mmm}(h)).
#     How do O_dep(h) and O_dep(-h) intersect O_cand(h) and O_cand(-h)?!
h = np.array([1, 2, 3])
O_dep_pos = {tuple(h @ R) for R in PG_bar62m}
O_dep_neg = {tuple((-h) @ R) for R in PG_bar62m}
assert len(O_dep_pos) == 12 and len(O_dep_neg) == 12 and O_dep_pos.isdisjoint(O_dep_neg)

print("\nIf deposited reflections contain ONE representative from O_dep(h) and ONE from O_dep(-h),")
print("check whether -O_dep(h) == O_cand(-h) vs split 50/50 across O_cand(h) and O_cand(-h):")
for name, pg in pgs.items():
    if len(pg) == 24:
        continue
    O_c_pos = {tuple(h @ R) for R in pg}
    O_c_neg = {tuple((-h) @ R) for R in pg}
    # How many elements of O_dep_pos fall into O_c_pos vs O_c_neg?
    n_pp = len(O_dep_pos & O_c_pos)
    n_pn = len(O_dep_pos & O_c_neg)
    # Also check: for a specific canonical representative (e.g. h >= 0, k >= 0, l >= 0) vs its Friedel mate (-h,-k,-l):
    # Wait: in a real deposited .hkl merged in P-62c, what is the asymmetric unit of reciprocal space for -62m?
    # In -62m, m_z sends (h,k,l) -> (h,k,-l), so l >= 0!
    # Wait: in -62m, BOTH h=(1,2,3) and (-1,-2,-3) have representatives with l >= 0!
    # Specifically, (-h) @ R_mz = (-1, -2, +3), and via 3-fold rotation, let's see what reps have h>=0, k>=0, l>=0!
    lpos_dep_pos = sorted([v for v in O_dep_pos if v[2] > 0])
    lpos_dep_neg = sorted([v for v in O_dep_neg if v[2] > 0])
    # Check if ALL reflections with h>0, k>0, l>0 in O_dep_pos and O_dep_neg:
    # Wait: for h=(1,2,3), which reflections in O_dep_pos have h>=0, k>=0, l>=0?
    q1_pos = [v for v in O_dep_pos if v[0] >= 0 and v[1] >= 0 and v[2] >= 0]
    q1_neg = [v for v in O_dep_neg if v[0] >= 0 and v[1] >= 0 and v[2] >= 0]
    print(f"  {name}: |O_dep(+) ∩ O_cand(+)| = {n_pp}, |O_dep(+) ∩ O_cand(-)| = {n_pn}")

# WHOA!! Look closely at the asymmetric unit of -62m!
# In -62m (P-62c):
#   (h,k,l) is equivalent to (k,h,l) via R_vg = [[0,1,0],[1,0,0],[0,0,1]]!
#   AND (h,k,l) is equivalent to (h,k,-l) via R_mz = diag(1,1,-1)!
#   So in -62m, the two Friedel orbits O_dep(h) and O_dep(-h) have canonical representatives:
#   Wait: let's print q1_pos and q1_neg!
print("\nRepresentatives with l > 0 in O_{-62m}(1,2,3):")
print("  O_dep(+):", sorted([v for v in O_dep_pos if v[2] > 0]))
print("  O_dep(-):", sorted([v for v in O_dep_neg if v[2] > 0]))

# Now check! Suppose the deposited hkl file (merged in -62m) ONLY contains representatives
# with (h >= 0, k >= 0, l >= 0) — NO, wait: O_dep(+) has (1,2,3) and (2,1,3); what about O_dep(-)?
# Let's see which reflections are in O_dep(-) with l > 0!
# Suppose the deposited hkl file contains ONE representative from O_dep(+) and ONE from O_dep(-),
# e.g., r1 = (1, 2, 3) and r2 = (-1, -2, -3), OR r1 = (1, 2, 3) and r2 = (-1, -2, 3) (which has l > 0!).
# WAIT A SECOND!
# TEST THAT! Suppose the deposited hkl file has r1 = (1, 2, 3) and r2 = (-1, -2, 3) (standard l >= 0 merging in -62m)!
# Are r1 = (1, 2, 3) and r2 = (-1, -2, 3) Friedel opposites in EACH candidate point group?!
print("\nTEST: If deposited file (merged in -62m with l>=0) has r1=(1,2,3) and r2=(-1,-2,3):")
r1 = (1, 2, 3)
r2 = (-1, -2, 3)
assert r1 in O_dep_pos and r2 in O_dep_neg
for name, pg in pgs.items():
    if len(pg) == 24:
        continue
    O_r1 = {tuple(np.array(r1) @ R) for R in pg}
    O_neg_r1 = {tuple((-np.array(r1)) @ R) for R in pg}
    in_same = r2 in O_r1
    in_friedel = r2 in O_neg_r1
    print(f"  {name}: r2 in O_cand(r1)? {in_same:5} | r2 in O_cand(-r1) [Friedel pair]? {in_friedel}")

# ALSO TEST: what if the deposited file has r1=(1,2,3) and r2=(2,1,-3)? No, (2,1,-3) is in O_dep_pos!
# What about ALL pairs (r1, r2) with r1 in O_dep_pos (l>0) and r2 in O_dep_neg (l>0)?
# Notice: if you merge in -62m keeping l>=0 (e.g., hkl with h>=0, k>=0, l>=0? Wait: no (-h,-k,l) has negative h,k).
# Specifically, standard ITC reciprocal asymmetric unit for -62m is:
#   h >= 0, k >= 0, l >= 0 (wait: does that cover BOTH O_dep(+) and O_dep(-)? Let's check!)
# Look at O_dep(+) vs O_dep(-): in O_dep(+), (1,2,3) and (2,1,3) have h>0, k>0, l>0.
# In O_dep(-), (-1,-2,3) has h<0, k<0, l>0; what about (3,-1,3) etc.? None has h>0,k>0,l>0!
# Wait: what about in P63mc (6mm) and P-6m2 (-6m2) and P6322 (622)?
# Look at our result for r1=(1,2,3) and r2=(-1,-2,3)!!
# Let's also test r1=(1,2,3) and r2=(-1,-2,-3) (i.e. keeping Friedel pairs as (h,k,l) and (-h,-k,-l))!
print("\nTEST: If deposited file has r1=(1,2,3) and r2=(-1,-2,-3):")
r2_alt = (-1, -2, -3)
for name, pg in pgs.items():
    if len(pg) == 24:
        continue
    O_r1 = {tuple(np.array(r1) @ R) for R in pg}
    O_neg_r1 = {tuple((-np.array(r1)) @ R) for R in pg}
    print(f"  {name}: r2 in O_cand(r1)? {r2_alt in O_r1:5} | r2 in O_cand(-r1) [Friedel pair]? {r2_alt in O_neg_r1}")

# WAIT A SECOND!! Check ALL 12 possible choices of r2 in O_dep_neg for fixed r1=(1,2,3)!
print("\nCheck ALL r2 in O_{-62m}(-1,-2,-3) for fixed r1=(1,2,3):")
for r2_cand in sorted(O_dep_neg):
    res = {}
    for short, pg in [("6mm", PG_6mm), ("-6m2", PG_bar6m2), ("-62m", PG_bar62m), ("622", PG_622)]:
        O_neg_r1 = {tuple((-np.array(r1)) @ R) for R in pg}
        res[short] = "FP" if r2_cand in O_neg_r1 else "SAME"
    print(f"  r2 = {str(r2_cand):12s} -> {res}")

print("\n" + "=" * 70)
print("2. MONOCLINIC P SPACE GROUP COUNT (Figure 2 & 3)")
print("=" * 70)
# Unique axis b, Laue group 2/m, primitive cell P:
# Point group 2: P2, P21 (2)
# Point group m: Pm, Pc, Pn, Pa (4)  [glide plane perp to b can have glide 0, c/2, (a+c)/2, a/2]
# Point group 2/m: P2/m, P21/m, P2/c, P2/n, P2/a, P21/c, P21/n, P21/a (8)
mono_centro = ['P2/m', 'P21/m', 'P2/c', 'P2/n', 'P2/a', 'P21/c', 'P21/n', 'P21/a']
mono_noncentro = ['P2', 'P21', 'Pm', 'Pc', 'Pn', 'Pa']
print(f"Centrosymmetric monoclinic P (unique axis b): {len(mono_centro)} (Fig 2: 8)")
print(f"Non-centrosymmetric monoclinic P (unique axis b): {len(mono_noncentro)} (Fig 2: 6)")
print(f"Total: {len(mono_centro) + len(mono_noncentro)} (Text: 3 reported + 11 rejected = 14)")
