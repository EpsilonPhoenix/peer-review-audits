"""Comprehensive mathematical and crystallographic audit of Sheldrick (2015) SHELXT."""
import itertools
import math
import numpy as np
import sympy as sp

print("=" * 70)
print("1. SYSTEMATIC ABSENCES: I222 vs I212121, and Pmmn vs Pmn21 orientations")
print("=" * 70)

# Check Pmmn (No. 59) vs orientations of Pmn21 (No. 31)
# In orthorhombic P:
# A mirror m perp to axis i gives NO absences.
# A 2_1 screw along axis i gives absences along axis i only (e.g. h00: h=2n for a).
# An n-glide perp to axis i gives absences in the zone perp to i (e.g. hk0: h+k=2n for c).
# Notice: hk0: h+k=2n IMPLIES h00: h=2n AND 0k0: k=2n!
# For Pmmn: m perp a, m perp b, n perp c -> absences: hk0: h+k=2n (implies h00: h=2n, 0k0: k=2n).
# For Pmn21 orientations: choose which axis has m, which has n, which has 2_1:
# There are 3! = 6 orientations:
#   Pmn21: m perp a, n perp b (h0l: h+l=2n), 2_1 || c (00l: l=2n, implied)
#   Pnm21: n perp a (0kl: k+l=2n), m perp b, 2_1 || c (00l: l=2n, implied)
#   Pm21n: m perp a, 2_1 || b (0k0: k=2n, implied), n perp c (hk0: h+k=2n)  <-- SAME as Pmmn!
#   P21mn: 2_1 || a (h00: h=2n, implied), m perp b, n perp c (hk0: h+k=2n)  <-- SAME as Pmmn!
#   Pn21m: n perp a (0kl: k+l=2n), 2_1 || b (0k0: k=2n, implied), m perp c
#   P21nm: 2_1 || a (h00: h=2n, implied), n perp b (h0l: h+l=2n), m perp c
print("Pmmn absences: hk0: h+k=2n (implies h00: h=2n, 0k0: k=2n)")
print("Pm21n absences: hk0: h+k=2n (implies 0k0: k=2n) -> IDENTICAL to Pmmn")
print("P21mn absences: hk0: h+k=2n (implies h00: h=2n) -> IDENTICAL to Pmmn")
print("Check: Exactly 2 orientations of Pmn21 share Pmmn's systematic absences.")

print("\n" + "=" * 70)
print("2. ORTHORHOMBIC P SPACE GROUPS AND ORIENTATIONS (Claim: 30 and 120)")
print("=" * 70)

# Let's enumerate all 30 orthorhombic P space groups (ITC Vol A, Nos. 16-62, primitive)
# and compute the exact number of distinct Hermann-Mauguin symbols (orientations)
# under all 6 permutations of axes (a, b, c).
# Remember how glide symbols transform under axis permutations!
# Each plane is perpendicular to axis i in {0,1,2} = {a,b,c}.
# Its glide vector is:
#   m: (0,0,0)
#   a: (1/2,0,0)  (only if plane perp to b or c)
#   b: (0,1/2,0)  (only if plane perp to a or c)
#   c: (0,0,1/2)  (only if plane perp to a or b)
#   n: sum of the two in-plane axes / 2
# Each rotation/screw axis along axis i is either '2' or '21'.

def permute_plane(sym, axis, perm):
    """
    perm maps old axis index -> new axis index.
    Specifically, new basis (a',b',c') has axis perm[i] = old axis i.
    Wait: easier to define perm as: new axis k comes from old axis p[k],
    or equivalently old axis i becomes new axis q[i] where q = inverse of p.
    """
    # Let old_to_new[old_ax] = new_ax
    old_to_new = perm
    new_axis = old_to_new[axis]
    if sym == 'm':
        return new_axis, 'm'
    elif sym == 'n':
        return new_axis, 'n'
    elif sym in ('a', 'b', 'c'):
        g_old = {'a': 0, 'b': 1, 'c': 2}[sym]
        assert g_old != axis
        g_new = old_to_new[g_old]
        return new_axis, ['a', 'b', 'c'][g_new]
    else:
        raise ValueError(sym)

