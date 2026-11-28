#!/usr/bin/env python3
"""Independent verification of all mathematical and crystallographic claims in Sheldrick (2015), SHELXT."""

import itertools
import numpy as np


def mod1(v):
    return np.mod(np.round(v, 10), 1.0)


def generate_group(gens, tol=1e-8):
    """Generate a finite space group modulo lattice translations from (R, t) pairs."""
    def key(R, t):
        R_r = tuple(int(round(x)) for x in R.flatten())
        t_r = tuple(round(float(x % 1.0), 6) % 1.0 for x in t)
        t_r = tuple(0.0 if abs(x) < 1e-5 or abs(x - 1.0) < 1e-5 else x for x in t_r)
        return (R_r, t_r)

    elems = {}
    queue = [(np.eye(3), np.zeros(3))] + list(gens)
    for R, t in queue:
        k = key(R, t)
        if k not in elems:
            elems[k] = (R.copy(), mod1(t))

    changed = True
    while changed:
        changed = False
        cur = list(elems.values())
        for (R1, t1) in cur:
            for (R2, t2) in gens:
                Rn = R1 @ R2
                tn = mod1(R1 @ t2 + t1)
                k = key(Rn, tn)
                if k not in elems:
                    elems[k] = (Rn, tn)
                    changed = True
    return elems


