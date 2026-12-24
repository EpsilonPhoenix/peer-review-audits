"""
Standalone verification of the C4 neuroscience misattribution.

Paper under review (Neuroscience section, paragraph beginning
"Neurological symptoms of COVID-19 infection are common, diverse, and often
severe."):
  "In a retrospective study of 214 patients in Wuhan, China 36% had CNS
   symptoms or disorders and the subgroup of 88 patients with severe
   respiratory disease had significantly increased frequency of CNS
   problems (45%)."

Cited source (reference 97): Mao L, Jin H, Wang M, et al. Neurologic
Manifestations of Hospitalized Patients With Coronavirus Disease 2019 in
Wuhan, China. JAMA Neurol. 2020;77(6):683-690.
doi:10.1001/jamaneurol.2020.1127

Every number below is hardcoded from the paper or from the cited source's
published results text. This script reads no files and needs no network.
"""

from math import erfc, sqrt

# ---- Numbers as quoted in the paper under review ----
N_CLAIMED = 214                 # "retrospective study of 214 patients"
CLAIMED_CNS_PCT = 36            # "36% had CNS symptoms or disorders"
N_SEVERE_CLAIMED = 88           # "subgroup of 88 patients with severe respiratory disease"
CLAIMED_SEVERE_CNS_PCT = 45     # "significantly increased frequency of CNS problems (45%)"

# ---- Numbers reported by the cited source (Mao et al., JAMA Neurol 2020) ----
N_TOTAL = 214
N_SEVERE = 88                  # severe respiratory disease
N_NONSEVERE = 126              # non-severe
N_ALL_NEURO = 78               # 78 patients (36.4%) had nervous system manifestations
N_CNS = 53                     # CNS manifestations (24.8%)
N_PNS = 19                     # peripheral nervous system (8.9%)
N_MUSCLE = 23                  # skeletal muscle injury (10.7%)
N_SEVERE_NEURO = 40            # 40 of 88 severe patients (45.5%)
N_NONSEVERE_NEURO = 38         # 38 of 126 non-severe patients (30.2%)
REPORTED_P = 0.02              # source's P value for severe vs non-severe


def pct(num, den):
    return 100.0 * num / den


print("=== 1. Source counts are internally consistent ===")
print(f"Severe {N_SEVERE} + non-severe {N_NONSEVERE} = {N_SEVERE + N_NONSEVERE} (source total {N_TOTAL}); paper quotes {N_CLAIMED} patients")
assert N_SEVERE + N_NONSEVERE == N_TOTAL == N_CLAIMED

print()
print("=== 2. What each percentage actually measures in the cited source ===")
all_neuro = pct(N_ALL_NEURO, N_TOTAL)
cns = pct(N_CNS, N_TOTAL)
pns = pct(N_PNS, N_TOTAL)
muscle = pct(N_MUSCLE, N_TOTAL)
sev = pct(N_SEVERE_NEURO, N_SEVERE)
non = pct(N_NONSEVERE_NEURO, N_NONSEVERE)

print(f"All nervous-system manifestations: {N_ALL_NEURO}/{N_TOTAL} = {all_neuro:.2f}%  -> rounds to {round(all_neuro)}% (the paper's '{CLAIMED_CNS_PCT}%')")
print(f"CNS-specific manifestations:       {N_CNS}/{N_TOTAL} = {cns:.2f}%")
print(f"PNS manifestations:                {N_PNS}/{N_TOTAL} = {pns:.2f}%")
print(f"Skeletal-muscle injury:            {N_MUSCLE}/{N_TOTAL} = {muscle:.2f}%")
print(f"CNS + PNS + muscle counts = {N_CNS + N_PNS + N_MUSCLE} > {N_ALL_NEURO} total patients, so the categories overlap and CNS is only one subset of the 36.4%")
print(f"Severe subgroup:                   {N_SEVERE_NEURO}/{N_SEVERE} = {sev:.2f}%  -> rounds to {round(sev)}% (the paper's '{CLAIMED_SEVERE_CNS_PCT}%')")
print(f"Non-severe group:                  {N_NONSEVERE_NEURO}/{N_NONSEVERE} = {non:.2f}%")

overstatement_pp = all_neuro - cns
inflation = 100.0 * (N_ALL_NEURO - N_CNS) / N_CNS
print()
print("=== 3. Size of the misattribution ===")
print(f"The paper's {CLAIMED_CNS_PCT}% matches the ALL-manifestations rate ({all_neuro:.2f}%), not the CNS rate ({cns:.2f}%)")
print(f"If 36% is read as CNS prevalence, CNS involvement is overstated by {overstatement_pp:.2f} percentage points, a {inflation:.1f}% relative inflation")

print()
print("=== 4. The significant comparison was also for ALL manifestations ===")
a, b = N_SEVERE_NEURO, N_SEVERE - N_SEVERE_NEURO
c, d = N_NONSEVERE_NEURO, N_NONSEVERE - N_NONSEVERE_NEURO
n = a + b + c + d
chi2 = n * (a * d - b * c) ** 2 / ((a + b) * (c + d) * (a + c) * (b + d))
p_value = erfc(sqrt(chi2 / 2))
print(f"Severe vs non-severe, all nervous manifestations: chi2(1) = {chi2:.3f}, p = {p_value:.3f} (source reports P = {REPORTED_P}); reproducing the paper's 'significantly increased' statement requires the all-manifestation comparison")

print()
print("VERDICT: the paper's 36% and 45% are the cited study's all-nervous-system-manifestation rates; CNS-specific prevalence is 24.8%, so C4 overstates CNS involvement.")