def permute_sg(sg_type, elements):
    """
    sg_type: '222', 'mm2', or 'mmm'
    elements: tuple of 3 symbols for axes (0, 1, 2)
    Returns set of distinct oriented symbols under all 6 axis permutations.
    """
    orientations = set()
    for perm in itertools.permutations([0, 1, 2]):
        # old axis i goes to new axis perm[i]
        new_elems = [None, None, None]
        if sg_type == '222':
            for i in range(3):
                new_elems[perm[i]] = elements[i]
        elif sg_type == 'mm2':
            # two planes and one 2/21 axis
            for i in range(3):
                if elements[i] in ('2', '21'):
                    new_elems[perm[i]] = elements[i]
                else:
                    na, ns = permute_plane(elements[i], i, perm)
                    new_elems[na] = ns
        elif sg_type == 'mmm':
            for i in range(3):
                na, ns = permute_plane(elements[i], i, perm)
                new_elems[na] = ns
        orientations.add(tuple(new_elems))
    return orientations

orthorhombic_P = [
    # 222 (4 space groups)
    (16, 'P222',     '222', ('2', '2', '2')),
    (17, 'P2221',    '222', ('2', '2', '21')),
    (18, 'P21212',   '222', ('21', '21', '2')),
    (19, 'P212121',  '222', ('21', '21', '21')),
    # mm2 (10 space groups)
    (25, 'Pmm2',     'mm2', ('m', 'm', '2')),
    (26, 'Pmc21',    'mm2', ('m', 'c', '21')),
    (27, 'Pcc2',     'mm2', ('c', 'c', '2')),
    (28, 'Pma2',     'mm2', ('m', 'a', '2')),
    (29, 'Pca21',    'mm2', ('c', 'a', '21')),
    (30, 'Pnc2',     'mm2', ('n', 'c', '2')),
    (31, 'Pmn21',    'mm2', ('m', 'n', '21')),
    (32, 'Pba2',     'mm2', ('b', 'a', '2')),
    (33, 'Pna21',    'mm2', ('n', 'a', '21')),
    (34, 'Pnn2',     'mm2', ('n', 'n', '2')),
    # mmm (16 space groups)
    (47, 'Pmmm',     'mmm', ('m', 'm', 'm')),
    (48, 'Pnnn',     'mmm', ('n', 'n', 'n')),
    (49, 'Pccm',     'mmm', ('c', 'c', 'm')),
    (50, 'Pban',     'mmm', ('b', 'a', 'n')),
    (51, 'Pmma',     'mmm', ('m', 'm', 'a')),
    (52, 'Pnna',     'mmm', ('n', 'n', 'a')),
    (53, 'Pmna',     'mmm', ('m', 'n', 'a')),
    (54, 'Pcca',     'mmm', ('c', 'c', 'a')),
    (55, 'Pbam',     'mmm', ('b', 'a', 'm')),
    (56, 'Pccn',     'mmm', ('c', 'c', 'n')),
    (57, 'Pbcm',     'mmm', ('b', 'c', 'm')),
    (58, 'Pnnm',     'mmm', ('n', 'n', 'm')),
    (59, 'Pmmn',     'mmm', ('m', 'm', 'n')),
    (60, 'Pbcn',     'mmm', ('b', 'c', 'n')),
    (61, 'Pbca',     'mmm', ('b', 'c', 'a')),
    (62, 'Pnma',     'mmm', ('n', 'm', 'a')),
]

total_sgs = len(orthorhombic_P)
total_orientations = 0
sohncke_orientations = 0
by_pg = {'222': 0, 'mm2': 0, 'mmm': 0}

for num, name, pg, elems in orthorhombic_P:
    orients = permute_sg(pg, elems)
    n_or = len(orients)
    total_orientations += n_or
    by_pg[pg] += n_or
    if pg == '222':
        sohncke_orientations += n_or
    print(f"  No.{num:2d} {name:8s} ({pg}): {n_or} orientations -> {sorted(['P'+''.join(o) for o in orients])}")

print(f"\nTotal orthorhombic P space groups: {total_sgs} (paper claims: 30)")
print(f"Sohncke (222) orientations: {sohncke_orientations} (paper claims: 8)")
print(f"Total orientations by point group: {by_pg}")
print(f"Total orthorhombic P orientations: {total_orientations} (paper claims: 120)")