def check_p63mmc_subgroups():
    print("=== 1. P6_3/mmc (No. 194) and its subgroups in Figure 6 ===")
    # Standard ITA generators for P6_3/mmc (No. 194) in hexagonal axes:
    # 6_3 along c: (-y, x-y, z+1/2) -> wait: 3-fold is (-y, x-y, z), 2_1 along c is (-x, -y, z+1/2),
    # so 6_3 is (x-y, x, z+1/2)
    R_6 = np.array([[1, -1, 0], [1, 0, 0], [0, 0, 1]], dtype=float)
    t_63 = np.array([0, 0, 0.5])
    # 2-fold along [100] or m perp to [210]? Let's check standard ITA No. 194 (P6_3/mmc):
    # Generators of P6_3/mmc (No. 194):
    # (1) -y, x-y, z (3-fold)
    # (2) -x, -y, z+1/2 (2_1 along c) -> combined with 3 gives 6_3: x-y, x, z+1/2
    # (3) y, x, -z (2-fold along [110], wait: in No. 194 ITA, is (y, x, -z) or (-y, -x, -z) present?)
    # Let's check exact ITA No. 194 positions (24 general positions):
    # From ITA Vol A No. 194 P6_3/mmc (origin at center -3m1):
    # (1) x,y,z; (2) -y,x-y,z; (3) -x+y,-x,z;
    # (4) -x,-y,z+1/2; (5) y,-x+y,z+1/2; (6) x-y,x,z+1/2;
    # (7) y,x,-z+1/2; (8) x-y,-y,-z+1/2; (9) -x,-x+y,-z+1/2;
    # (10) -y,-x,-z; (11) -x+y,y,-z; (12) x,x-y,-z;
    # plus inversion (-x,-y,-z)!
    # Let's check: (-y,-x,-z) * (-I) = (y, x, z) which is a mirror plane perp to [1,-1,0] (i.e. perp to a-b? No, in hex, x-y=0 is perp to [1,-1,0] which is a face diagonal... wait:
    # Let's check which direction is perp to a!
    # In hex: a=(1,0), b=(-1/2, sqrt(3)/2).
    # Mirror perp to a: sends a -> -a, b -> a+b? Let's check:
    # Reflection across plane perp to a: vector v = x a + y b.
    # Dot(v, a) = x - y/2. Reflect along a: v' = v - 2 (v.a)/(a.a) a = (x - 2(x - y/2)) a + y b = (-x+y) a + y b.
    # So mirror perp to a is (-x+y, y, z)!!
    # Look at op (11) * (-I): -(-x+y, y, -z) = (x-y, -y, z)? No, op (11) is (-x+y, y, -z), times -I is (x-y, -y, z) which reflects a -> a, b -> -a-b... wait:
    # Let's compute the mirror perp to a = [100]: sends (1,0)->(-1,0) and (0,1)->(1,1)?
    # Check: (1,1).a = 1 - 1/2 = +1/2, (0,1).a = -1/2. Yes! (-x+y, y, z) sends (1,0)->(-1,0) and (0,1)->(1,1)!
    # And its opposite is (x-y, -y, z) which sends (1,0)->(1,0) (fixes a!) so it's mirror CONTAINING a, i.e., perp to [120]!
    # Wait: in hex Hermann-Mauguin symbol P 6_3/m m c:
    # 1st pos: c-axis [001] -> 6_3/m
    # 2nd pos: a-axes <100> -> m (mirror PERPENDICULAR to a, b, a+b!)
    # 3rd pos: <210> axes (perp to a, i.e., [210], [120], [1-10]) -> c (c-glide PERPENDICULAR to <210>!)
    # Let's verify using ITA generators:
    R_3 = np.array([[0, -1, 0], [1, -1, 0], [0, 0, 1]], dtype=float)
    R_2z = np.array([[-1, 0, 0], [0, -1, 0], [0, 0, 1]], dtype=float)
    t_2z = np.array([0, 0, 0.5])
    R_inv = -np.eye(3)
    # Mirror perp to a ([100]): (-x+y, y, z) -> wait: in P6_3/mmc, does it have (-x+y, y, z) or (-x+y, y, z+1/2)?
    # Let's check! If mirror perp to a is (-x+y, y, z):
    R_ma = np.array([[-1, 1, 0], [0, 1, 0], [0, 0, 1]], dtype=float)
    # Wait: check (11)*(-I) above: if (-x+y, y, z) is in the group, then (-x+y, y, z)*(-I) = (x-y, -y, -z) is a 2-fold along [100]!
    # And (-x+y, y, z) * (-x, -y, z+1/2) = (x-y, -y, z+1/2) which is a c-glide perp to [120]!!
    # Let's generate P6_3/mmc with R_3, (R_2z, t_2z), R_inv, (R_ma, 0)!
    G194 = generate_group([
        (R_3, np.zeros(3)),
        (R_2z, t_2z),
        (R_inv, np.zeros(3)),
        (R_ma, np.zeros(3)),
    ])
    print(f"Order of P6_3/mmc (No. 194): {len(G194)} (expected 24)")

    # Verify symmetry elements of G194:
    # 1. Is m perp to c present? (x, y, -z + 1/2): R = diag(1,1,-1), t = (0,0,1/2)
    # Wait: (-x,-y,z+1/2) * (-x,-y,-z) = (x, y, -z+1/2) -> mirror at z=1/4!
    R_mc = np.diag([1.0, 1.0, -1.0])
    # Let's list all ops in G194 classified by type
    # Now check each of the 4 other space groups in Fig 6:
    # 1. P6_3mc (No. 186): 6_3 along c, m perp to a, c perp to [210]
    G186 = generate_group([
        (R_3, np.zeros(3)),
        (R_2z, t_2z),
        (R_ma, np.zeros(3)),
    ])
    # 2. P-6m2 (No. 187): -6 along c (= 3 and m perp to c), m perp to a, 2 along [210]
    # Note: in G194, the m perp to c is at z=1/4, i.e., (x, y, -z + 1/2)!
    # Let's check if P-6m2 with origin shifted to z=1/4 is a subgroup of G194!
    G187_shifted = generate_group([
        (R_3, np.zeros(3)),
        (R_mc, np.array([0, 0, 0.5])),
        (R_ma, np.zeros(3)),
    ])
    # 3. P-62c (No. 190): -6 along c (m at z=1/4), 2 along a, c perp to [210]
    R_2a = -R_ma  # (x-y, -y, -z) -> 2-fold along a!
    G190_shifted = generate_group([
        (R_3, np.zeros(3)),
        (R_mc, np.array([0, 0, 0.5])),
        (R_2a, np.zeros(3)),
    ])
    # 4. P6_322 (No. 182): 6_3 along c, 2 along a, 2 along [210]
    G182 = generate_group([
        (R_3, np.zeros(3)),
        (R_2z, t_2z),
        (R_2a, np.zeros(3)),
    ])

    for name, sub in [
        ("P6_3mc (No. 186)", G186),
        ("P-6m2 (No. 187, shifted to z=1/4)", G187_shifted),
        ("P-62c (No. 190, shifted to z=1/4)", G190_shifted),
        ("P6_322 (No. 182)", G182),
    ]:
        is_sub = set(sub.keys()).issubset(set(G194.keys()))
        # Also verify point group of sub
        pg = set(k[0] for k in sub.keys())
        print(f"  {name}: order={len(sub)}, point_group_order={len(pg)}, subgroup of P6_3/mmc? {is_sub}")

    # Also check: in G187_shifted, what is the c-glide? Does it have a c-glide or 2-fold along [210]?
    # Let's verify the 3rd position operation in G187_shifted and G190_shifted!
    # In G187_shifted: R_mc * R_ma has R = diag(1,1,-1) @ [[-1,1,0],[0,1,0],[0,0,1]] = [[-1,1,0],[0,1,0],[0,0,-1]]
    # That's a 2-fold rotation! What is its axis? Eigenvalue +1 of [[-1,1,0],[0,1,0],[0,0,-1]]:
    # -x+y=x => y=2x => [1, 2, 0]! That's the 3rd position (<210>)!!
    # So G187_shifted has: -6 along c, m perp to <100>, 2 along <210> => IT IS INDEED P-6m2!!
    # And in G190_shifted: R_mc * R_2a = [[1,-1,0],[0,-1,0],[0,0,1]] with t=(0,0,1/2):
    # That fixes [1,0,0] and reflects [1,2,0] -> -[1,2,0] with z -> z+1/2 => c-glide perp to [120]!!
    # So G190_shifted has: -6 along c, 2 along <100>, c perp to <210> => IT IS INDEED P-62c!!

    # Now check Friedel pair merging in point group -62m (from P-62c) vs the other 3 non-centrosymmetric point groups!
    print("\n=== 1b. Friedel pair survival when data are merged in point group -62m (P-62c) ===")
    # In Barkley et al. (2011), data were deposited merged in the non-centrosymmetric point group of P-62c, i.e., -62m!
    pg_190 = [np.array(k[0]).reshape(3, 3) for k in set((k[0],) for k in G190_shifted.keys())]
    pg_187 = [np.array(k[0]).reshape(3, 3) for k in set((k[0],) for k in G187_shifted.keys())]
    pg_186 = [np.array(k[0]).reshape(3, 3) for k in set((k[0],) for k in G186.keys())]
    pg_182 = [np.array(k[0]).reshape(3, 3) for k in set((k[0],) for k in G182.keys())]

    # Wait: if data were merged in point group G_data = pg_190 (-62m), two reflections h and h' are merged
    # if h' = h R for some R in pg_190.
    # For a test space group with point group G_test, Friedel pairs (h and -h) are distinct (not merged together
    # in the deposited data AND not equivalent in G_test) ONLY if -h is NOT in the orbit of h under the group
    # generated by <G_data, G_test>?!
    # Wait: SHELXT first merges the input data in the specified Laue group (NO! For Flack parameter, SHELXT
    # uses the UNMERGED or original input hkl intensities, merged only by G_test!).
    # If the input .hkl was ALREADY merged in pg_190 (-62m), then for any reflection h, the .hkl file only
    # contains ONE representative per orbit of pg_190 (so h and -h are both present because -I is not in pg_190).
    # Now, when SHELXT tests another point group G_test:
    # To get a Friedel pair (h, -h) for G_test, we need BOTH a reflection in the G_test-orbit of h AND a
    # reflection in the G_test-orbit of -h to be present in the .hkl file!
    # Wait: what if the .hkl file was merged in pg_190, so every orbit of pg_190 has 1 representative in the asymmetric unit of pg_190?
    # Let's check what happens when you generate the group <pg_190, G_test>!
    for name, pg_test in [("P6_3mc (6mm)", pg_186), ("P-6m2 (-6m2)", pg_187), ("P-62c (-62m)", pg_190), ("P6_322 (622)", pg_182)]:
        # Check if -I is in the subgroup generated by pg_190 and pg_test?
        # Even better: take a general reflection h=(1,2,3). Take its orbit under pg_190 and pick 1 rep;
        # take orbit of -h under pg_190 and pick 1 rep. Check if those two reps are equivalent under pg_test!
        # Wait: in an hkl file merged in -62m, each orbit of -62m has ONE hkl, say canonical rep of h and canonical rep of -h.
        # Can canonical_rep(h) and canonical_rep(-h) BOTH be in the same G_test orbit?
        # They are in the same G_test orbit iff there exists R1 in pg_190, R2 in pg_190, S in G_test such that
        # h R1 S = -h R2, i.e., -I in <pg_190, G_test> -- wait no, specifically S in pg_190^{-1} (-I) pg_190 = -pg_190!
        # Let's check if G_test intersects (-pg_190)!!
        neg_pg190 = set(tuple((-R).astype(int).flatten()) for R in pg_190)
        test_set = set(tuple(R.astype(int).flatten()) for R in pg_test)
        inter = test_set & neg_pg190
        # Also check intersection of test_set and pg_190
        pos_inter = test_set & set(tuple(R.astype(int).flatten()) for R in pg_190)
        # Check whether for a general reflection h=(1,2,3), the -62m asymmetric unit has Friedel pairs under pg_test!
        # Standard asymmetric unit of -62m: h >= k >= 0 (or h>0, k>=0), l >= 0 AND l < 0?
        # Wait: in -62m, m is perp to c (so (h,k,l) ~ (h,k,-l)!), and 2 is along a (so (h,k,l) ~ (h,-k,-l) or (h-k,-k,-l))!
        # Let's check if (h,k,l) and (-h,-k,-l) are merged when you combine -62m with G_test:
        # Specifically, if an hkl file was merged in -62m, its intensities satisfy I(h R) = I(h) for all R in -62m.
        # If there exists S in G_test such that S in -pg_190, then S = -R for some R in pg_190,
        # which means for ANY reflection h, I_data(-h) = I_data(h S) which is supposed to EQUAL I_data(h) in G_test!!
        # Let's check which of the 4 point groups contain an element of -pg_190!!
        print(f"  {name}: |G_test ∩ pg(-62m)| = {len(pos_inter)}, |G_test ∩ (-pg(-62m))| = {len(inter)}")

        # More explicitly: simulate merging in -62m (producing 2 reps per Laue orbit: rep of h and rep of -h)
        # and then see if SHELXT (which merges equivalents in G_test) finds any unmerged Friedel pairs!
        # Wait: in -62m, what are the 2 orbits inside the 6/mmm Laue orbit of h=(1,2,3)?
        h0 = np.array([1, 2, 3])
        orb_pos = set(tuple((h0 @ R).astype(int)) for R in pg_190)
        orb_neg = set(tuple(((-h0) @ R).astype(int)) for R in pg_190)
        # Pick 1 arbitrary rep from orb_pos and 1 from orb_neg (simulating a merged -62m dataset)
        # Wait: if the dataset only has 1 rep from orb_pos (say h1) and 1 from orb_neg (say h2),
        # check if h2 is in the G_test orbit of h1 or of -h1!
        # Wait: h1 = h0 R1, h2 = -h0 R2 = -h1 (R1^-1 R2).
        # Under G_test, the orbit of h1 is {h1 S : S in G_test}, and the Friedel-mate orbit is {-h1 S : S in G_test}.
        # Does h2 fall in the orbit of h1 or -h1?
        # h2 in orbit(h1) <=> -(R1^-1 R2) in G_test.
        # h2 in orbit(-h1) <=> (R1^-1 R2) in G_test.
        # If h1 and h2 are canonical representatives chosen as h_rep and -h_rep (e.g., standard Friedel pairs (h,k,l) and (-h,-k,-l), so R1 = R2 = I):
        # Wait: in a -62m merged hkl file (like Bruker/SHELX MERG 3), standard asymmetric unit keeps BOTH (h,k,l) and (-h,-k,-l),
        # i.e. R1 = R2 = I! Wait: if R1 = R2 = I, then (h,k,l) and (-h,-k,-l) ARE Friedel pairs in EVERY non-centrosymmetric space group!
        # WAIT A SECOND! Why did SHELXT print `no Fp` for P6(3)mc and P-6m2, and NOT for P-62c and P6(3)22?!
        # Let's check standard SHELX asymmetric unit for -62m!
        # In -62m: (h,k,l) ~ (h,k,-l) (because m perp c is in -62m!).
        # So in -62m, you only need l >= 0!! You don't need l < 0!
        # Wait: if you only have l >= 0, how do you represent the Friedel mate (-h,-k,-l)?
        # Apply m perp c: (-h,-k,-l) ~ (-h,-k,+l) which has l >= 0!
        # NOW check whether (h,k,l) and (-h,-k,+l) are Friedel mates in G_test!!
        # Let's test if (-h,-k,+l) is in the G_test-orbit of (h,k,l) or of (-h,-k,-l)!!
        h_rep1 = (1, 2, 3)
        h_rep2 = (-1, -2, 3)  # = (-h,-k,-l) @ diag(1,1,-1), equivalent to (-1,-2,-3) in -62m!
        gt_orb_pos = set(tuple((np.array(h_rep1) @ S).astype(int)) for S in pg_test)
        gt_orb_neg = set(tuple(((-np.array(h_rep1)) @ S).astype(int)) for S in pg_test)
        in_pos = h_rep2 in gt_orb_pos
        in_neg = h_rep2 in gt_orb_neg
        print(f"    With reps (1,2,3) & (-1,-2,3) [l>=0]: (-1,-2,3) in +orbit={in_pos}, in -orbit={in_neg}")


