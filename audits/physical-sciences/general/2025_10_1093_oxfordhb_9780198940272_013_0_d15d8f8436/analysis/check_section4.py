import pathlib, re, collections
root = pathlib.Path("/tmp/apr-swarm-work/paper_1b567d9f1018/data/papers/10_1093_oxfordhb_9780198940272_013_0_d15d8f8436")
text = (root/"parsed/paper.md").read_text()
lines = text.splitlines()

# Section 4 slice lines 639-1120 (1-indexed)
s4 = "\n".join(lines[638:1120])

# 1. Headings in S4: lines that are section numbers alone or titles
print("=== S4 numbered headings ===")
for i,l in enumerate(lines[638:1120], start=639):
    if re.fullmatch(r"4\.\d+(\.\d+)*", l.strip()):
        # next non-empty line is title
        title = lines[i] if i < len(lines) else ""
        print(i, l.strip(), "->", title.strip())

print("\n=== Bullet list categories/subcats (lines 663-683) ===")
for i in range(662,684):
    print(i+1, lines[i])

print("\n=== What to Evaluate / Mitigations presence per subsection ===")
# Find subsection starts 4.x.y (depth 3)
subs=[]
for idx in range(638,1120):
    l=lines[idx].strip()
    if re.fullmatch(r"4\.\d+\.\d+", l):
        title=lines[idx+1].strip() if idx+1 < len(lines) else ""
        subs.append((idx+1,l,title))
for pos,(ln,num,title) in enumerate(subs):
    start=ln
    end=subs[pos+1][0] if pos+1 < len(subs) else 1121
    block="\n".join(lines[start-1:end-1])
    has_what = "What to Evaluate" in block
    has_mit = "Mitigations and Interventions" in block
    print(f"{num} {title}: WhatToEvaluate={has_what} Mitigations={has_mit}")

print("\n=== Contributors in S4 vs Authorship-by-Section (S4 part) ===")
for i,l in enumerate(lines[638:1120], start=639):
    if l.startswith("Contributors:"):
        print(i, l)
print("--- authorship list ---")
for i in range(1197,1212):
    print(i+1, lines[i])

print("\n=== Citations in S4 (unique numbers) ===")
cites = re.findall(r"\[(\d+)\]", s4)
print("count mentions", len(cites), "unique", len(set(cites)), "max", max(map(int,cites)) if cites else None)
print(sorted(set(map(int,cites))))

print("\n=== Reference list numbers present ===")
# references section from line 1213 onwards; look for [n] at start or in headings
ref_text = "\n".join(lines[1212:3014])
ref_nums = re.findall(r"\[(\d+)\]", ref_text)
# This includes in-text citations in ref titles etc, approximate
print("mentions in refs region", len(ref_nums))
uniq_ref = sorted(set(map(int, ref_nums)))
print("unique ref-region numbers count", len(uniq_ref), "min", min(uniq_ref), "max", max(uniq_ref))
missing_in_refs = [c for c in sorted(set(map(int,cites))) if c not in uniq_ref]
print("S4 citations not found in refs region:", missing_in_refs)

print("\n=== Duplicate sentences in S4 ===")
sents = re.split(r"(?<=[.!?])\s+", s4.replace("\n"," "))
sents=[s.strip() for s in sents if len(s.strip())>60]
cnt=collections.Counter(sents)
dups=[(s,c) for s,c in cnt.items() if c>1]
print("duplicate long sentences:", len(dups))
for s,c in dups[:20]:
    print(c, s[:200])

print("\n=== Methodology numbers ===")
meth="\n".join(lines[186:203])
print(meth)
print("thirty count", meth.lower().count("thirty"), "30 count", meth.count("30"))

print("\n=== Title page authors (lines72-101) count ===")
title_authors=[lines[i].strip() for i in range(71,101) if lines[i].strip()]
print(len(title_authors), title_authors)
print("\n=== CV? Main text byline names ===")
byline=" ".join(lines[31:37])
print(byline)