print("\n" + "=" * 70)
print("3. PHASE RELATION EQUATION IN SECTION 3")
print("=" * 70)
# Paper says:
# "For a reflection h with P1 phase psi and its mth symmetry equivalent
#  h_m = h R_m with P1 phase psi_m, where R_m is a 3x3 rotation matrix
#  and t_m is the corresponding translation vector, we define
#    eta = { psi_m - psi + 2*pi * [h t_m + Delta_x (h_m - h)] } modulo 2*pi."
# Let's derive this from first principles!
# Suppose a crystal structure has true origin at Delta_x relative to the P1 origin,
# OR the P1 origin is shifted by Delta_x relative to the space group origin.
# Let's check BOTH sign conventions of Delta_x!
#
# In standard crystallography (ITC Vol B):
# Structure factor in space group coordinates x_sg:
#   F_sg(h) = sum_j f_j exp(2*pi*i * h . x_sg,j)
# Symmetry operation (R_m, t_m) maps x_sg -> R_m x_sg + t_m.
# Invariance of electron density means the set of {x_sg,j} equals {R_m x_sg,j + t_m}:
#   F_sg(h) = sum_j f_j exp(2*pi*i * h . (R_m x_sg,j + t_m))
#           = exp(2*pi*i * h . t_m) * sum_j f_j exp(2*pi*i * (h R_m) . x_sg,j)
#           = exp(2*pi*i * h . t_m) * F_sg(h R_m)
#           = exp(2*pi*i * h . t_m) * F_sg(h_m).
# Taking phases (arg F_sg):
#   phi_sg(h) = phi_sg(h_m) + 2*pi * h . t_m  (mod 2*pi)
#   => phi_sg(h_m) - phi_sg(h) + 2*pi * h . t_m = 0  (mod 2*pi)!
#
# Now relate P1 coordinates x_P1 to space group coordinates x_sg via an origin shift!
# Case A: x_sg = x_P1 + Delta_x  (i.e. space group origin is at -Delta_x in P1, or atoms shifted by +Delta_x)
#   F_sg(h) = sum_j f_j exp(2*pi*i * h . (x_P1,j + Delta_x))
#           = exp(2*pi*i * h . Delta_x) * F_P1(h)
#   => phi_sg(h) = psi(h) + 2*pi * h . Delta_x
#   => phi_sg(h_m) = psi(h_m) + 2*pi * h_m . Delta_x
#   Substitute into phi_sg(h_m) - phi_sg(h) + 2*pi * h . t_m = 0:
#   (psi_m + 2*pi * h_m . Delta_x) - (psi + 2*pi * h . Delta_x) + 2*pi * h . t_m = 0
#   psi_m - psi + 2*pi * [ h . t_m + Delta_x . (h_m - h) ] = 0 (mod 2*pi)!
#
# Let's verify numerically with an explicit 3D crystal structure in P2_1/c with shifted P1 origin!

rng = np.random.default_rng(42)
# Space group P2_1/c (No. 14):
# Ops: (x,y,z), (-x, y+1/2, -z+1/2), (-x,-y,-z), (x, -y+1/2, z+1/2)
symops = [
    (np.diag([1, 1, 1]), np.array([0.0, 0.0, 0.0])),
    (np.diag([-1, 1, -1]), np.array([0.0, 0.5, 0.5])),
    (np.diag([-1, -1, -1]), np.array([0.0, 0.0, 0.0])),
    (np.diag([1, -1, 1]), np.array([0.0, 0.5, 0.5])),
]

# Generate asymmetric unit of 5 random atoms
asym = rng.uniform(0, 1, size=(5, 3))
# Generate full unit cell in space group coords
atoms_sg = []
for x in asym:
    for R, t in symops:
        atoms_sg.append((R @ x + t) % 1.0)
atoms_sg = np.array(atoms_sg)

# Shift to P1 coordinates: x_sg = x_P1 + Delta_x => x_P1 = x_sg - Delta_x
Delta_x = np.array([0.137, 0.429, 0.781])
atoms_P1 = (atoms_sg - Delta_x) % 1.0