def check_orthorhombic_and_monoclinic():
    print("\n=== 2. Orthorhombic P space group counts & orientations ===")
    # Check 30 orthorhombic P space groups (ITA No. 16 to 74, filtering P-centered)
    # List of all 30 orthorhombic P space groups with their standard Hermann-Mauguin symbols (point groups 222, mm2, mmm)
    # Point group 222 (4 space groups):
    pg222 = [
        ("P222", ("2", "2", "2")),
        ("P2221", ("2", "2", "21")),
        ("P21212", ("21", "21", "2")),
        ("P212121", ("21", "21", "21")),
    ]
    # Point group mm2 (10 P space groups: Nos. 25-34):
    # Note: for mm2, 2 or 21 is on one axis (3 choices of polar axis), and the two mirrors/glides on the other two axes.
    # For a glide plane perpendicular to axis i, its glide direction can be along axis j, axis k, or diagonal (n).
    # Let's encode each space group by its symmetry elements on axes (a, b, c), where a glide perp to axis i
    # is specified by its glide direction relative to the other axes!
    # Wait: let's do this cleanly by computing the EXACT orbit of Hermann-Mauguin symbols under the 6 permutations of (a,b,c)!
    def permute_symbol(sym_tuple, perm):
        """
        sym_tuple: (s_a, s_b, s_c) where each entry is a string describing the symmetry perp to that axis,
        using 'a','b','c' for axial glide directions, 'n' for diagonal glide, 'm' for mirror, '2','21' for rotations,
        and '/' for combinations like '21/c'.
        perm: tuple (p0, p1, p2) meaning new axis 0 is old axis p0, etc.
        """
        axes = ['a', 'b', 'c']
        # If old axis p_i becomes new axis i, then glide along old axis x becomes glide along new axis inv_perm[x]
        inv_perm = {perm[i]: axes[i] for i in range(3)}
        out = []
        for i in range(3):
            old_s = sym_tuple[perm[i]]
            new_s = ""
            for ch in old_s:
                if ch in inv_perm:
                    new_s += inv_perm[ch]
                else:
                    new_s += ch
            out.append(new_s)
        return tuple(out)

    # All 30 orthorhombic P space groups (ITA Nos. 16-19, 25-34, 47-62):
    ortho_P = [
        # 222 (4): Nos. 16-19
        ("16 P222", ("2", "2", "2")),
        ("17 P2221", ("2", "2", "21")),
        ("18 P21212", ("21", "21", "2")),
        ("19 P212121", ("21", "21", "21")),
        # mm2 (10): Nos. 25-34
        ("25 Pmm2", ("m", "m", "2")),
        ("26 Pmc21", ("m", "c", "21")),
        ("27 Pcc2", ("c", "c", "2")),
        ("28 Pma2", ("m", "a", "2")),
        ("29 Pca21", ("c", "a", "21")),
        ("30 Pnc2", ("n", "c", "2")),
        ("31 Pmn21", ("m", "n", "21")),
        ("32 Pba2", ("b", "a", "2")),
        ("33 Pna21", ("n", "a", "21")),
        ("34 Pnn2", ("n", "n", "2")),
        # mmm (16): Nos. 47-62
        ("47 Pmmm", ("m", "m", "m")),
        ("48 Pnnn", ("n", "n", "n")),
        ("49 Pccm", ("c", "c", "m")),
        ("50 Pban", ("b", "a", "n")),
        ("51 Pmma", ("m", "m", "a")),
        ("52 Pnna", ("n", "n", "a")),
        ("53 Pmna", ("m", "n", "a")),
        ("54 Pcca", ("c", "c", "a")),
        ("55 Pbam", ("b", "a", "m")),
        ("56 Pccn", ("c", "c", "n")),
        ("57 Pbcm", ("b", "c", "m")),
        ("58 Pnnm", ("n", "n", "m")),
        ("59 Pmmn", ("m", "m", "n")),
        ("60 Pbcn", ("b", "c", "n")),
        ("61 Pbca", ("b", "c", "a")),
        ("62 Pnma", ("n", "m", "a")),
    ]
    print(f"Total orthorhombic P space groups: {len(ortho_P)}")
    total_orientations = 0
    sohncke_orientations = 0
    for name, tup in ortho_P:
        orients = set(permute_symbol(tup, p) for p in itertools.permutations([0, 1, 2]))
        total_orientations += len(orients)
        if name.split()[0] in {"16", "17", "18", "19"}:
            sohncke_orientations += len(orients)
        print(f"  {name:12s}: {len(orients)} orientations -> {sorted(''.join(o) for o in orients)}")
    print(f"Total Sohncke orientations: {sohncke_orientations} (paper says 8)")
    print(f"Total orthorhombic P orientations: {total_orientations} (paper says 120)")


