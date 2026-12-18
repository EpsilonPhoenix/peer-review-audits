# Hardcoded chosen multi-layer settings from paper: igp=1, jgp=2, iep=3, jep=5.
igp, jgp, iep, jep = 1, 2, 3, 5
print(f"igp={igp} iep={iep}")
print(f"paper_claim_igp_gt_iep={igp > iep}")
print(f"actual_igp_lt_iep={igp < iep}")
print(f"G_layers={list(range(igp, jgp+1))} E_layers={list(range(iep, jep+1))}")
print(f"max_G_lt_min_E={jgp < iep}")
print(f"overlap={len(set(range(igp, jgp+1)) & set(range(iep, jep+1)))}")