def F_calc(h, atoms):
    h = np.asarray(h, dtype=float)
    return np.sum(np.exp(2j * np.pi * (atoms @ h)))

max_eta = 0.0
for h in [(1,2,3), (-2,1,4), (3,-1,2), (0,2,1), (2,0,3), (1,1,1)]:
    h_vec = np.array(h, dtype=float)
    F_h = F_calc(h_vec, atoms_P1)
    if abs(F_h) < 1e-8:
        continue
    psi = np.angle(F_h)
    for R, t in symops:
        h_m = h_vec @ R  # row vector h * R_m
        F_hm = F_calc(h_m, atoms_P1)
        psi_m = np.angle(F_hm)
        # Paper's formula:
        eta = (psi_m - psi + 2 * np.pi * (h_vec @ t + Delta_x @ (h_m - h_vec))) % (2 * np.pi)
        eta = min(eta, 2 * np.pi - eta)
        max_eta = max(max_eta, eta)

print(f"Max |eta| across all reflections and P21/c symops (using paper's exact formula): {max_eta:.2e}")
assert max_eta < 1e-12, "Formula mismatch!"
print("Paper's phase relation formula is 100% EXACT (with x_sg = x_P1 + Delta_x)!")

print("\n" + "=" * 70)
print("4. ALTERNATIVE ORIGINS OF I-4m2 (No. 119) AND I-42m (No. 121)")
print("=" * 70)
# Let's explicitly construct the full space group symmetry operations (modulo lattice I)
# for I-4m2 (No. 119) and I-42m (No. 121) and find ALL origin shifts s in [0,1)^3
# that leave the set of symmetry operations unchanged (Euclidean normalizer / Cheshire group
# translational part)!

I_centering = [np.array([0, 0, 0]), np.array([0.5, 0.5, 0.5])]

def generate_group(generators):
    """Generate finite list of (R, t mod 1) including I-centering."""
    ops = {}
    queue = []
    for R, t in generators:
        for c in I_centering:
            tc = tuple(np.round((np.array(t) + c) % 1.0, 6))
            key = (tuple(R.flatten()), tc)
            if key not in ops:
                ops[key] = (R, np.array(tc))
                queue.append((R, np.array(tc)))
    while queue:
        R1, t1 = queue.pop()
        for R2, t2 in list(ops.values()):
            R3 = R1 @ R2
            t3 = (R1 @ t2 + t1) % 1.0
            t3 = np.where(np.isclose(t3, 1.0), 0.0, t3)
            key = (tuple(R3.flatten()), tuple(np.round(t3, 6)))
            if key not in ops:
                ops[key] = (R3, np.round(t3, 6))
                queue.append((R3, np.round(t3, 6)))
    return ops

# -4 along c: (y, -x, -z)
R_bar4 = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, -1]])
# m perp x (for I-4m2): (-x, y, z)
R_mx = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1]])
# 2 along x (for I-42m): (x, -y, -z)
R_2x = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1]])

G_119 = generate_group([(R_bar4, [0,0,0]), (R_mx, [0,0,0])])
G_121 = generate_group([(R_bar4, [0,0,0]), (R_2x, [0,0,0])])
print(f"Order of I-4m2 (No. 119) mod P-lattice: {len(G_119)} (expected 16 = 8*2)")
print(f"Order of I-42m (No. 121) mod P-lattice: {len(G_121)} (expected 16 = 8*2)")

def find_alternative_origins(G):
    """Find all shifts s in (Z/8Z)^3 / lattice such that conjugating G by translation s gives G."""
    # Under origin shift x' = x - s, op (R, t) becomes:
    # x' -> R(x' + s) + t - s = R x' + (t + (R - I) s)
    # So we need for every (R, t) in G, (R, (t + (R - I)s) mod 1) in G.
    valid = []
    grid = [k / 8.0 for k in range(8)]
    for sx in grid:
        for sy in grid:
            for sz in grid:
                s = np.array([sx, sy, sz])
                ok = True
                for (R, t) in G.values():
                    t_new = (t + (R - np.eye(3)) @ s) % 1.0
                    t_new = np.where(np.isclose(t_new, 1.0), 0.0, t_new)
                    key = (tuple(R.flatten()), tuple(np.round(t_new, 6)))
                    if key not in G:
                        ok = False
                        break
                if ok:
                    valid.append((sx, sy, sz))
    return valid