def check_alternative_origins():
    print("\n=== 3. Alternative origins (Euclidean normalizers) of I-4m2 (119) and I-42m (121) ===")
    # Check translational normalizer (origin shifts t such that (I, t) G (I, -t) = G)
    # Note: (I, t) (R, s) (I, -t) = (R, s + (I - R) t).
    # For this to stay in G, for EVERY (R, s) in G, (I - R) t must be a lattice translation of G
    # (which for I-centered includes (0,0,0) and (1/2,1/2,1/2) mod Z^3)!
    #Wait: also check non-translational normalizer? No, "alternative origins" means pure translations t
    # that leave the set of symmetry operations invariant (Wait: or up to the same space group setting,
    # i.e. (I - R) t in L_I for all R in point group!).
    # Let's check for I-4m2 (119) and I-42m (121) on a fine grid of denominators 4!
    R_4bar = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, -1]], dtype=float)  # (y, -x, -z)
    R_mx = np.array([[-1, 0, 0], [0, 1, 0], [0, 0, 1]], dtype=float)    # (-x, y, z) mirror perp a
    R_2x = np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1]], dtype=float)   # (x, -y, -z) 2-fold along a
    t_I = np.array([0.5, 0.5, 0.5])

    # I-4m2 (119): -4 along c, m perp to a, 2 along [110]
    G119 = generate_group([(R_4bar, np.zeros(3)), (R_mx, np.zeros(3)), (np.eye(3), t_I)])
    # I-42m (121): -4 along c, 2 along a, m perp to [110]
    G121 = generate_group([(R_4bar, np.zeros(3)), (R_2x, np.zeros(3)), (np.eye(3), t_I)])

    for name, G in [("I-4m2 (119)", G119), ("I-42m (121)", G121)]:
        print(f"  {name}: order={len(G)} (expected 16)")
        G_keys = set(G.keys())
        valid_shifts = []
        for ix, iy, iz in itertools.product(range(4), repeat=3):
            t = np.array([ix/4, iy/4, iz/4])
            # Conjugate every (R, s) in G by (I, t): (R, s + (I-R)t)
            ok = True
            for R, s in G.values():
                sn = mod1(s + (np.eye(3) - R) @ t)
                R_r = tuple(int(round(x)) for x in R.flatten())
                t_r = tuple(round(float(x % 1.0), 6) % 1.0 for x in sn)
                t_r = tuple(0.0 if abs(x) < 1e-5 or abs(x - 1.0) < 1e-5 else x for x in t_r)
                if (R_r, t_r) not in G_keys:
                    ok = False
                    break
            if ok:
                valid_shifts.append((ix/4, iy/4, iz/4))
        print(f"    All valid origin shifts in [0,1)^3 ({len(valid_shifts)} total):")
        for sh in valid_shifts:
            print(f"      {sh}")
        # Quotient by I-centering (0,0,0) and (1/2,1/2,1/2)
        seen = set()
        cosets = []
        for sh in valid_shifts:
            sh2 = tuple((c + 0.5) % 1.0 for c in sh)
            if sh not in seen and sh2 not in seen:
                cosets.append((sh, sh2))
                seen.add(sh)
                seen.add(sh2)
        print(f"    Distinct cosets mod I-centering ({len(cosets)}):")
        for c1, c2 in cosets:
            print(f"      {c1}  (+I -> {c2})")


