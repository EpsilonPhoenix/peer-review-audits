# Ticket 1 check: causal language vs observational designs behind Claim C3.
# Numbers hardcoded from the paper (p.5) and the cited reviews' published summaries:
# - Pascual et al. p.5: ">8,000 assessments", "meta-analysis of 171 peer-reviewed studies",
#   "systematic review of 169 publications".
# - Dawson et al. 2021 (ref 52): 3,100 records screened -> 169 studies retained, and only
#   studies evidencing BOTH social and ecological outcomes AND links between them were kept.
#   Locally controlled cases: 33 of 59 reported positive social + ecological outcomes.
#   Externally controlled cases: 16 of 102 reported positive social + ecological outcomes.
# - Oldekop et al. 2016 (ref 51) abstract: meta-analysis on 165 protected areas from 171 studies;
#   wording is associational ("more likely", "tended to be more effective").
# - Leverington et al. 2010 (ref 50) abstract: compilation of >8,000 assessments, >4,000 sites
#   analysed; descriptive compilation across diverse tools, no randomised/counterfactual design.

screened = 3100
retained = 169
local_n, local_win = 59, 33
external_n, external_win = 102, 16

local_rate = local_win / local_n
external_rate = external_win / external_n
risk_difference_pp = 100 * (local_rate - external_rate)
odds_ratio = (local_win / (local_n - local_win)) / (external_win / (external_n - external_win))
retained_pct = 100 * retained / screened
studies_per_pa_oldekop = 171 / 165

# Effect sizes / causal estimates for "integrating values" reported in the paper's C3 paragraph:
causal_effect_estimates_reported = 0

print(f"Dawson retained share: {retained}/{screened} = {retained_pct:.2f}% (selected on reporting both outcomes and their link)")
print(f"Local-control positive-both rate: {local_win}/{local_n} = {100*local_rate:.1f}%")
print(f"External-control positive-both rate: {external_win}/{external_n} = {100*external_rate:.1f}%")
print(f"Unadjusted risk difference: {risk_difference_pp:.1f} percentage points; odds ratio = {odds_ratio:.2f}")
print(f"Oldekop units: 171 studies / 165 protected areas = {studies_per_pa_oldekop:.3f} studies per area (associational meta-analysis)")
print(f"Causal effect estimates for integrating values reported in paper paragraph: {causal_effect_estimates_reported}")
print("Result: an unadjusted association in selected observational syntheses, with no counterfactual effect estimate, cannot establish that integrating values 'delivers' or 'improves' outcomes.")
