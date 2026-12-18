"""Standalone check of the Zech et al. (2018) pneumonia-model numbers.

All numbers below are hardcoded from Zech JR et al., PLoS Med 2018
(doi:10.1371/journal.pmed.1002683), the study cited as reference 11
for the Mount Sinai chest X-ray example. No files are read.
AUC = area under the ROC curve; 0.5 is chance-level discrimination.
"""
chance = 0.5

# Joint NIH+Mount Sinai model: internal (joint test) vs external (Indiana, IU)
joint_internal_auc = 0.931
joint_external_iu_auc = 0.815

# Model trained only on Mount Sinai (MSH) data
msh_internal_auc = 0.802
msh_external_iu_auc = 0.756
msh_external_nih_auc = 0.717

# Balanced-prevalence experiment (site pneumonia rates equalised):
# internal joint test vs external IU test
balanced_internal_auc = 0.739
balanced_external_iu_auc = 0.732

# Trivial predictor that ranks cases only by hospital-system prevalence
trivial_site_sorting_auc = 0.861

joint_drop = joint_internal_auc - joint_external_iu_auc
msh_to_iu_drop = msh_internal_auc - msh_external_iu_auc
msh_to_nih_drop = msh_internal_auc - msh_external_nih_auc
balanced_drop = balanced_internal_auc - balanced_external_iu_auc

print(f"joint internal-to-external AUC drop: {joint_drop:.3f}")
print(f"Mount Sinai-trained to IU AUC drop: {msh_to_iu_drop:.3f}")
print(f"Mount Sinai-trained to NIH AUC drop: {msh_to_nih_drop:.3f}")
print(f"joint external IU AUC above chance (0.500): {joint_external_iu_auc - chance:.3f}")
print(f"Mount Sinai-trained external IU AUC above chance (0.500): {msh_external_iu_auc - chance:.3f}")
print(f"balanced-prevalence internal-to-external AUC drop: {balanced_drop:.3f}")
print(f"joint internal AUC minus trivial site-sorting AUC: {joint_internal_auc - trivial_site_sorting_auc:.3f}")
print("Within a single external site (IU), a predictor using only the")
print("Mount-Sinai-exclusive machine cue would be constant and score")
print("at chance (AUC 0.500); the observed external AUCs are far above it.")
