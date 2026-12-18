# Table 1 values hardcoded from the paper (ADNEX case study, Table 1).
# Loglikelihood row, after recalibration: -337 (-368 to -307)
ll_after = -337
ll_after_lo, ll_after_hi = -368, -307
# Logloss row, after recalibration: 377 (307 to 368)
logloss_after_reported = 377
logloss_lo, logloss_hi = 307, 368
# Before recalibration (control check): loglikelihood -370, logloss 370
ll_before = -370
logloss_before_reported = 370

implied_logloss_after = -ll_after
print(f"loglikelihood after recalibration = {ll_after}")
print(f"implied logloss after = -({ll_after}) = {implied_logloss_after}")
print(f"logloss implied CI = ({-ll_after_hi} to {-ll_after_lo})")
print(f"reported logloss after = {logloss_after_reported} ({logloss_lo} to {logloss_hi})")
print(f"reported logloss inside its CI? {logloss_lo <= logloss_after_reported <= logloss_hi}")
print(f"implied logloss inside reported CI? {logloss_lo <= implied_logloss_after <= logloss_hi}")
print(f"reported minus implied = {logloss_after_reported - implied_logloss_after}")
print(f"before check: -({ll_before}) = {-ll_before}, reported = {logloss_before_reported}")