orig_119 = find_alternative_origins(G_119)
orig_121 = find_alternative_origins(G_121)

# Mod out I-centering (0.5, 0.5, 0.5)
def mod_I(origins):
    reps = []
    seen = set()
    for s in origins:
        s_shift = tuple(np.round((np.array(s) + 0.5) % 1.0, 6))
        if s not in seen and s_shift not in seen:
            reps.append(s)
            seen.add(s)
            seen.add(s_shift)
    return reps

print(f"I-4m2 (No. 119) all origin shifts ({len(orig_119)}): {orig_119}")
print(f"I-4m2 mod I-centering ({len(mod_I(orig_119))}): {mod_I(orig_119)}")
print(f"I-42m (No. 121) all origin shifts ({len(orig_121)}): {orig_121}")
print(f"I-42m mod I-centering ({len(mod_I(orig_121))}): {mod_I(orig_121)}")

# Check paper's explicit list for I-4m2:
# (0,0,0), (0,0,1/2), (1/2,0,1/4), (1/2,0,3/4) plus (1/2,1/2,1/2)
paper_119 = set()
for s in [(0,0,0), (0,0,0.5), (0.5,0,0.25), (0.5,0,0.75)]:
    paper_119.add(s)
    paper_119.add(tuple((np.array(s) + 0.5) % 1.0))
assert paper_119 == set(orig_119), f"Mismatch! {paper_119} vs {set(orig_119)}"

paper_121 = set()
for s in [(0,0,0), (0,0,0.5)]:
    paper_121.add(s)
    paper_121.add(tuple((np.array(s) + 0.5) % 1.0))
assert paper_121 == set(orig_121), f"Mismatch! {paper_121} vs {set(orig_121)}"
print("Both I-4m2 and I-42m alternative origin sets match the paper 100% EXACTLY!")

print("\n" + "=" * 70)
print("5. SUBGROUP CHECK FOR FIGURE 6: P63/mmc (No. 194) AND ITS SUBGROUPS")
print("=" * 70)
# Generators of P63/mmc (No. 194) in hexagonal coordinates:
# 6_3 along c: (x-y, x, z+1/2)
R_63 = np.array([[1, -1, 0], [1, 0, 0], [0, 0, 1]])
t_63 = np.array([0.0, 0.0, 0.5])
# Inversion -1 at origin: (-x, -y, -z)
R_inv = -np.eye(3, dtype=int)
t_inv = np.array([0.0, 0.0, 0.0])
# Mirror m in 2nd position (perp to a, or in hex: (-y, -x, z)? Let's check ITC Vol A for P63/mmc No. 194!)
# In ITC Vol A, P63/mmc (No. 194) has:
#   (1) x, y, z
#   (2) -y, x-y, z          [3+ along c]
#   (3) -x+y, -x, z         [3- along c]
#   (4) -x, -y, z+1/2       [2_1 along c]
#   (5) y, -x+y, z+1/2      [6_3- along c]
#   (6) x-y, x, z+1/2       [6_3+ along c]
#   (7) y, x, -z            [2 along [110]]
#   (8) x-y, -y, -z         [2 along [100]]
#   (9) -x, -x+y, -z        [2 along [010]]
#   (10) -y, -x, -z+1/2     [2 along [1-10]]
#   (11) -x+y, y, -z+1/2    [2 along [120]]
#   (12) x, x-y, -z+1/2     [2 along [210]]
#   plus inversion (-x, -y, -z) applied to all 12!
# Wait: (-1)*(7) = (-y, -x, z) -> mirror perp to [110]? Wait: [110] is a+b, mirror swaps x <-> -y.
# Let's check what plane (-y, -x, z) leaves invariant: y = -x, i.e. the [1-10] plane (perp to [110])!
# Wait: (-1)*(10) = (y, x, z+1/2) -> c-glide on plane x = y (perp to [1-10])!
# Wait: let's verify standard ITC hexagonal directions:
#   1st symbol: [001] (c axis)
#   2nd symbol: [100], [010], [-1-10] (a, b, -(a+b)) -> planes perpendicular to [100] are (210) planes;
#     wait: in hexagonal, the normal to a-axis [100] has x - y/2 = 0 => (2x = y)? No!
#     In hexagonal metric: a.a = b.b = 1, a.b = -1/2.
#     A mirror perp to [100] maps a -> -a, b -> a+b? Wait:
#     (a + b) . a = 1 - 1/2 = +1/2, wait (-a) . b = +1/2, whereas a . b = -1/2.
#     Check (x, y) -> (-x, -x+y): matrix [[-1, 0], [-1, 1]].
#     Its eigenvalues: (-1) for (1,0) [Wait: [-1,0;-1,1][1;0] = [-1;-1]?! No!]
#     Let's check using the hexagonal metric tensor G!

