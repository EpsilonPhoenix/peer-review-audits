"""Standalone index check for the attention equations in the survey.

Printed general form (Attention Mechanisms section):
    h_t = sum_{tau=0}^k alpha(kappa_t, q_tau) * v_{t-tau}
Printed example form:
    eta_t = W_eta1 * tanh(W_eta2 * kappa_{t-1} + W_eta3 * q_tau + b_eta)
    alpha(t) = [alpha(t,0), ..., alpha(t,k)]   (a vector of length k+1)
The following text in the survey calls the past features q_t (indexed by
absolute time), so q_tau denotes the feature at absolute time tau.
This script uses one concrete counterexample, t=100 and k=10, and shows
the index sets. The same algebra holds for any t > 2k. No local files
are read.
"""

t = 100
k = 10
taus = list(range(k + 1))

paper_query_times = taus                      # q_tau, tau = 0..k
value_times = [t - tau for tau in taus]       # v_{t-tau}
lookback_window = list(range(t - k, t + 1))   # times t-k .. t

print(f"Concrete counterexample: t={t}, k={k}")
print(f"tau values: {taus}")
print(f"paper query times q_tau (absolute times): {paper_query_times}")
print(f"value times v_(t-tau): {value_times}")
print(f"lookback window times t-k..t: {lookback_window}")
print(f"paper query times that lie in the lookback window: {sorted(set(paper_query_times) & set(lookback_window))}")
print(f"sets are disjoint: {set(paper_query_times).isdisjoint(set(lookback_window))}")
print()
print("Second printed equation: the left side eta_t has no tau index,")
print("but the right side uses q_tau, so it takes one value per tau:")
for tau in taus:
    print(f"  tau={tau}: right side uses q_{tau} -> a distinct score eta(t,{tau}) would be needed")
print(f"number of distinct tau values = {len(taus)} (= k+1 = {k+1})")
print("but the survey defines alpha(t) as a vector of k+1 weights,")
print("so the score must be eta_{t,tau} (one per tau), not a single eta_t.")
print()
print("Consistent form: h_t = sum_tau alpha(query_t, key_{t-tau}) * v_{t-tau},")
print("i.e. the fixed current feature is the query, and the key matching")
print("v_{t-tau} must be indexed by t-tau, not by tau alone.")
