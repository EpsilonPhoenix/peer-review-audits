# Ticket 2: 'not applicable' scored as full marks (1) on the quality-appraisal item.
# Two reviews identical on all 10 items except review type get different scores
# for identical behaviour (no quality assessment undertaken):
score_systematic_noQA = 9*1 + 0    # 9 items met, quality appraisal = No -> 0
score_scoping_NA      = 9*1 + 1    # same 9 items, quality appraisal = N/A -> scored 1
print(f"Systematic-type review, no quality appraisal: total = {score_systematic_noQA}/10")
print(f"Scoping-type review, no quality appraisal (N/A scored 1): total = {score_scoping_NA}/10")
print(f"Free-point gap for identical behaviour = {score_scoping_NA - score_systematic_noQA} point(s)")
N = 66
for k in (1, 8):  # k = number of N/A-coded reviews that did no quality appraisal (8 = scoping reviews in corpus)
    print(f"If k={k} reviews got the free point, pooled mean inflated by {k}/66 = {k/N:.4f} points; reported mean 6.57 -> {6.57 - k/N:.4f} without it")
print("Band boundary (medium 5-7 vs high 7.5-8.5): a 7.0 systematic review vs 8.0 N/A review with same behaviour fall in different bands.")
