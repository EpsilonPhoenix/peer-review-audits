# Paper Table 7: Demographics (N=279)
N = 279
age_freqs = [124, 70, 75]
age_rep_pcts = [44.4, 25.1, 30.5]
print(f"Age freq sum: {sum(age_freqs)} (expected {N}, missing {N - sum(age_freqs)})")
print(f"Age 41+: 75/{N} = {75/N*100:.2f}% (reported {age_rep_pcts[2]}%); note 85/{N} = {85/N*100:.2f}%")
role_freqs = {"Marketing": 136, "IT": 103, "Others": 40}
role_rep_pcts = {"Marketing": 49.1, "IT": 37.0, "Others": 13.3}
print(f"Job/Role freq sum: {sum(role_freqs.values())}, reported pct sum: {sum(role_rep_pcts.values()):.1f}%")
for k in role_freqs:
    print(f"  {k}: {role_freqs[k]}/{N} = {role_freqs[k]/N*100:.2f}% (reported {role_rep_pcts[k]}%)")
assert sum(age_freqs) == 269 and abs(75/N*100 - 30.5) > 3.5
print("CONFIRMED: Table 7 Age frequencies sum to 269 (not 279) and Others% is off by -1.04 pp.")
