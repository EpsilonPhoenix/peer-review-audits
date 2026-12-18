import math

# Reported direction effect sizes (paper, Direction of Homogenization):
# Indians with AI toward natural Americans: d = -0.22
# Americans with AI toward natural Indians: d = -0.12
d_ind_to_usa = -0.22
d_usa_to_ind = -0.12
signed_gap = d_ind_to_usa - d_usa_to_ind
print(f"Signed gap between the two reported effect sizes: {signed_gap:.2f}")

def se_cohen_d(d, n1, n2):
    # Standard large-sample SE for Cohen's d (Hedges & Olkin approximation)
    return math.sqrt(1/n1 + 1/n2 + d*d/(2*(n1+n2-2)))

# Unit of randomization is the participant (between-subjects design).
# Direction 1 contrasts 36 Indian-AI vs 24 Indian-NoAI participants
# against natural American essays; direction 2 contrasts
# 29 American-AI vs 29 American-NoAI participants against natural Indian essays.
se1_part = se_cohen_d(d_ind_to_usa, 36, 24)
se2_part = se_cohen_d(d_usa_to_ind, 29, 29)
se_gap_part = math.sqrt(se1_part**2 + se2_part**2)
print(f"Participant-level SEs: direction1={se1_part:.3f}, direction2={se2_part:.3f}, SE(gap)~{se_gap_part:.3f}")
print(f"Gap in SE units (participant level): {abs(signed_gap)/se_gap_part:.2f}")
print(f"Approx 95% interval for signed gap (participant level): [{signed_gap-1.96*se_gap_part:.2f}, {signed_gap+1.96*se_gap_part:.2f}]")

# Generous bound: treat all 4 essays per participant as independent (they are not)
se1_essay = se_cohen_d(d_ind_to_usa, 36*4, 24*4)
se2_essay = se_cohen_d(d_usa_to_ind, 29*4, 29*4)
se_gap_essay = math.sqrt(se1_essay**2 + se2_essay**2)
print(f"Even treating essays as independent: SE(gap)~{se_gap_essay:.3f}, gap/SE={abs(signed_gap)/se_gap_essay:.2f}")
print("No p-value or interval for the difference between -0.22 and -0.12 is reported in the paper text for this test.")