G_hex = np.array([[1.0, -0.5, 0.0],
                  [-0.5, 1.0, 0.0],
                  [0.0,  0.0, 1.0]])

def gen_P_group(gens):
    ops = {}
    queue = []
    for R, t in gens:
        t = np.round(np.array(t) % 1.0, 6)
        t = np.where(np.isclose(t, 1.0), 0.0, t)
        key = (tuple(R.flatten()), tuple(t))
        if key not in ops:
            ops[key] = (R, t)
            queue.append((R, t))
    while queue:
        R1, t1 = queue.pop()
        for R2, t2 in list(ops.values()):
            R3 = R1 @ R2
            t3 = (R1 @ t2 + t1) % 1.0
            t3 = np.where(np.isclose(t3, 1.0), 0.0, t3)
            key = (tuple(R3.flatten()), tuple(np.round(t3, 6)))
            if key not in ops:
                ops[key] = (R3, np.round(t3, 6))
                queue.append((R3, np.round(t3, 6)))
    return ops

# Verify (7) = y, x, -z is an isometry under G_hex
R_7 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
assert np.allclose(R_7.T @ G_hex @ R_7, G_hex)
assert np.allclose(R_63.T @ G_hex @ R_63, G_hex)

G_194 = gen_P_group([(R_63, t_63), (R_7, [0,0,0]), (R_inv, [0,0,0])])
print(f"Order of P63/mmc (No. 194): {len(G_194)} (expected 24)")

# Let's inspect all 24 operations of P63/mmc and identify all index-2 subgroups!
# Specifically, let's check P63mc (186), P-6m2 (187), P-62c (190), P6322 (182).
# Check mirror planes and glide planes in G_194:
print("\nPlanes (det=-1, trace=+1) in P63/mmc:")
for (R, t) in G_194.values():
    det = round(np.linalg.det(R))
    tr = int(np.trace(R))
    if det == -1 and tr == 1:
        # Find normal vector (eigenvector with eigenvalue -1)
        eigvals, eigvecs = np.linalg.eig(R)
        idx = np.argmin(np.abs(eigvals + 1))
        v = np.real(eigvecs[:, idx])
        v = v / np.max(np.abs(v))
        # Glide component = (R + I)/2 * t
        glide = ((R + np.eye(3)) @ t) / 2.0
        print(f"  normal ~ {np.round(v, 2)}, t = {t}, glide = {np.round(glide, 2)}, R = {R.tolist()}")

# Check if P-6m2 (No. 187) is a subgroup of P63/mmc (No. 194)!
# In P-6m2, we need:
#   - 3-fold along c (no translation)
#   - m_z (mirror perp to c) -> gives -6 along c
#   - vertical MIRRORS (no glide!) perpendicular to [100], [010], [-1-10] (the 2nd position)!
#   - 2-fold axes along [210], [120], [1-10] (the 3rd position)!
# Wait: in G_194, let's check the origin shift to z = 1/4 (where m_z lies):
# m_z in G_194 is (x, y, -z + 1/2), which is a mirror at z = 1/4.
# Let's check which vertical planes in G_194 are MIRRORS (glide = 0) vs c-GLIDES (glide = [0,0,0.5])!
# And let's check the 4 maximal non-centrosymmetric hexagonal subgroups of G_194:
subgroups_194 = {}
# 1. P6322 (No. 182): all proper rotations (det = +1)
G_182 = {k: v for k, v in G_194.items() if round(np.linalg.det(v[0])) == 1}
# 2. P63mc (No. 186): all ops with R[2,2] == +1
G_186 = {k: v for k, v in G_194.items() if v[0][2,2] == 1}
# 3. P-6m2 (No. 187): generated by 3 along c, m_z (at z=1/4), and the vertical MIRRORS (glide=0)
R_3 = R_63 @ R_63
R_mz = np.diag([1, 1, -1])
t_mz = np.array([0.0, 0.0, 0.5])
# Find vertical mirrors in G_194 (glide == 0 and R[2,2] == 1 and det == -1)
vert_mirrors = [(R, t) for (R, t) in G_194.values()
                if round(np.linalg.det(R)) == -1 and R[2,2] == 1 and np.allclose(((R + np.eye(3)) @ t) / 2.0, 0)]
