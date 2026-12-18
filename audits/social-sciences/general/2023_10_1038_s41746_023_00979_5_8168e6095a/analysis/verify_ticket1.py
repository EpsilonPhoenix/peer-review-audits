# Numbers hardcoded from Table 1 (design, sample size, meta-analysis inclusion)
# and Table 3 (theme study lists) in the paper.
# 17 Fulmer RCT n=74, not in meta-analysis (insufficient data)
# 20 Klos RCT n=181, in meta-analysis; 23 Fitzpatrick RCT n=70, in meta-analysis
# 26 He RCT n=148, in meta-analysis; 29 Liu RCT n=83, in meta-analysis
# 32 Sabour RCT n=247, in meta-analysis
# 38 Bassi quasi-experimental n=13; 43 De Nieva quasi-experimental n=25
# 47 Demirci quasi-experimental n=16; 49 Wrightson-Hester quasi-experimental n=13
design = {
    17: "RCT_not_in_meta", 20: "RCT_in_meta", 23: "RCT_in_meta",
    26: "RCT_in_meta", 29: "RCT_in_meta", 32: "RCT_in_meta",
    38: "quasi", 43: "quasi", 47: "quasi", 49: "quasi",
}
sizes = {17: 74, 20: 181, 23: 70, 26: 148, 29: 83, 32: 247, 38: 13, 43: 25, 47: 16, 49: 13}
therapeutic = {17, 23, 26, 29, 38, 43, 47, 49}
content_positive = {17, 23, 29, 38, 43, 47}
nonjudgmental = {47, 49}
communication_breakdowns = {17, 20, 23, 26, 29, 32, 43, 49}

def count_kind(s, kind):
    return len([i for i in s if design[i] == kind])

def participants(s, kind=None):
    return sum(sizes[i] for i in s if kind is None or design[i] == kind)

print(f"therapeutic_all={len(therapeutic)} therapeutic_RCT_in_meta={count_kind(therapeutic, 'RCT_in_meta')} therapeutic_quasi={count_kind(therapeutic, 'quasi')} therapeutic_RCT_not_in_meta={count_kind(therapeutic, 'RCT_not_in_meta')}")
print(f"therapeutic_quasi_participants={participants(therapeutic, 'quasi')} therapeutic_total_participants={participants(therapeutic)}")
print(f"content_positive_all={len(content_positive)} content_positive_RCT_in_meta={count_kind(content_positive, 'RCT_in_meta')}")
print(f"nonjudgmental_all={len(nonjudgmental)} nonjudgmental_RCT_in_meta={count_kind(nonjudgmental, 'RCT_in_meta')}")
print(f"communication_breakdowns_all={len(communication_breakdowns)} communication_breakdowns_RCT_in_meta={count_kind(communication_breakdowns, 'RCT_in_meta')}")
print(f"all_10_participants={sum(sizes.values())} quasi_4_participants={participants(set(sizes), 'quasi')}")
