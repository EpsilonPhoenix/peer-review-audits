"""Standalone recount of numbers hardcoded from the PRISMA 2020 paper text/tables.

Table 1 labels (PRISMA 2020 item checklist): 1,2,3,4,5,6,7,8,9,10a,10b,11,12,
13a,13b,13c,13d,13e,13f,14,15,16a,16b,17,18,19,20a,20b,20c,20d,21,22,
23a,23b,23c,23d,24a,24b,24c,25,26,27  -> 42 rows, 27 top-level items.
Table 1 section headings: Title, Abstract, Introduction, Methods, Results,
Discussion, Other information -> 7 sections.
Table 2 labels (abstract checklist): 1-12 -> 12 items.
Development counts: 110/220 survey respondents; 15/22 feedback reviewers;
11/31 adherence interventions evaluated; initial draft + 5 revisions.
"""
labels_t1 = ['1','2','3','4','5','6','7','8','9','10a','10b','11','12',
             '13a','13b','13c','13d','13e','13f','14','15','16a','16b','17','18','19',
             '20a','20b','20c','20d','21','22','23a','23b','23c','23d',
             '24a','24b','24c','25','26','27']
sections_t1 = ['Title','Abstract','Introduction','Methods','Results','Discussion','Other information']
labels_t2 = [str(i) for i in range(1, 13)]

top = sorted(set(int(''.join(c for c in lab if c.isdigit())) for lab in labels_t1))
print('Table 1 rows:', len(labels_t1))
print('Table 1 top-level items:', len(top), top, 'missing:', sorted(set(range(1, 28)) - set(top)))
print('Table 1 sections:', len(sections_t1), sections_t1)
print('Table 2 rows:', len(labels_t2), labels_t2)
print('110/220 =', 110 / 220)
print('15/22 =', 15 / 22)
print('11/31 =', 11 / 31)
print('initial draft + five revisions =', 1 + 5)
assert len(labels_t1) == 42 and len(top) == 27 and len(sections_t1) == 7 and len(labels_t2) == 12
print('All stated checklist counts reconcile.')