vert_glides = [(R, t) for (R, t) in G_194.values()
                if round(np.linalg.det(R)) == -1 and R[2,2] == 1 and not np.allclose(((R + np.eye(3)) @ t) / 2.0, 0)]

G_187 = gen_P_group([(R_3, [0,0,0]), (R_mz, t_mz)] + vert_mirrors)
G_190 = gen_P_group([(R_3, [0,0,0]), (R_mz, t_mz)] + vert_glides)

print(f"\nSubgroup check inside P63/mmc (order {len(G_194)}):")
for label, sub in [("P6322 (182)", G_182), ("P63mc (186)", G_186),
                   ("P-6m2 (187)", G_187), ("P-62c (190)", G_190)]:
    is_sub = set(sub.keys()).issubset(set(G_194.keys()))
    print(f"  {label}: order = {len(sub)}, subset of P63/mmc = {is_sub}")
    # Check closure
    closed = True
    for R1, t1 in sub.values():
        for R2, t2 in sub.values():
            R3 = R1 @ R2
            t3 = (R1 @ t2 + t1) % 1.0
            t3 = np.where(np.isclose(t3, 1.0), 0.0, t3)
            k = (tuple(R3.flatten()), tuple(np.round(t3, 6)))
            if k not in sub:
                closed = False
    print(f"    closed group = {closed}")

print("\n" + "=" * 70)
print("6. FIGURE 2 ARITHMETIC CHECK")
print("=" * 70)
fig2_rows = [
    # (Try, N_iter, CC, R_weak, CHEM, CFOM, best, Sig_min, N_P1, Vol_N)
    (1, 100, 95.31, 0.1179, 0.9737, 0.8353, 0.8353, 2.657, 46, 21.86),
    (2, 100, 84.95, 0.1458, 0.4595, 0.7038, 0.8353, 2.815, 72, 13.97),
    (3, 100, 82.67, 0.1260, 0.5667, 0.7007, 0.8353, 2.516, 66, 15.24),
    (4, 100, 82.59, 0.1088, 0.6889, 0.7170, 0.8353, 2.835, 67, 15.01),
]
for row in fig2_rows:
    tr, n_it, cc, rw, chem, cfom, best, sig, np1, vn = row
    calc_cfom = 0.01 * cc - rw
    diff = cfom - calc_cfom
    vol = np1 * vn
    # Possible range of 0.01*CC - R_weak given rounding of CC to 2dp and R_weak to 4dp:
    # 0.01*CC has rounding error +-0.00005, R_weak has rounding error +-0.00005 -> total +-0.00010, plus CFOM rounding +-0.00005 => +-0.00015
    print(f"  Try {tr}: 0.01*CC - Rweak = {calc_cfom:.4f}, reported CFOM = {cfom:.4f}, diff = {diff:+.4f} (within rounding? {abs(diff) <= 0.00015})")
    print(f"         Vol = N(P1)*Vol/N = {vol:.2f} A^3 (range from Vol/N +-0.005: [{np1*(vn-0.005):.2f}, {np1*(vn+0.005):.2f}])")

# Check common volume interval across all 4 rows
v_lo = max(r[8] * (r[9] - 0.005) for r in fig2_rows)
v_hi = min(r[8] * (r[9] + 0.005) for r in fig2_rows)
print(f"  Common unit cell volume interval across all 4 tries: [{v_lo:.2f}, {v_hi:.2f}] A^3 (non-empty? {v_lo <= v_hi})")
