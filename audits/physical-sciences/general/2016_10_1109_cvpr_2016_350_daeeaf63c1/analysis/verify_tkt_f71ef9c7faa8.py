baseline_ap = 4.6
baseline_ap50 = 12.9
baseline_ap100m = 7.7
baseline_ap50m = 10.3
perfect_classifier_ap = 11.6
perfect_classifier_ap50 = 29.1
perfect_classifier_ap100m = 17.7
perfect_classifier_ap50m = 21.4
perfect_proposals_ap = 41.3

print(f"Perfect classifier vs baseline AP: +{perfect_classifier_ap-baseline_ap:.1f} points, x{perfect_classifier_ap/baseline_ap:.2f} (+{100*(perfect_classifier_ap/baseline_ap-1):.1f}%)")
print(f"Perfect classifier vs baseline AP50: +{perfect_classifier_ap50-baseline_ap50:.1f} points, x{perfect_classifier_ap50/baseline_ap50:.2f} (+{100*(perfect_classifier_ap50/baseline_ap50-1):.1f}%)")
print(f"Perfect classifier vs baseline AP100m: +{perfect_classifier_ap100m-baseline_ap100m:.1f} points, x{perfect_classifier_ap100m/baseline_ap100m:.2f}")
print(f"Perfect classifier vs baseline AP50m: +{perfect_classifier_ap50m-baseline_ap50m:.1f} points, x{perfect_classifier_ap50m/baseline_ap50m:.2f}")
print(f"Perfect proposals vs baseline AP: +{perfect_proposals_ap-baseline_ap:.1f} points, x{perfect_proposals_ap/baseline_ap:.2f}")
print(f"Learned classifier with perfect proposals, gap to 100: {100-perfect_proposals_ap:.1f} points")
print(f"Perfect-classifier ceiling as share of perfect-proposals score: {100*perfect_classifier_ap/perfect_proposals_ap:.1f}%")
