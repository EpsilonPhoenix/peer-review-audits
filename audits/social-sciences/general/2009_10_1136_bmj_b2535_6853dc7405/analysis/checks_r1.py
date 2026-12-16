import json, re, itertools, math
from pathlib import Path
root = Path('/tmp/apr-swarm-work/paper_8684854478fe/data/papers/10_1136_bmj_b2535_6853dc7405')
t1 = json.loads((root/'parsed/tables/table_1.json').read_text())
t2 = json.loads((root/'parsed/tables/table_2.json').read_text())
paper = (root/'parsed/paper.md').read_text()

# 1. Table 1 item numbers
items = []
for r in t1['rows']:
    if len(r)>=2 and re.fullmatch(r'\d+', r[1].strip() or ''):
        items.append(int(r[1]))
print('Table1 items:', items)
print('count', len(items), 'sequential 1..27?', items==list(range(1,28)), 'unique?', len(set(items))==len(items))

# section counts
# map item->topic
topic={}
for r in t1['rows']:
    if len(r)>=2 and re.fullmatch(r'\d+', r[1].strip() or ''):
        topic[int(r[1])]=r[0]
print(topic)

# 2. Table2 ticks vs comments
print('\nTable2 rows:')
for r in t2['rows']:
    if r[0].strip() in ('Introduction:','Methods:'): continue
    print(repr(r[0]), 'QUOROM=',repr(r[1]), 'PRISMA=',repr(r[2]), 'comment_start=', r[3][:60].replace('\n',' '))

# 3. GRIM for Sacks mean 7.7 n=83 (integer counts 0..23)
n=83; mean_rep=7.7
possible=[]
for s in range(0, 24*n+1):
    if round(s/n,1)==mean_rep:  # python bankers rounding check; also interval
        possible.append(s)
# interval method (standard rounding to 1dp: [7.65,7.75) )
lo,hi=7.65*n, 7.75*n
interval=[s for s in range(math.ceil(lo), math.ceil(hi)) if lo <= s < hi or (s==math.ceil(hi) and hi==int(hi))]
print(f'\nGRIM Sacks: n=83 mean=7.7 interval sums [{lo:.2f},{hi:.2f}) integer sums={interval} count={len(interval)} feasible={len(interval)>0}')
# e.g. sum 639 -> mean
for s in interval[:3]: print(' example sum',s,'mean',s/n)

# GRIMMER feasibility: find integer distribution n=83, values in [1,14], at least one 1 and one 14 (range 1-14),
# mean rounds to 7.7, sample SD rounds to 2.7. Search via simple construction / optimisation heuristic.
# Use deterministic construction: start all 8s then adjust. Use random with seed? Instead use integer programming via greedy search with python random seed 0 (local check only)
import random
random.seed(0)
best=None
for trial in range(200000):
    # generate from discretized normal-ish then clip? Simpler: random counts via choices weighted around 7.7 sd2.7 clipped 1..14 then force min/max, test
    xs=[]
    for i in range(n):
        # use gauss
        v=int(round(random.gauss(7.7,2.7)))
        v=max(1,min(14,v))
        xs.append(v)
    xs[0]=1; xs[1]=14
    m=sum(xs)/n
    if round(m,1)!=7.7: continue
    var=sum((x-m)**2 for x in xs)/(n-1)
    sd=math.sqrt(var)
    if round(sd,1)==2.7:
        best=(m,sd,min(xs),max(xs),sorted(xs))
        break
print('GRIMMER feasible example:', best[:4] if best else None)

# 4. 10% of 300
print('\n10% of 300 =', 0.10*300, 'integer feasible; "about 10%" interval 9.5-10.5% =>', 0.095*300, 'to', 0.105*300)

# 5. Flow phases in text
for phase in ['Identification','Screening','Eligibility','Included']:
    print(phase, paper.count(phase))

# 6. References 1..42 present as list entries in paper.md? Count lines pattern - check numbered refs in text near end
# Extract reference numbers: they appear as standalone numbers before author lines in refs section - hard. Instead check citations max
# Simpler: search for known ref start strings
print('\nRefs section contains 42?', 'Stewart LA, Clarke MJ.' in paper, ' 42 marker near it:', paper[paper.find('Stewart LA'):paper.find('Stewart LA')+200].replace('\n',' '))

# 7. Cross-ref checks Table1 text-bearing
checks = {
 19: ('see item 12','Risk of bias in individual studies',12),
 22: ('see item 15','Risk of bias across studies',15),
 23: ('see item 16','Additional analyses',16),
}
for it,(phrase,exp_topic,exp_no) in checks.items():
    row_text=[r[2] for r in t1['rows'] if len(r)>=2 and r[1].strip()==str(it)][0]
    print(f'Item {it} text={row_text!r} contains {phrase!r}={phrase in row_text} target topic={topic[exp_no]!r} expected {exp_topic!r} match={topic[exp_no]==exp_topic}')

# 8. Discussion items 24-26 count in Table1 under Discussion section: items between Discussion header and Funding header
in_disc=False; disc_items=[]
for r in t1['rows']:
    if r[0]=='Discussion' and r[1]=='': in_disc=True; continue
    if r[0]=='Funding' and r[1]=='': in_disc=False
    if in_disc and r[1].strip().isdigit(): disc_items.append(int(r[1]))
print('Discussion items:', disc_items, 'count', len(disc_items))

# 9. Any p-values / CIs / regression in paper?
print('\np-value mentions:', len(re.findall(r'p\s*[<=>]', paper)), '95% CI mentions:', paper.count('confidence interval'))
print('percent mentions:', re.findall(r'.{0,40}%.{0,40}', paper.replace('\n',' '))[:5])

# 10. Table2 comment item numbers exist in Table1 and topics match
for r in t2['rows']:
    m=re.search(r'item \((\d+)\)', r[3]) or re.search(r'item \((\d+)-(\d+)\)', r[3])
    if m: print('Table2', r[0].replace('\n',' '), '->', m.group(0), 'Table1 topic(s):', [topic.get(int(x)) for x in m.groups() if x])
    m2=re.search(r'items \((\d+)-(\d+)\)', r[3])
    if m2: print('  range', m2.groups(), [topic.get(i) for i in range(int(m2.group(1)), int(m2.group(2))+1)])
