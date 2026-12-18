import json, re, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_13aaffa27628/data/papers/10_1207_s15327957pspr0803_1_bfb6ff186f')
text = (root/'parsed/paper.md').read_text()
forensics = json.loads((root/'forensics.json').read_text())

# 1. Statistical-reporting tokens that statcheck/GRIM could audit
patterns = {
 'p_value': r'\bp\s*[<=>]\s*\.?\d',
 't_stat': r'\bt\(\d+\)\s*=',
 'F_stat': r'\bF\(\d+',
 'effect_size_tokens': r'\b(Cohen|eta squared|effect size)\b',
 'N_equals': r'\bN\s*=\s*\d+',
}
for k,p in patterns.items():
    print(k, len(re.findall(p, text, flags=re.I)))

# 2. Thesis sequence present (Thesis 1..10, allowing missing space e.g. Thesis7:)
theses = sorted(set(int(m.group(1)) for m in re.finditer(r'Thesis\s*(\d+)\s*:', text)))
print('theses_found', theses)

# 3. Delayed-gratification durations quoted in paper (800 ms immediate; 4 s delayed)
immediate_neg = 0.8; delayed_pos = 4.0
net_chosen = delayed_pos - immediate_neg
net_reversed = immediate_neg - delayed_pos  # +0.8 positive, -4.0 negative
print(f'delayed/immediate ratio = {delayed_pos/immediate_neg:.1f}')
print(f'net valence-seconds chosen contingency = {net_chosen:+.1f}; reversed = {net_reversed:+.1f}')
print('signs oppose as paper states:', net_chosen > 0 > net_reversed)

# 4. Forensics + tables inventory
print('forensics_flags', len(forensics['flags']), 'num_tables', forensics['metadata']['num_tables'])
print('tables_dir_files', list((root/'parsed/tables').iterdir()))
print('replication_files', list((root/'replication').iterdir()))

# 5. Transparency disclosures for untested predictions
for phrase in ['have yet to be tested','has not been tested in an adequate','appropriate evidence is still lacking','still unpublished']:
    print(repr(phrase), phrase in text)
