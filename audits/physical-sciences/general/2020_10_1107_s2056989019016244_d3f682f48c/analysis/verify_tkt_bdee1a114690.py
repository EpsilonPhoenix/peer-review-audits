# Verify tkt_bdee1a114690: P21/n Hall symbol example in Spek (2020) Sec 2.2.2
from fractions import Fraction as F

def compose(a,b):
    sx1,tx1,sy1,ty1,sz1,tz1 = a
    sx2,tx2,sy2,ty2,sz2,tz2 = b
    return (sx1*sx2, sx1*tx2+tx1, sy1*sy2, sy1*ty2+ty1, sz1*sz2, sz1*tz2+tz1)

def op_to_str(op):
    parts=[]
    for s,t,axis in [(op[0],op[1],'x'),(op[2],op[3],'y'),(op[4],op[5],'z')]:
        part = ('-' if s==-1 else '') + axis
        if t!=0:
            part += ('+' if t>0 else '-') + str(abs(t))
        parts.append(part)
    return ', '.join(parts)

def generate_group(generators):
    ident=(1,F(0),1,F(0),1,F(0))
    seen={}
    queue=[ident]+list(generators)
    while queue:
        o=queue.pop(0)
        key=(o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1)
        if key in seen: continue
        seen[key]=o
        for other in list(seen.values()):
            for cand in (compose(o,other), compose(other,o)):
                k=(cand[0],cand[1]%1,cand[2],cand[3]%1,cand[4],cand[5]%1)
                if k not in seen: queue.append(cand)
    return list(seen.values())

inv = (-1,F(0), -1,F(0), -1,F(0))        # paper: inversion -x,-y,-z
paper_screw = (-1,F(0), 1,F(0), -1,F(0))  # paper: '-x, +y, -z' (no translations)
correct_screw = (-1,F(1,2), 1,F(1,2), -1,F(1,2))  # correct P21/n 2_1: -x+1/2,y+1/2,-z+1/2
p21n_ops = [
    (1,F(0),1,F(0),1,F(0)),
    (-1,F(1,2),1,F(1,2),-1,F(1,2)),
    (-1,F(0),-1,F(0),-1,F(0)),
    (1,F(1,2),-1,F(1,2),1,F(1,2)),
]

paper_grp = generate_group([inv,paper_screw])
correct_grp = generate_group([inv,correct_screw])
paper_keys=set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in paper_grp)
p21n_keys=set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in p21n_ops)
correct_keys=set((o[0],o[1]%1,o[2],o[3]%1,o[4],o[5]%1) for o in correct_grp)

print('Paper-stated 2yn operation:', op_to_str(paper_screw))
print('Matches P21/n:', paper_keys==p21n_keys)
print('Correct P21/n 2_1 screw operation:', op_to_str(correct_screw))
print('Correct matches P21/n:', correct_keys==p21n_keys)
assert paper_keys != p21n_keys, 'paper ops should not match P21/n'
assert correct_keys == p21n_keys, 'correct ops should match P21/n'
print('VERDICT: confirmed - paper gives pure 2-fold, missing half-translations for P21/n.')
