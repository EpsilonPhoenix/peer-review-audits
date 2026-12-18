import pathlib, re
root=pathlib.Path("/tmp/apr-swarm-work/paper_1b567d9f1018/data/papers/10_1093_oxfordhb_9780198940272_013_0_d15d8f8436")
lines=(root/"parsed/paper.md").read_text().splitlines()
# Contributors lines may wrap to next line (line 388-389 etc). Join until blank?
contrib_names=set()
for i,l in enumerate(lines):
    if l.startswith("Contributors:"):
        txt=l
        # continuation if next line doesn't start with capital sentence? heuristics: next line contains names and no period at end of first? just check next line: if it starts with lowercase or name and previous line ends with comma or name without period
        j=i+1
        while j < len(lines) and lines[j].strip() and not lines[j][0].isupper() or (j==i+1 and lines[j].strip() and lines[i].rstrip().endswith(",")):
            # this is messy; break manually by known wraps: we will just also include next line if it looks like names (contains comma or single name) and is short
            if len(lines[j])<120 and ("," in lines[j] or lines[j].strip().split().__len__()<=4):
                txt+=" "+lines[j]
                j+=1
            else:
                break
        print(i+1, txt)
        names=[n.strip() for n in txt.split(":",1)[1].split(",")]
        for n in names:
            n=n.strip()
            # handle missing comma case "Yacine Jernite Alberto Lusoli" - split capitalised pairs roughly
            if n:
                contrib_names.add(n)
print("\nUnique raw contrib tokens:", len(contrib_names))
for n in sorted(contrib_names):
    print(repr(n))

title_authors=[re.sub(r"[0-9,∗*]+$","",lines[i].strip()) for i in range(71,101)]
print("\nTitle page authors:", len(title_authors))
print(title_authors)
# contributors not in title (approx by surname)
title_surnames=set(a.split()[-1] for a in title_authors)
print("\nContributor surnames not in title surnames:")
for n in sorted(contrib_names):
    surn=n.split()[-1] if n.split() else n
    if surn not in title_surnames:
        print(n)
print("\nTitle authors never listed as section contributors:")
contrib_surnames=set(n.split()[-1] for n in contrib_names if n.split())
for a in title_authors:
    if a.split()[-1] not in contrib_surnames:
        print(a)
