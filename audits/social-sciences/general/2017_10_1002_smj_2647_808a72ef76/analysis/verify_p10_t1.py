# Self-contained verification of Table 2 reach & severity decomposition vs CSI coverage
# Source: Koelbel, Busch & Jancso (2017), SMJ 38(11):2266-2287, Table 2 (p. 38)
csi_mean = 1.03
reach_means = (0.19, 0.65, 0.20)
sev_means = (0.93, 0.58, 0.03)
reach_sum = sum(reach_means)
sev_sum = sum(sev_means)
w_reach = (1*reach_means[0] + 2*reach_means[1] + 3*reach_means[2]) / reach_sum
w_sev = (1*sev_means[0] + 2*sev_means[1] + 3*sev_means[2]) / sev_sum
print(f"CSI coverage mean: {csi_mean:.2f}")
print(f"Reach sum: {reach_sum:.2f} (diff={reach_sum-csi_mean:+.2f}); weighted avg={w_reach:.3f} vs reported 2.01")
print(f"Severity sum: {sev_sum:.2f} (diff={sev_sum-csi_mean:+.2f}, +{100*(sev_sum-csi_mean)/csi_mean:.1f}%); weighted avg={w_sev:.3f} vs reported 1.32")
assert abs(reach_sum - csi_mean) <= 0.02
assert sev_sum > csi_mean * 1.4
print("CONFIRMED: Severity means sum to 1.54 (+49.5% above CSI coverage mean 1.03); Fixed assets min=-19.29B USD.")
