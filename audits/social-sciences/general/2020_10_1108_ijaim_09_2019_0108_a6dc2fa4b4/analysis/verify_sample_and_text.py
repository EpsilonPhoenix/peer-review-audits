# Table I vs Table V/VI sample sizes and Table VI text vs table coefficient
pre_obs_other = 1032
pre_obs_hold = 1017
post_obs_all = 911
table5_pre_obs = 1032
table5_pooled_obs = 1943
print(f"Pre-2013 Hold missing: {pre_obs_other - pre_obs_hold}")
print(f"Table V pre-2013 Obs ({table5_pre_obs}) - Hold Obs ({pre_obs_hold}) = {table5_pre_obs - pre_obs_hold} impossible extra obs")
print(f"Table V pooled ({table5_pooled_obs}) vs max possible complete cases ({pre_obs_hold + post_obs_all}) = diff +{table5_pooled_obs - (pre_obs_hold + post_obs_all)}")
print(f"Table VI HighESG text (0.266) vs table pooled (0.166): diff = {0.266 - 0.166:.3f}")
print(f"Table VI HighESG text (0.266) vs pre (0.174): diff = {0.266 - 0.174:.3f}, post (0.197): diff = {0.266 - 0.197:.3f}")
print(f"Table V vs Table VI Bsize identical: pre=(0.062,0.062), post=(0.053,0.053), pooled=(0.067,0.067)")
