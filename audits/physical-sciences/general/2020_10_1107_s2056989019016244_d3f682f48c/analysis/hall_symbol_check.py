# Verification script for checkCIF validation paper (Spek, 2020, Acta Cryst. E76, 1-11)
# Paper states (Section 2.2.2, Symmetry):
# "As an example, the Hall symbol for P21/n with the origin on the inversion center is –P 2yn,
#  where ‘−’ represents the inversion operation −x, −y, −z and ‘2yn’ the screw axis operation  − x,  + y,  − z."
#
# This script checks the stated operator against the known P21/n (P 1 21/n 1, origin at -1) symmetry.

from fractions import Fraction as F

def apply(op, p):
    # op is (sx,tx, sy,ty, sz,tz) representing sx*x+tx, ...
    x,y,z = p
    return (op[0]*x + op[1], op[2]*y + op[3], op[4]*z + op[5])

def norm(p):
    # wrap to [0,1) for comparison
    return tuple((v % 1) for v in p)

def compose(a,b):
    # return operation a∘b
    # a(b(p))
    # compute symbolically for linear ops
    sx1,tx1,sy1,ty1,sz1,tz1 = a
    sx2,tx2,sy2,ty2,sz2,tz2 = b
    return (sx1*sx2, sx1*tx2+tx1,
            sy1*sy2, sy1*ty2+ty1,
            sz1*sz2, sz1*tz2+tz1)

def op_to_str(op):
    names = []
    for s,t,axis in [(op[0],op[1],'x'),(op[2],op[3],'y'),(op[4],op[5],'z')]:
        part = ('-' if s==-1 else '') + axis
        if t != 0:
            sign = '+' if t>0 else '-'
            part = part + sign + str(abs(t))
        names.append(part)
    return ', '.join(names)

def generate_group(generators):
    # generators as ops
    ident = (1,F(0), 1,F(0), 1,F(0))
    ops = [ident] + list(generators)
    changed = True
    # represent by normalized action on a generic probe? easier: enumerate by composing
    # but we can just compose symbolically and dedupe by (sx,tx%1,sy,ty%1,sz,tz%1)
    seen = {}
    queue = list(ops)
    res = []
    while queue:
        o = queue.pop(0)
        key = (o[0], o[1]%1, o[2], o[3]%1, o[4], o[5]%1)
        if key in seen:
            continue
        seen[key] = o
        res.append(o)
        # compose with all existing
        for other in list(seen.values()):
            for cand in (compose(o,other), compose(other,o)):
                k = (cand[0], cand[1]%1, cand[2], cand[3]%1, cand[4], cand[5]%1)
                if k not in seen:
                    queue.append(cand)
    return res

# Paper-stated generators
inv = (-1,F(0), -1,F(0), -1,F(0))          # '-': -x, -y, -z
paper_screw = (-1,F(0), 1,F(0), -1,F(0))    # '2yn' as stated: -x, +y, -z (NO translations)

# Correct P21/n generator (2_1 screw axis along b, origin at -1)
# Standard P21/n: -x+1/2, y+1/2, -z+1/2
correct_screw = (-1,F(1,2), 1,F(1,2), -1,F(1,2))

# Correct full P21/n set (for reference)
p21n_ops = [
    (1,F(0), 1,F(0), 1,F(0)),            # x,y,z
    (-1,F(1,2), 1,F(1,2), -1,F(1,2)),    # -x+1/2, y+1/2, -z+1/2
    (-1,F(0), -1,F(0), -1,F(0)),          # -x,-y,-z
    (1,F(1,2), -1,F(1,2), 1,F(1,2)),     # x+1/2, -y+1/2, z+1/2
]

print("=== Paper-stated generator for '2yn' ===")
print(op_to_str(paper_screw))
print()

grp_paper = generate_group([inv, paper_screw])
print("Group generated from paper-stated operators (-x,-y,-z) and (-x,+y,-z):")
for o in grp_paper:
    print(" ", op_to_str(o))
print("Group size:", len(grp_paper))

# check if it matches P21/n
paper_keys = set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in grp_paper)
p21n_keys = set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in p21n_ops)
print("Matches P21/n:", paper_keys == p21n_keys)

print()
print("=== Correct P21/n 2_1 screw generator ===")
print(op_to_str(correct_screw))
grp_correct = generate_group([inv, correct_screw])
print("Group generated from (-x,-y,-z) and (-x+1/2,y+1/2,-z+1/2):")
for o in grp_correct:
    print(" ", op_to_str(o))
print("Group size:", len(grp_correct))
correct_keys = set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in grp_correct)
print("Matches P21/n:", correct_keys == p21n_keys)

print()
print("Conclusion: the paper's stated operation '-x, +y, -z' is a pure 2-fold rotation (no screw translation)")
print("and generates P2/m-type symmetry, not P21/n. The correct 2_1 screw for P21/n is '-x+1/2, y+1/2, -z+1/2'.")
