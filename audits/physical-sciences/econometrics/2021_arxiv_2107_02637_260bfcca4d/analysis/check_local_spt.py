"""Standalone counterexample: local SPT on a sub-region is not implied by global SPT.

Definitions hardcoded from the paper:
- Global SPT: for each dose d, the mean of Y_{t=2}(d)-Y_{t=1}(0) over all treated
  units D>0 equals that mean for dose group D=d.
- Local SPT on Ds={1,2}: for d in Ds, the mean over units with D in Ds equals
  that mean for dose group D=d.

M[d] lists, for potential dose d, the conditional means given actual dose
groups 1, 2, 3 (in that order). The three treated groups have equal weight
1/3. The untreated-group mean for d=0 is 0, and all treated-group means for
d=0 are also 0 (so even ordinary parallel trends for untreated outcomes
holds in both cases).
"""

ZERO = [0.0, 0.0, 0.0]

# Case A: global SPT holds for d=0,1,2,3, but local SPT fails for d=1 and d=2.
case_a = {
    0: ZERO,
    1: [0.0, 3.0, -3.0],
    2: [3.0, 0.0, -3.0],
    3: ZERO,
}
# Case B: local SPT holds for d=1,2, but global SPT fails for d=1 and d=2.
case_b = {
    0: ZERO,
    1: [0.0, 0.0, 9.0],
    2: [0.0, 0.0, 9.0],
    3: ZERO,
}
UNTREATED_MEAN_D0 = 0.0
DS = (1, 2)


def global_ok(M, d):
    pooled_treated = sum(M[d]) / 3.0
    own_group = UNTREATED_MEAN_D0 if d == 0 else M[d][d - 1]
    return pooled_treated == own_group, pooled_treated, own_group


def local_ok(M, d):
    pooled_ds = sum(M[d][l - 1] for l in DS) / len(DS)
    own_group = M[d][d - 1]
    return pooled_ds == own_group, pooled_ds, own_group


print("Case A: global SPT holds, local SPT fails")
for d in (0, 1, 2, 3):
    ok, pooled, own = global_ok(case_a, d)
    print(f"  d={d}: global pooled-treated mean={pooled}, own-group mean={own}, holds={ok}")
for d in DS:
    ok, pooled, own = local_ok(case_a, d)
    print(f"  d={d}: local pooled-Ds mean={pooled}, own-group mean={own}, holds={ok}")

print("Case B: local SPT holds, global SPT fails")
for d in DS:
    ok, pooled, own = local_ok(case_b, d)
    print(f"  d={d}: local pooled-Ds mean={pooled}, own-group mean={own}, holds={ok}")
for d in (1, 2):
    ok, pooled, own = global_ok(case_b, d)
    print(f"  d={d}: global pooled-treated mean={pooled}, own-group mean={own}, holds={ok}")

print("Conclusion: neither condition implies the other, so the local version is not weaker than the global version.")
