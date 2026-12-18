# Standalone check of Appendix perfect-match table (Split ImageNet-R).
# Numbers hard-coded from the paper: Appendix Table 6 (query vs perfect match),
# main Table 1 (same query row with reported +- values, strongest rehearsal
# competitor DER++ at buffer 5000, and the i.i.d. upper bound).
query_matching_acc = 55.8
perfect_matching_acc = 100.0
query_acc = 68.13
perfect_acc = 71.97
query_forgetting = 4.68
perfect_forgetting = 3.95
query_acc_pm = 0.49
query_forgetting_pm = 0.20
derpp_acc = 66.73
upper_bound_acc = 79.13

acc_gap = perfect_acc - query_acc
forgetting_gap = query_forgetting - perfect_forgetting
print(f"accuracy gap (perfect - query) = {acc_gap:.2f} points")
print(f"mismatch rate at test time = {perfect_matching_acc - query_matching_acc:.1f}%")
print(f"accuracy gap as share of perfect-match accuracy = {acc_gap / perfect_acc * 100:.2f}%")
print(f"forgetting increase = {forgetting_gap:.2f} points ({forgetting_gap / perfect_forgetting * 100:.1f}% higher than perfect match)")
print(f"accuracy gap / reported +- for same query accuracy in main table = {acc_gap / query_acc_pm:.2f}")
print(f"forgetting gap / reported +- for same query forgetting in main table = {forgetting_gap / query_forgetting_pm:.2f}")
print(f"accuracy gap / margin over DER++ (68.13 - 66.73) = {acc_gap / (query_acc - derpp_acc):.2f}")
print(f"accuracy gap as share of query shortfall to upper bound = {acc_gap / (upper_bound_acc - query_acc) * 100:.1f}%")