def check_phase_equation():
    print("\n=== 4. Numerical verification of eta phase equation ===")
    # Construct a synthetic crystal in space group P2_1/c (No. 14) with an arbitrary origin shift
    # Symmetry ops of P2_1/c:
    # (1) x, y, z
    # (2) -x, y+1/2, -z+1/2
    # (3) -x, -y, -z
    # (4) x, -y+1/2, z+1/2
    ops = [
        (np.eye(3), np.array([0.0, 0.0, 0.0])),
        (np.diag([-1.0, 1.0, -1.0]), np.array([0.0, 0.5, 0.5])),
        (-np.eye(3), np.array([0.0, 0.0, 0.0])),
        (np.diag([1.0, -1.0, 1.0]), np.array([0.0, 0.5, 0.5])),
    ]
    rng = np.random.default_rng(42)
    asym_atoms = rng.uniform(0, 1, size=(5, 3))
    # Generate full unit cell in standard SG frame
    sg_atoms = []
    for a in asym_atoms:
        for R, t in ops:
            sg_atoms.append(mod1(R @ a + t))
    sg_atoms = np.array(sg_atoms)

    # Shift to P1 frame: x_SG = x_P1 + delta_x => x_P1 = x_SG - delta_x
    delta_x = np.array([0.137, 0.421, 0.789])
    p1_atoms = mod1(sg_atoms - delta_x)

    def F_p1(h):
        return np.sum(np.exp(2j * np.pi * (p1_atoms @ h)))

    max_err = 0.0
    for h_tuple in [(1, 2, 3), (-2, 1, 4), (3, -1, 2), (0, 2, 1), (1, 0, -2)]:
        h = np.array(h_tuple, dtype=float)
        psi = np.angle(F_p1(h))
        for R, t in ops:
            hm = h @ R  # row vector h * R
            psi_m = np.angle(F_p1(hm))
            # Paper's formula: eta = { psi_m - psi + 2*pi * [h*t_m + delta_x * (h_m - h)] } mod 2*pi
            eta = (psi_m - psi + 2 * np.pi * (h @ t + delta_x @ (hm - h))) % (2 * np.pi)
            err = min(eta, 2 * np.pi - eta)
            max_err = max(max_err, err)
    print(f"  Max |eta| across test reflections & P2_1/c ops (with x_SG = x_P1 + delta_x): {max_err:.2e}")

    # Also test a non-centrosymmetric chiral space group P4_1 (No. 76) where R != R^T!
    R4 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], dtype=float)  # (-y, x, z+1/4)
    ops_p41 = [
        (np.eye(3), np.array([0.0, 0.0, 0.0])),
        (R4, np.array([0.0, 0.0, 0.25])),
        (R4 @ R4, np.array([0.0, 0.0, 0.50])),
        (R4 @ R4 @ R4, np.array([0.0, 0.0, 0.75])),
    ]
    sg_atoms2 = np.array([mod1(R @ a + t) for a in asym_atoms for R, t in ops_p41])
    p1_atoms2 = mod1(sg_atoms2 - delta_x)
    def F_p1_2(h):
        return np.sum(np.exp(2j * np.pi * (p1_atoms2 @ h)))
    max_err2 = 0.0
    for h_tuple in [(1, 2, 3), (-2, 1, 4), (3, -1, 2), (1, 0, 1)]:
        h = np.array(h_tuple, dtype=float)
        psi = np.angle(F_p1_2(h))
        for R, t in ops_p41:
            hm = h @ R
            psi_m = np.angle(F_p1_2(hm))
            eta = (psi_m - psi + 2 * np.pi * (h @ t + delta_x @ (hm - h))) % (2 * np.pi)
            err = min(eta, 2 * np.pi - eta)
            max_err2 = max(max_err2, err)
    print(f"  Max |eta| across test reflections & P4_1 ops (non-symmetric R!): {max_err2:.2e}")


def check_fig2_arithmetic():
    print("\n=== 5. Figure 2 arithmetic check ===")
    rows = [
        (1, 100, 95.31, 0.1179, 0.9737, 0.8353, 46, 21.86),
        (2, 100, 84.95, 0.1458, 0.4595, 0.7038, 72, 13.97),
        (3, 100, 82.67, 0.1260, 0.5667, 0.7007, 66, 15.24),
        (4, 100, 82.59, 0.1088, 0.6889, 0.7170, 67, 15.01),
    ]
    for try_n, niter, cc, rweak, chem, cfom, np1, voln in rows:
        calc = 0.01 * cc - rweak
        diff = abs(calc - cfom)
        vol = np1 * voln
        print(f"  Try {try_n}: 0.01*CC - Rweak = {calc:.4f} vs reported {cfom:.4f} (diff={diff:.4f}), N*Vol/N = {vol:.2f}")


if __name__ == "__main__":
    check_p63mmc_subgroups()
    check_orthorhombic_and_monoclinic()
    check_alternative_origins()
    check_phase_equation()
    check_fig2_arithmetic()
